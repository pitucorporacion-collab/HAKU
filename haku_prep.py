#!/usr/bin/env python3
"""Prepara videos y música para el reproductor USB nativo de MyLink."""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".m4v", ".webm"}
MUSIC_EXTS = {".mp3", ".aac", ".wma", ".wav", ".m4a", ".flac", ".ogg"}
VIDEO_PROFILE = [
    "-vf", "scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2",
    "-r", "25", "-c:v", "libx264", "-profile:v", "main", "-level", "3.1",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
]

def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

def unique_path(folder: Path, filename: str) -> Path:
    candidate = folder / filename
    stem, suffix, number = candidate.stem, candidate.suffix, 2
    while candidate.exists():
        candidate = folder / f"{stem} ({number}){suffix}"
        number += 1
    return candidate

def check_tools() -> None:
    missing = [name for name in ("ffmpeg", "ffprobe") if shutil.which(name) is None]
    if missing:
        raise SystemExit("Faltan herramientas: " + ", ".join(missing) + ". Instalá FFmpeg y agregalo al PATH.")

def prepare(source: Path, usb: Path) -> int:
    check_tools()
    if not source.is_dir():
        raise SystemExit(f"No existe la carpeta de origen: {source}")
    if not usb.is_dir():
        raise SystemExit(f"No existe la unidad USB: {usb}")
    root = usb / "HAKU"
    videos_dir, music_dir, config_dir = root / "VIDEOS", root / "MUSICA", root / "CONFIG"
    for folder in (videos_dir, music_dir, config_dir):
        folder.mkdir(parents=True, exist_ok=True)

    files = [p for p in source.rglob("*") if p.is_file()]
    videos = [p for p in files if p.suffix.lower() in VIDEO_EXTS]
    music = [p for p in files if p.suffix.lower() in MUSIC_EXTS]
    report = [
        "HAKU — informe de preparación", f"Origen: {source}", f"Destino: {root}",
        f"Videos encontrados: {len(videos)}", f"Archivos de música encontrados: {len(music)}", "",
    ]
    errors = 0
    for i, item in enumerate(videos, 1):
        destination = unique_path(videos_dir, item.stem + ".mp4")
        print(f"[VIDEO {i}/{len(videos)}] {item.name}")
        result = run(["ffmpeg", "-nostdin", "-y", "-i", str(item), "-map", "0:v:0",
                      "-map", "0:a:0?", *VIDEO_PROFILE, str(destination)])
        if result.returncode == 0 and destination.exists() and destination.stat().st_size:
            report.append(f"OK VIDEO: {item.name} -> {destination.name}")
        else:
            errors += 1
            destination.unlink(missing_ok=True)
            lines = result.stderr.strip().splitlines()
            report.append(f"ERROR VIDEO: {item.name} — {lines[-1] if lines else 'falló FFmpeg'}")
            print("  Falló la conversión; consultá INFORME.txt.")
    for i, item in enumerate(music, 1):
        destination = unique_path(music_dir, item.stem + ".mp3")
        print(f"[MÚSICA {i}/{len(music)}] {item.name}")
        result = run(["ffmpeg", "-nostdin", "-y", "-i", str(item), "-vn",
                      "-c:a", "libmp3lame", "-b:a", "192k", str(destination)])
        if result.returncode == 0 and destination.exists() and destination.stat().st_size:
            report.append(f"OK MÚSICA: {item.name} -> {destination.name}")
        else:
            errors += 1
            destination.unlink(missing_ok=True)
            lines = result.stderr.strip().splitlines()
            report.append(f"ERROR MÚSICA: {item.name} — {lines[-1] if lines else 'falló FFmpeg'}")
    report.extend(["", f"Errores: {errors}",
                   "Video: MP4 / H.264 / 960x540 / 25 FPS / AAC",
                   "Música: MP3 / 192 kbps",
                   "Probar compatibilidad en MyLink con el vehículo estacionado."])
    (root / "INFORME.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"\nPendrive preparado: {root}\nErrores: {errors}")
    return 1 if errors else 0

def main() -> int:
    parser = argparse.ArgumentParser(description="Prepara medios para un pendrive HAKU/MyLink.")
    parser.add_argument("--source", required=True, type=Path, help="Carpeta de videos y música")
    parser.add_argument("--usb", required=True, type=Path, help="Raíz del pendrive; no se formatea")
    args = parser.parse_args()
    return prepare(args.source.expanduser().resolve(), args.usb.expanduser().resolve())

if __name__ == "__main__":
    sys.exit(main())

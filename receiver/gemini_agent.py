import base64
import json
import logging
import queue
import threading
import time
from pathlib import Path

import requests

from shared.config import ROOT
from receiver.watch_link import publish_answer

log = logging.getLogger("haku.gemini")
INBOX = ROOT / "data" / "inbox"
RESULTS = ROOT / "data" / "results"
PROMPT_DEFAULT = """Analizá la imagen de un examen o pregunta que recibís.
Identificá la pregunta y sus opciones. Elegí la respuesta correcta.
Respondé OBLIGATORIAMENTE en una sola línea y con este formato exacto:
LETRA; explicación breve
Usá solamente A, B, C, D o E para preguntas de opción múltiple.
Para verdadero/falso usá VERDADERO o FALSO.
No agregues saludos, introducciones, Markdown ni texto antes o después.
Si la imagen no permite identificar con seguridad la pregunta o las opciones, respondé:
NO legible; No se puede leer la pregunta con claridad.
La explicación debe ser breve y estar separada de la respuesta por un único punto y coma."""

_jobs = queue.Queue()
_started = False
_start_lock = threading.Lock()


def _load_settings():
    path = ROOT / "config" / "gemini.json"
    if not path.exists():
        raise RuntimeError(f"No existe el archivo de configuración: {path}")
    try:
        cfg = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"El JSON de Gemini no es válido: {exc}") from exc

    api_key = str(cfg.get("api_key", "")).strip()
    if not api_key or api_key == "PEGAR_TU_API_KEY_AQUI":
        raise RuntimeError("Falta configurar api_key en config/gemini.json")
    model = str(cfg.get("model", "gemini-2.5-flash")).strip()
    prompt = str(cfg.get("prompt") or PROMPT_DEFAULT).strip()
    return api_key, model, prompt


def _ask_gemini(image_path: Path, api_key: str, model: str, prompt: str) -> str:
    encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = {
        "contents": [{
            "role": "user",
            "parts": [
                {"inlineData": {"mimeType": "image/jpeg", "data": encoded}},
                {"text": prompt}
            ]
        }],
        "generationConfig": {"temperature": 0.1, "maxOutputTokens": 120}
    }
    response = requests.post(
        url,
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
        json=payload,
        timeout=90
    )
    if not response.ok:
        try:
            detail = response.json().get("error", {}).get("message", response.text)
        except ValueError:
            detail = response.text
        raise RuntimeError(f"Gemini HTTP {response.status_code}: {detail[:700]}")

    data = response.json()
    parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    answer = "\n".join(p.get("text", "") for p in parts if p.get("text")).strip()
    if not answer:
        raise RuntimeError("Gemini devolvió una respuesta vacía.")
    return answer


def _process(filename: str):
    image_path = INBOX / filename
    if not image_path.is_file():
        log.warning("La captura pendiente ya no existe: %s", filename)
        return

    RESULTS.mkdir(parents=True, exist_ok=True)
    result_path = RESULTS / f"{image_path.stem}.txt"
    if result_path.exists():
        log.info("Captura ya procesada; se omite: %s", filename)
        return

    api_key, model, prompt = _load_settings()
    log.info("Enviando captura a Gemini: %s (modelo %s)", filename, model)
    last_error = None
    for attempt in range(1, 3):
        try:
            answer = _ask_gemini(image_path, api_key, model, prompt)
            result_path.write_text(answer + "\n", encoding="utf-8")
            publish_answer(filename, answer)
            log.info("Respuesta Gemini guardada en: %s", result_path)
            log.info("Respuesta: %s", answer.replace("\n", " ")[:300])
            return
        except Exception as exc:
            last_error = exc
            log.warning("Intento %s/2 fallido para %s: %s", attempt, filename, exc)
            if attempt < 2:
                time.sleep(2)
    error_path = RESULTS / f"{image_path.stem}.error.txt"
    error_path.write_text(str(last_error) + "\n", encoding="utf-8")
    log.error("No se pudo analizar %s: %s", filename, last_error)


def _worker():
    while True:
        filename = _jobs.get()
        try:
            _process(filename)
        except Exception:
            log.exception("Error inesperado procesando %s", filename)
        finally:
            _jobs.task_done()


def start_gemini_worker():
    global _started
    with _start_lock:
        if _started:
            return
        _started = True
        try:
            _load_settings()
        except Exception as exc:
            log.warning("Análisis Gemini desactivado: %s", exc)
            _started = False
            return

        RESULTS.mkdir(parents=True, exist_ok=True)
        thread = threading.Thread(target=_worker, name="HAKU-Gemini-Agent", daemon=True)
        thread.start()

        # Recover images received before a restart, without reprocessing completed files.
        for image_path in sorted(INBOX.glob("capture_*.jpg")):
            if not (RESULTS / f"{image_path.stem}.txt").exists():
                _jobs.put(image_path.name)
        log.info("HAKU-Agent conectado a Gemini. Pendientes en cola: %s", _jobs.qsize())


def enqueue_capture(filename: str):
    if not _started:
        return False
    _jobs.put(filename)
    log.info("Captura agregada a la cola de Gemini: %s", filename)
    return True

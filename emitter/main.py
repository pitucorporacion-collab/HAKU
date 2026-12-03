import logging
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from shared.config import emitter_settings
from emitter.screen_capture import capture_primary_monitor
from emitter.sender import send_jpeg
from emitter.mouse_listener import MouseChord


def setup_logging():
    # Keep a diagnostic log beside the portable EXE so failures are visible
    # even when Windows closes the console after a double-click launch.
    root = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parents[1]
    log_dir = root / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_dir / "wallspixel.log", encoding="utf-8"),
        ],
        force=True,
    )
    return logging.getLogger("wallspixel")


def main():
    log = setup_logging()
    try:
        log.info("Iniciando Wallspixel...")
        config = emitter_settings()
        receiver_url = str(config.get("receiver_url", "")).strip()
        if not receiver_url.startswith(("http://", "https://")):
            raise RuntimeError("receiver_url debe comenzar con http:// o https://")

        pool = ThreadPoolExecutor(max_workers=1)

        def capture_and_send():
            try:
                log.info("Gesto detectado. Capturando pantalla principal...")
                jpeg = capture_primary_monitor(int(config.get("jpeg_quality", 88)))
                log.info("Captura lista (%s bytes). Enviando al receptor...", len(jpeg))
                result = send_jpeg(receiver_url, config["token"], jpeg)
                log.info("ENVIO CORRECTO: PC receptora guardó %s (%s bytes).",
                         result["filename"], result["bytes"])
            except Exception:
                log.exception("ERROR al capturar o enviar. Revisá que el receptor esté encendido y la IP/token sean correctos.")

        def submit_capture():
            pool.submit(capture_and_send)

        listener = MouseChord(submit_capture).start()
        log.info("WALLSPIXEL ACTIVO. El proceso debe permanecer abierto.")
        log.info("Para probar: mantené apretado el clic izquierdo y presioná la ruedita del mouse.")
        log.info("Para salir: Ctrl+C en esta ventana. Registro: logs/wallspixel.log")
        listener.join()
        if not listener.is_alive():
            raise RuntimeError("El detector del mouse se detuvo inesperadamente.")
    except KeyboardInterrupt:
        log.info("Wallspixel detenido por el usuario.")
    except Exception:
        log.exception("WALLSPIXEL NO PUDO INICIAR O SE DETUVO.")
        print("\nWallspixel encontró un error. El detalle quedó guardado en logs/wallspixel.log.")
        if getattr(sys, "frozen", False):
            try:
                input("Presioná Enter para cerrar esta ventana...")
            except EOFError:
                pass
        raise SystemExit(1)


if __name__ == "__main__":
    main()

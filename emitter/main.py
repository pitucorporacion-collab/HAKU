import logging
from concurrent.futures import ThreadPoolExecutor

from shared.config import emitter_settings
from emitter.screen_capture import capture_primary_monitor
from emitter.sender import send_jpeg
from emitter.mouse_listener import MouseChord

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("vision-link-emitter")

def main():
    config = emitter_settings()
    if not config.get("receiver_url", "").startswith(("http://", "https://")):
        raise SystemExit("receiver_url must start with http:// or https://")

    pool = ThreadPoolExecutor(max_workers=1)

    def capture_and_send():
        try:
            log.info("Mouse shortcut detected; capturing primary monitor.")
            jpeg = capture_primary_monitor(int(config.get("jpeg_quality", 88)))
            result = send_jpeg(config["receiver_url"], config["token"], jpeg)
            log.info("PC 2 accepted %s (%s bytes)", result["filename"], result["bytes"])
        except Exception:
            log.exception("Capture or transmission failed.")

    def submit_capture():
        pool.submit(capture_and_send)

    listener = MouseChord(submit_capture).start()
    log.info("VISION LINK Emisor activo. Mantén clic izquierdo y pulsa la ruedita.")
    log.info("Para salir, vuelve a esta consola y presiona Ctrl+C.")
    try:
        listener.join()
    except KeyboardInterrupt:
        listener.stop()
        pool.shutdown(wait=False, cancel_futures=True)
        log.info("Emisor detenido.")

if __name__ == "__main__":
    main()

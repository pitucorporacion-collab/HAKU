import logging
from pathlib import Path

from shared.config import ROOT


def main():
    log_dir = ROOT / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "vision-link-receptor.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )

    try:
        # Import inside the try block so configuration errors are also logged
        # and the console remains open for the user to read the message.
        from receiver.main import app, settings
        import uvicorn

        host = settings["host"]
        port = settings["port"]
        logging.info("Iniciando VISION-LINK-Receptor...")
        logging.info("Escuchando en http://%s:%s", host, port)
        logging.info("Health check: http://127.0.0.1:%s/health", port)
        logging.info("Canal Watch/Android: ws://IP-DE-ESTA-PC:%s/watch (Bearer token de receiver.json)", port)
        logging.info("Las capturas se guardan en: %s", ROOT / "data" / "inbox")
        uvicorn.run(app, host=host, port=port, log_level="info")
    except KeyboardInterrupt:
        logging.info("Receptor detenido por el usuario.")
    except Exception:
        logging.exception("VISION-LINK-RECEPTOR NO PUDO INICIAR O SE DETUVO.")
        print("\nEl receptor encontró un error.")
        print(f"Revisá el registro: {log_file}")
        input("Presioná Enter para cerrar esta ventana...")


if __name__ == "__main__":
    main()

import logging
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tkinter as tk

from pynput import keyboard

from shared.config import emitter_settings
from emitter.screen_capture import capture_primary_monitor
from emitter.sender import send_jpeg
from emitter.mouse_listener import MouseChord


def setup_logging():
    # In the portable EXE there is no console: diagnostics go to a file.
    root_dir = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parents[1]
    log_dir = root_dir / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    handlers = [logging.FileHandler(log_dir / "wallspixel.log", encoding="utf-8")]
    if not getattr(sys, "frozen", False):
        handlers.append(logging.StreamHandler(sys.stdout))
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=handlers,
        force=True,
    )
    return logging.getLogger("wallspixel")


def main():
    log = setup_logging()
    root = None
    mouse_listener = None
    hotkey_listener = None
    pool = ThreadPoolExecutor(max_workers=1)

    try:
        log.info("Iniciando Wallspixel...")
        config = emitter_settings()
        receiver_url = str(config.get("receiver_url", "")).strip()
        if not receiver_url.startswith(("http://", "https://")):
            raise RuntimeError("receiver_url debe comenzar con http:// o https://")

        root = tk.Tk()
        root.title("Wallspixel - Estado del emisor")
        root.geometry("390x190")
        root.resizable(False, False)

        status_var = tk.StringVar(value="Activo. Esperando gesto del mouse.")
        connection_var = tk.StringVar(value=f"Receptor: {receiver_url}")
        tk.Label(root, text="WALLSPIXEL", font=("Segoe UI", 15, "bold")).pack(pady=(14, 4))
        tk.Label(root, textvariable=status_var, font=("Segoe UI", 10), wraplength=350).pack(pady=5)
        tk.Label(root, textvariable=connection_var, font=("Segoe UI", 8), wraplength=350, fg="#555555").pack(pady=3)
        tk.Label(root, text="Captura: mantener clic izquierdo + presionar ruedita", font=("Segoe UI", 8)).pack(pady=4)
        tk.Button(root, text="Salir completamente", command=lambda: close_app(), width=22).pack(pady=(7, 10))

        def set_status(message):
            if root.winfo_exists():
                root.after(0, lambda: status_var.set(message))

        def show_window():
            root.deiconify()
            root.lift()
            root.focus_force()

        def hide_window():
            root.withdraw()

        def toggle_window():
            if root.state() == "withdrawn":
                show_window()
            else:
                hide_window()

        def capture_and_send():
            try:
                set_status("Capturando pantalla principal...")
                log.info("Gesto detectado. Capturando pantalla principal...")
                jpeg = capture_primary_monitor(int(config.get("jpeg_quality", 88)))
                log.info("Captura lista (%s bytes). Enviando al receptor...", len(jpeg))
                result = send_jpeg(receiver_url, config["token"], jpeg)
                log.info("ENVIO CORRECTO: PC receptora guardó %s (%s bytes).",
                         result["filename"], result["bytes"])
                set_status(f"Envío correcto: {result['filename']}")
            except Exception:
                log.exception("ERROR al capturar o enviar. Revisá que el receptor esté encendido y la IP/token sean correctos.")
                set_status("Error al enviar. Revisá logs/wallspixel.log.")

        def submit_capture():
            pool.submit(capture_and_send)

        def close_app():
            log.info("Wallspixel detenido por el usuario.")
            try:
                if mouse_listener is not None:
                    mouse_listener.stop()
                if hotkey_listener is not None:
                    hotkey_listener.stop()
                pool.shutdown(wait=False, cancel_futures=True)
            finally:
                root.destroy()

        root.protocol("WM_DELETE_WINDOW", hide_window)
        # Arranca oculto; Ctrl+Alt+H muestra/oculta la ventana de estado.
        root.withdraw()

        mouse_listener = MouseChord(submit_capture).start()
        hotkey_listener = keyboard.GlobalHotKeys({
            "<ctrl>+<alt>+h": lambda: root.after(0, toggle_window)
        })
        hotkey_listener.start()

        log.info("WALLSPIXEL ACTIVO Y OCULTO. Atajo global: Ctrl+Alt+H.")
        log.info("Gesto: mantener clic izquierdo y presionar la ruedita del mouse.")
        root.mainloop()

    except Exception:
        log.exception("WALLSPIXEL NO PUDO INICIAR O SE DETUVO.")
        if root is not None:
            try:
                root.destroy()
            except Exception:
                pass
        raise
    finally:
        try:
            if mouse_listener is not None:
                mouse_listener.stop()
            if hotkey_listener is not None:
                hotkey_listener.stop()
        except Exception:
            pass
        pool.shutdown(wait=False, cancel_futures=True)


if __name__ == "__main__":
    main()

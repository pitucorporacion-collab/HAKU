from pynput import mouse
from threading import Lock
import time

class MouseChord:
    """Trigger once when LEFT is held and the MIDDLE (wheel) button is pressed."""
    def __init__(self, callback):
        self.callback = callback
        self.left_is_down = False
        self.last_trigger = 0.0
        self.lock = Lock()

    def _on_click(self, x, y, button, pressed):
        should_trigger = False
        with self.lock:
            if button == mouse.Button.left:
                self.left_is_down = pressed
            elif button == mouse.Button.middle and pressed:
                now = time.monotonic()
                if self.left_is_down and now - self.last_trigger >= 0.8:
                    self.last_trigger = now
                    should_trigger = True
        if should_trigger:
            self.callback()

    def start(self):
        listener = mouse.Listener(on_click=self._on_click)
        listener.start()
        return listener

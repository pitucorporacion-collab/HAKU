from shared.config import emitter_settings
from emitter.screen_capture import capture_primary_monitor
from emitter.sender import send_jpeg

if __name__ == "__main__":
    config = emitter_settings()
    jpeg = capture_primary_monitor(int(config.get("jpeg_quality", 88)))
    print(send_jpeg(config["receiver_url"], config["token"], jpeg))

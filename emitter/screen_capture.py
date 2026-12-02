from io import BytesIO
import mss
from PIL import Image

def capture_primary_monitor(jpeg_quality: int = 88) -> bytes:
    with mss.mss() as capture:
        shot = capture.grab(capture.monitors[1])
        image = Image.frombytes("RGB", shot.size, shot.rgb)
        output = BytesIO()
        image.save(output, format="JPEG", quality=jpeg_quality, optimize=True)
        return output.getvalue()

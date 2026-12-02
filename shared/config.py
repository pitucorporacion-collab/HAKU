import json
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

def get_token() -> str:
    token = os.getenv("VISION_LINK_TOKEN", "").strip()
    if len(token) < 32 or token.startswith("replace-with-"):
        raise RuntimeError("Configure VISION_LINK_TOKEN in the local .env file (minimum 32 characters).")
    return token

def receiver_settings() -> dict:
    return {
        "token": get_token(),
        "host": os.getenv("VISION_LINK_HOST", "0.0.0.0"),
        "port": int(os.getenv("VISION_LINK_PORT", "8765")),
        "max_image_mb": int(os.getenv("VISION_LINK_MAX_IMAGE_MB", "12")),
    }

def emitter_settings() -> dict:
    config_path = ROOT / "config" / "emitter.json"
    if not config_path.exists():
        raise RuntimeError("Create config/emitter.json by copying config/emitter.example.json.")
    config = json.loads(config_path.read_text(encoding="utf-8"))
    config["token"] = get_token()
    return config

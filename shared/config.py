import json
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# In a PyInstaller build, keep configuration beside the EXE, not in its
# temporary extraction directory. In source mode, use the repository root.
ROOT = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def _read_json_config(name: str) -> dict:
    config_path = ROOT / "config" / name
    if not config_path.exists():
        raise RuntimeError(
            f"Missing {config_path}. Extract the complete portable ZIP, "
            "including its config folder, next to the executable."
        )
    try:
        return json.loads(config_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Invalid JSON in {config_path}: {exc}") from exc


def _validate_token(token: str) -> str:
    token = str(token or "").strip()
    if len(token) < 32 or token.startswith(("CHANGE-THIS", "replace-with-")):
        raise RuntimeError(
            "Set a private token of at least 32 characters in the config JSON. "
            "The emitter and receiver must use the same token."
        )
    return token


def get_token() -> str:
    return _validate_token(os.getenv("VISION_LINK_TOKEN", ""))


def receiver_settings() -> dict:
    config = _read_json_config("receiver.json")
    return {
        "token": _validate_token(config.get("token")),
        "host": config.get("host", "0.0.0.0"),
        "port": int(config.get("port", 8765)),
        "max_image_mb": int(config.get("max_image_mb", 12)),
    }


def emitter_settings() -> dict:
    config = _read_json_config("emitter.json")
    config["token"] = _validate_token(config.get("token"))
    return config

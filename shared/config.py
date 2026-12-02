import json, os, sys
from pathlib import Path
from dotenv import load_dotenv
ROOT = Path(sys.executable).resolve().parent if getattr(sys, 'frozen', False) else Path(__file__).resolve().parents[1]
load_dotenv(ROOT / '.env')
def _read(path, example):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(example.read_text(encoding='utf-8'), encoding='utf-8')
    return json.loads(path.read_text(encoding='utf-8'))
def _token(config):
    token = str(config.get('token') or os.getenv('VISION_LINK_TOKEN', '')).strip()
    if len(token) < 32 or token.startswith('CHANGE-THIS'):
        raise RuntimeError('Edit the local config JSON and set a private token of at least 32 characters.')
    return token
def receiver_settings():
    c = _read(ROOT/'config/receiver.json', ROOT/'config/receiver.example.json'); c['token']=_token(c)
    c['host']=c.get('host','0.0.0.0'); c['port']=int(c.get('port',8765)); c['max_image_mb']=int(c.get('max_image_mb',12)); return c
def emitter_settings():
    c = _read(ROOT/'config/emitter.json', ROOT/'config/emitter.example.json'); c['token']=_token(c); return c

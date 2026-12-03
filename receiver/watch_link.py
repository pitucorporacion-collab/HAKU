import asyncio
import json
import logging
import threading
from datetime import datetime, timezone
from pathlib import Path

from fastapi import WebSocket

from shared.config import ROOT

log = logging.getLogger("vision_link.watch")
LATEST_FILE = ROOT / "data" / "watch" / "latest.json"

_clients: set[WebSocket] = set()
_clients_lock = threading.RLock()
_event_loop: asyncio.AbstractEventLoop | None = None


def configure_event_loop(loop: asyncio.AbstractEventLoop) -> None:
    global _event_loop
    _event_loop = loop


async def connect_client(websocket: WebSocket) -> None:
    with _clients_lock:
        _clients.add(websocket)
    if LATEST_FILE.is_file():
        try:
            latest = json.loads(LATEST_FILE.read_text(encoding="utf-8"))
            await websocket.send_json(latest)
        except Exception:
            log.exception("No se pudo enviar la última respuesta al dispositivo")


async def disconnect_client(websocket: WebSocket) -> None:
    with _clients_lock:
        _clients.discard(websocket)


async def _broadcast(payload: dict) -> None:
    with _clients_lock:
        clients = list(_clients)
    if not clients:
        return
    results = await asyncio.gather(
        *(client.send_json(payload) for client in clients),
        return_exceptions=True,
    )
    for client, result in zip(clients, results):
        if isinstance(result, Exception):
            log.warning("Se perdió un cliente Watch; se desconecta: %s", result)
            await disconnect_client(client)


def publish_answer(filename: str, answer: str) -> None:
    payload = {
        "type": "answer",
        "id": Path(filename).stem,
        "filename": filename,
        "answer": answer.strip(),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    LATEST_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary = LATEST_FILE.with_suffix(".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    temporary.replace(LATEST_FILE)

    loop = _event_loop
    if loop and loop.is_running():
        try:
            asyncio.run_coroutine_threadsafe(_broadcast(payload), loop)
        except RuntimeError:
            log.exception("No se pudo programar el envío al reloj")
    else:
        log.info("Respuesta guardada para el próximo dispositivo: %s", payload["id"])

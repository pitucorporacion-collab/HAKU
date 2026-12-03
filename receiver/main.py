from datetime import datetime, timezone
from pathlib import Path
import secrets
import logging
import asyncio

from fastapi import FastAPI, Header, HTTPException, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse
import uvicorn

from shared.config import ROOT, receiver_settings
from receiver.gemini_agent import start_gemini_worker, enqueue_capture
from receiver.watch_link import configure_event_loop, connect_client, disconnect_client

settings = receiver_settings()
app = FastAPI(title="VISION LINK Receiver", version="0.3.0")
inbox = ROOT / "data" / "inbox"
inbox.mkdir(parents=True, exist_ok=True)
max_bytes = settings["max_image_mb"] * 1024 * 1024
log = logging.getLogger("vision_link.receiver")


def authorize(authorization: str | None) -> None:
    expected = "Bearer " + settings["token"]
    if not authorization or not secrets.compare_digest(authorization, expected):
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.on_event("startup")
async def startup_event():
    configure_event_loop(asyncio.get_running_loop())
    start_gemini_worker()


@app.get("/health")
def health():
    return {"status": "online", "service": "VISION LINK Receiver", "version": "0.3.0"}


@app.websocket("/watch")
async def watch_endpoint(websocket: WebSocket):
    authorization = websocket.headers.get("authorization")
    expected = "Bearer " + settings["token"]
    if not authorization or not secrets.compare_digest(authorization, expected):
        await websocket.close(code=4401, reason="Unauthorized")
        return

    await websocket.accept()
    await connect_client(websocket)
    log.info("Dispositivo Watch/Android conectado")
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        await disconnect_client(websocket)
        log.info("Dispositivo Watch/Android desconectado")


@app.post("/capture")
async def receive_capture(request: Request, authorization: str | None = Header(default=None)):
    authorize(authorization)
    if not request.headers.get("content-type", "").lower().startswith("image/jpeg"):
        raise HTTPException(status_code=415, detail="Only image/jpeg is accepted")

    body = await request.body()
    if not body:
        raise HTTPException(status_code=400, detail="Empty image")
    if len(body) > max_bytes:
        raise HTTPException(status_code=413, detail="Image exceeds configured size limit")
    if not (body.startswith(bytes.fromhex("ffd8")) and body.endswith(bytes.fromhex("ffd9"))):
        raise HTTPException(status_code=400, detail="Invalid JPEG payload")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    filename = f"capture_{stamp}.jpg"
    destination = inbox / filename
    destination.write_bytes(body)

    queued = enqueue_capture(filename)
    if not queued:
        log.warning("Captura guardada pero Gemini no está activo: %s", filename)
    return JSONResponse({
        "accepted": True,
        "filename": filename,
        "bytes": len(body),
        "gemini_queued": queued
    })


if __name__ == "__main__":
    uvicorn.run(app, host=settings["host"], port=settings["port"])

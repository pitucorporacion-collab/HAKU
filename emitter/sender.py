import requests

def send_jpeg(receiver_url: str, token: str, jpeg_bytes: bytes, timeout: int = 20) -> dict:
    response = requests.post(
        receiver_url.rstrip("/") + "/capture",
        data=jpeg_bytes,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "image/jpeg"},
        timeout=timeout,
    )
    response.raise_for_status()
    return response.json()

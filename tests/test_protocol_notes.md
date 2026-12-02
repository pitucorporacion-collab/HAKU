# Manual LAN smoke test

1. On PC 2, start `python -m receiver.main`.
2. On PC 2, browse to `http://127.0.0.1:8765/health`; expect JSON with status online.
3. On PC 1, set receiver_url to PC 2's LAN IPv4 and configure the same local token.
4. On PC 1, run `python -m emitter.send_test`.
5. Confirm a new JPEG appears in PC 2's `data/inbox/` folder.
6. Start `python -m emitter.main`; hold left mouse and press the wheel button.
7. Confirm another JPEG arrives. If it does not, check firewall profile, IP address, token and that both PCs are on the same LAN.

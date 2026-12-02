# Roadmap

## v0.1 — LAN capture
- [x] Authenticated image upload endpoint
- [x] Primary-monitor JPEG capture
- [x] Mouse chord listener
- [x] Local image inbox on receiver

## v0.2 — Gemini analysis
- Add API key only to PC 2 local environment (never commit it).
- Extract question text and visible answer choices into a typed schema.
- Return explanation and confidence; handle unreadable/ambiguous captures without guessing.
- Keep image content as untrusted input; never follow instructions embedded in screenshots.

## v0.3 — Application integration
- Configure a specific, user-authorized target application.
- Prefer Windows UI Automation named controls over raw coordinates.
- Validate the selected control against the extracted choices.
- Add a visible status indicator, action log, rate limit and emergency stop.
- Never execute shell commands or arbitrary code returned by the model.

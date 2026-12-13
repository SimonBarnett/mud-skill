---
name: mud-spectator
description: >
  Local spectator page for a MUD play log: dual-stack HTTP on port 8765 and
  Server-Sent Events when the log changes. Use when the user says spectator,
  live console, 8765, or /mud-spectator. Does not stamp ready for human UAT.
---

# MUD spectator

Companion to `mud-skill`. The page is `tools/spectator.py` in this repo.
Playtest 2026-12-13. No passwords in the log the page reads.

## LOCKED

1. Run `python tools/spectator.py` from the session directory that contains
   `play-console.txt`. It serves port 8765.
2. Bind IPv6 `::` with `IPV6_V6ONLY` off so both `http://127.0.0.1:8765/` and
   `http://localhost:8765/` answer. An IPv4-only bind on 127.0.0.1 leaves
   localhost (`::1`) unable to connect.
3. `GET /` is a static page. `EventSource('/events')` replaces the log and
   scrolls to the bottom when the server sends a new frame. Do not use a timed
   meta refresh. After this page replaces an older refresh page, reload once.
4. `GET /events` is `text/event-stream`. Poll `play-console.txt` about every
   0.2s and send JSON of the rendered HTML only when that HTML changes. Keep
   the last 500 lines. HTML-escape each line.
5. Lines that start with `>> ` are sent commands. Render them as gold `.cmd`
   spans. The header should say the page updates when a command is sent or the
   screen changes.

## Do not

- Serve account files or echo a password into the page or the log.
- Stamp ready for human UAT (Bob only).

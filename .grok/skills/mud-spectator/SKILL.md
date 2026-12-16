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
   the last 500 lines. HTML-escape text. Do not escape it a second time after
   painting spans.
5. Lines that start with `>> ` are sent commands. Render them as gold `.cmd`
   spans and reset colour state. The header should say the page updates when a
   command is sent or the screen changes.
6. Keep SGR sequences (ESC codes that end in `m`) in the play log. The page
   turns them into inline CSS: 16 colours, bold, 256-colour (`38;5` / `48;5`)
   and truecolour (`38;2` / `48;2`). Colour state carries across lines until a
   command line. Discworld resets with `0`, `39`, `49`, and `0;10` between
   glyphs (map marks, weather, exits, bold `Hint:`). Lift black (`30`) so it
   stays readable on the dark page. `term xterm256` is the setting the ribbon
   hint names when the client can paint 256 colours. Strip non-SGR escapes.
   Still strip all escapes before matching game text for commands.

## Do not

- Serve account files or echo a password into the page or the log.
- Stamp ready for human UAT (Bob only).

"""Spectator page. Pushes the log whenever a command or screen is written.

Run from the session directory that contains play-console.txt:
    python tools/spectator.py
Then open http://127.0.0.1:8765/ or http://localhost:8765/.
"""
import json
import socket
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path.cwd()
LOG = ROOT / "play-console.txt"
PORT = 8765

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>MUD spectator</title>
<style>
  body { margin: 0; background: #12140f; color: #d7d2c4; font: 15px/1.45 Consolas, monospace; }
  header { position: sticky; top: 0; padding: 12px 16px; background: #1c2118; border-bottom: 1px solid #3a4230; }
  h1 { margin: 0; font-size: 16px; color: #e6d39a; }
  p { margin: 4px 0 0; color: #8d927f; }
  #log { padding: 16px; white-space: pre-wrap; }
  .cmd { color: #f0d060; background: #2a2614; display: block; margin: 10px 0 4px; padding: 2px 6px; }
</style>
</head>
<body>
<header>
  <h1>MUD spectator</h1>
  <p id="status">Waiting for the next command or screen.</p>
</header>
<div id="log">(waiting for the game)</div>
<script>
const log = document.getElementById('log');
const status = document.getElementById('status');
const source = new EventSource('/events');
source.onopen = () => { status.textContent = 'Live. Updates when a command is sent or the screen changes.'; };
source.onerror = () => { status.textContent = 'Reconnecting...'; };
source.onmessage = (event) => {
  log.innerHTML = JSON.parse(event.data);
  window.scrollTo(0, document.body.scrollHeight);
};
</script>
</body>
</html>
"""


def render_log() -> str:
    if not LOG.exists():
        return "(waiting for the game)"
    text = LOG.read_text(encoding="utf-8", errors="replace")
    parts = []
    for line in text.splitlines():
        if line.startswith(">> "):
            parts.append(f'<span class="cmd">{escape(line)}</span>')
        else:
            parts.append(escape(line))
    body = "\n".join(parts[-500:])
    return body or "(waiting for the game)"


def escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/events"):
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "keep-alive")
            self.end_headers()
            last = None
            try:
                while True:
                    html = render_log()
                    if html != last:
                        payload = json.dumps(html)
                        self.wfile.write(f"data: {payload}\n\n".encode("utf-8"))
                        self.wfile.flush()
                        last = html
                    time.sleep(0.2)
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                return
            return
        data = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        return


class DualServer(ThreadingHTTPServer):
    address_family = socket.AF_INET6
    daemon_threads = True

    def server_bind(self):
        self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
        super().server_bind()


if __name__ == "__main__":
    DualServer(("::", PORT), Handler).serve_forever()

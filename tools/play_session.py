"""Stay logged in. Append lines to cmds.txt; transcript goes to play-console.txt.

Run from the directory that holds account.txt. The password stays in that file
and is redacted in the transcript. Do not start a second copy: startup clears
cmds.txt and play-console.txt.
"""
import re
import socket
import time
from pathlib import Path

ROOT = Path.cwd()
CMDS = ROOT / "cmds.txt"
OUT = ROOT / "play-console.txt"
ACCT = ROOT / "account.txt"

IAC, SE, SB = 255, 240, 250
WILL, WONT, DO, DONT = 251, 252, 253, 254
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]|\x1b\][^\x07]*(?:\x07|\x1b\\)|\x1b.")
MOVES = {
    "quit", "south", "north", "east", "west",
    "northeast", "northwest", "southeast", "southwest", "up", "down",
}


def strip_text(data: bytes) -> str:
    text = data.decode("latin-1", errors="replace")

    def keep_colour(match: re.Match) -> str:
        token = match.group(0)
        return token if token.endswith("m") else ""

    return ANSI.sub(keep_colour, text).replace("\r", "").replace("\x00", "")


def load_account() -> tuple[str, int, str, str]:
    fields = {}
    for line in ACCT.read_text(encoding="utf-8").splitlines():
        if ": " not in line:
            continue
        key, value = line.split(": ", 1)
        fields[key] = value
    try:
        return fields["host"], int(fields["port"]), fields["name"], fields["password"]
    except KeyError as exc:
        raise SystemExit("account.txt needs host, port, name, and password") from exc


class Session:
    def __init__(self, host: str, port: int, password: str):
        self.password = password
        self.sock = socket.create_connection((host, port), timeout=20)
        self.sock.settimeout(0.4)
        self.closed = False

    def close(self):
        self.closed = True
        try:
            self.sock.close()
        except OSError:
            pass

    def _telnet(self, data: bytes) -> bytes:
        out = bytearray()
        replies = bytearray()
        i = 0
        n = len(data)
        while i < n:
            if data[i] != IAC:
                out.append(data[i])
                i += 1
                continue
            if i + 1 >= n:
                break
            cmd = data[i + 1]
            if cmd == IAC:
                out.append(IAC)
                i += 2
                continue
            if cmd in (WILL, WONT, DO, DONT):
                if i + 2 >= n:
                    break
                opt = data[i + 2]
                if cmd == DO:
                    replies += bytes([IAC, WONT, opt])
                elif cmd == WILL:
                    replies += bytes([IAC, DONT, opt])
                i += 3
                continue
            if cmd == SB:
                end = data.find(bytes([IAC, SE]), i + 2)
                if end < 0:
                    break
                i = end + 2
                continue
            i += 2
        if replies:
            self.sock.sendall(replies)
        return bytes(out)

    def read_for(self, seconds: float, quiet: float = 1.2) -> str:
        end = time.time() + seconds
        last = time.time()
        chunks = []
        while time.time() < end:
            try:
                data = self.sock.recv(8192)
            except socket.timeout:
                if chunks and time.time() - last >= quiet:
                    break
                continue
            except OSError:
                self.closed = True
                chunks.append("\n[[EOF]]\n")
                break
            if not data:
                self.closed = True
                chunks.append("\n[[EOF]]\n")
                break
            text = strip_text(self._telnet(data))
            if text:
                chunks.append(text)
                last = time.time()
        got = "".join(chunks)
        if self.password:
            got = got.replace(self.password, "********")
        return got

    def write(self, text: str) -> None:
        with OUT.open("a", encoding="utf-8") as handle:
            handle.write(text)
        print(text, end="", flush=True)

    def send(self, line: str) -> None:
        self.sock.sendall((line + "\n").encode("latin-1", errors="replace"))
        shown = "********" if line == self.password else line
        self.write(f"\n>> {shown!r}\n")


def main() -> None:
    host, port, name, password = load_account()
    OUT.write_text("", encoding="utf-8")
    CMDS.write_text("", encoding="utf-8")
    sess = Session(host, port, password)
    try:
        banner = sess.read_for(12, quiet=1.0)
        sess.write(banner)
        if "Your choice:" not in banner:
            extra = sess.read_for(8, quiet=1.0)
            sess.write(extra)
        sess.send(name)
        blob = sess.read_for(12, quiet=1.0)
        sess.write(blob)
        if "password" in blob.lower():
            sess.send(password)
            blob = sess.read_for(12, quiet=1.0)
            sess.write(blob)
        if "throw the other copy out" in blob.lower():
            sess.send("y")
            blob = sess.read_for(15, quiet=1.4)
            sess.write(blob)
        if "obvious exits" not in blob.lower():
            more = sess.read_for(20, quiet=1.6)
            sess.write(more)
        offset = 0
        idle = time.time() + 600
        while time.time() < idle and not sess.closed:
            if not CMDS.exists():
                time.sleep(0.3)
                continue
            pending = CMDS.read_text(encoding="utf-8")
            if offset > len(pending):
                offset = 0
            fresh = pending[offset:]
            if not fresh.strip():
                extra = sess.read_for(0.8, quiet=0.5)
                if extra.strip():
                    sess.write(extra)
                    idle = time.time() + 600
                continue
            offset = len(pending)
            for raw in fresh.splitlines():
                cmd = raw.strip("\n")
                if cmd == "[[BLANK]]":
                    sess.send("")
                    got = sess.read_for(12, quiet=1.4)
                    sess.write(got)
                    idle = time.time() + 600
                    continue
                if cmd == "":
                    continue
                if cmd == "[[QUITSESSION]]":
                    return
                sess.send(cmd)
                wait = 4 if cmd in MOVES else 2
                got = sess.read_for(wait, quiet=0.4)
                sess.write(got)
                idle = time.time() + 600
                if "[[EOF]]" in got:
                    return
                low = got.lower()
                if (
                    "return to continue" in low
                    or "press return" in low
                    or "h for help" in low
                ):
                    sess.send("")
                    got = sess.read_for(10, quiet=1.2)
                    sess.write(got)
    finally:
        sess.close()


if __name__ == "__main__":
    main()

import fcntl
import os
import pty
import re
import select
import struct
import subprocess
import termios
import time
import tty
from pathlib import Path
import sys

base = Path.cwd()
exe = (Path(sys.argv[1]) if len(sys.argv) > 1 else base / "video-recuperado.elf").resolve()
moves = (Path(sys.argv[2]) if len(sys.argv) > 2 else base / "movimentos.txt").read_text().strip()
master, slave = pty.openpty()
fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 32, 80, 0, 0))
tty.setraw(slave)
p = subprocess.Popen(
    [str(exe)],
    stdin=slave, stdout=slave, stderr=slave,
    close_fds=True,
)
os.close(slave)
output = bytearray()


def drain(timeout=0.05):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        ready, _, _ = select.select([master], [], [], 0.005)
        if ready:
            try:
                chunk = os.read(master, 65536)
            except OSError:
                break
            if not chunk:
                break
            output.extend(chunk)
            if len(output) > 10_000_000:
                del output[:5_000_000]


drain(0.15)
for i, move in enumerate(moves, 1):
    if p.poll() is not None:
        print("exited early at move", i)
        break
    os.write(master, move.encode())
    drain(0.01)
    if i % 25 == 0:
        print("sent", i, "of", len(moves), "output bytes", len(output), flush=True)
drain(0.3)
if p.poll() is None:
    os.write(master, b"q")
    drain(0.1)
try:
    p.wait(timeout=2)
except subprocess.TimeoutExpired:
    p.kill()
    p.wait()
(base / "saida-sokoban.bin").write_bytes(output)
print("código de saída", p.returncode, "bytes de tela", len(output))
plain = re.sub(rb"\x1b(?:\[[0-9;?]*[A-Za-z]|\][^\x07]*\x07)", b"", output)
linhas = re.findall(rb"([A-Z]{3}) ([A-Z]{5})", plain)
if len(linhas) < 2:
    raise SystemExit("Não foi possível ler a linha final do tabuleiro")
inicio, fim = linhas[-1]
print("Código do tabuleiro:", (inicio + b"-" + fim).decode())
os.close(master)

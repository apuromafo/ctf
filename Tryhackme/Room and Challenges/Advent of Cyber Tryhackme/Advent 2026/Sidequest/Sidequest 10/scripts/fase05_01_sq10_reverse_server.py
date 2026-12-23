#!/usr/bin/env python3
# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
"""Emparelha uma conexão SSH local com o relay reverso do stream-web."""

import os
import queue
import select
import socket
import threading
import time


REVERSE_BIND = (os.environ["SQ10_VPN_IP"], int(os.environ.get("SQ10_REVERSE_PORT", "45679")))
LOCAL_BIND = ("127.0.0.1", int(os.environ.get("SQ10_LOCAL_PORT", "2200")))
EXPECTED_PEER = os.environ["SQ10_STREAM_WEB_IP"]
MAX_UNPAIRED_AGE = 30
reverse_clients = queue.Queue()


def listener(address):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(address)
    sock.listen(16)
    print(f"Listening on {address[0]}:{address[1]}", flush=True)
    return sock


def accept_reverse(sock):
    while True:
        conn, addr = sock.accept()
        if addr[0] != EXPECTED_PEER:
            print(f"Rejected reverse peer {addr}", flush=True)
            conn.close()
            continue
        conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        print(f"Reverse peer connected: {addr}", flush=True)
        reverse_clients.put((time.monotonic(), conn))


def bridge(local, remote):
    print("Paired local SSH connection with reverse peer", flush=True)
    socks = [local, remote]
    try:
        while True:
            ready, _, _ = select.select(socks, [], [], 180)
            if not ready:
                continue
            for src in ready:
                data = src.recv(65536)
                if not data:
                    return
                (remote if src is local else local).sendall(data)
    except (OSError, ConnectionError) as exc:
        print(f"Bridge closed: {exc}", flush=True)
    finally:
        local.close()
        remote.close()


def main():
    rev_listener = listener(REVERSE_BIND)
    local_listener = listener(LOCAL_BIND)
    threading.Thread(target=accept_reverse, args=(rev_listener,), daemon=True).start()
    try:
        while True:
            local, addr = local_listener.accept()
            print(f"Local SSH client connected: {addr}", flush=True)
            try:
                while True:
                    queued_at, remote = reverse_clients.get(timeout=15)
                    if time.monotonic() - queued_at <= MAX_UNPAIRED_AGE:
                        break
                    print("Discarded expired reverse peer", flush=True)
                    remote.close()
            except queue.Empty:
                print("No reverse peer available", flush=True)
                local.close()
                continue
            threading.Thread(target=bridge, args=(local, remote), daemon=True).start()
    except KeyboardInterrupt:
        print("Shutting down", flush=True)
    finally:
        local_listener.close()
        rev_listener.close()


if __name__ == "__main__":
    main()

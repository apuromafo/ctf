#!/usr/bin/env python3
# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
"""Local TCP forward and SOCKS5 through an authorized Windows SMB named pipe."""

import argparse
import os
import socket
import socketserver
import struct
import threading
import time
import uuid

from impacket.smbconnection import SMBConnection


def open_pipe(settings):
    conn = SMBConnection(settings.parent_name, settings.parent_ip,
                         sess_port=445, timeout=20)
    conn.kerberosLogin(settings.username, "", settings.domain, useCache=True)
    tid = conn.connectTree("IPC$")
    for attempt in range(40):
        try:
            conn.waitNamedPipe(tid, settings.pipe_path)
            fid = conn.openFile(tid, settings.pipe_path, desiredAccess=0x12019F,
                                creationOption=0x40, fileAttributes=0x80)
            break
        except Exception as exc:
            if not any(code in str(exc) for code in
                       ("STATUS_PIPE_NOT_AVAILABLE", "STATUS_PIPE_BUSY")) or attempt == 39:
                raise
            time.sleep(0.1)
    conn.setTimeout(1000000)
    return conn, tid, fid


def close_pipe(channel):
    if channel is None:
        return
    conn, tid, fid = channel
    try:
        conn.closeFile(tid, fid)
    except Exception:
        pass
    try:
        conn.disconnectTree(tid)
    except Exception:
        pass
    try:
        conn.logoff()
    except Exception:
        pass


def read_pipe(channel, size):
    conn, tid, fid = channel
    return conn.readFile(tid, fid, bytesToRead=size)


def write_pipe(channel, data):
    conn, tid, fid = channel
    for offset in range(0, len(data), 8192):
        conn.writeFile(tid, fid, data[offset:offset + 8192])


class Handler(socketserver.BaseRequestHandler):
    def relay(self, target, connected=None):
        up = down = None
        try:
            settings = self.server.settings
            host = target[0].encode("ascii")
            if len(host) > 255:
                raise ValueError("target hostname too long")
            flow_id = uuid.uuid4().bytes
            up = open_pipe(settings)
            down = open_pipe(settings)
            for channel, role in ((up, 0), (down, 1)):
                hello = b"PB01" + flow_id + struct.pack("!BBH", role, len(host), target[1]) + host
                write_pipe(channel, hello)
            status = read_pipe(down, 1)
            if status != b"\x00":
                raise RuntimeError("parent could not connect to target")
            print(f"target connected: {target[0]}:{target[1]}", flush=True)
            if connected is not None:
                connected()

            def upload():
                try:
                    while True:
                        chunk = self.request.recv(8192)
                        if not chunk:
                            break
                        write_pipe(up, chunk)
                except (OSError, Exception):
                    pass
                finally:
                    close_pipe(up)

            worker = threading.Thread(target=upload, daemon=True)
            worker.start()
            while True:
                try:
                    chunk = read_pipe(down, 8192)
                except Exception as exc:
                    if "STATUS_PIPE_BROKEN" in str(exc):
                        break
                    raise
                if not chunk:
                    break
                self.request.sendall(chunk)
        except Exception as exc:
            print(f"bridge flow error: {type(exc).__name__}: {exc}", flush=True)
        finally:
            try:
                self.request.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            close_pipe(down)
            if up is not None:
                close_pipe(up)

    def handle(self):
        self.relay(self.server.target)


def recv_exact(sock, length):
    result = bytearray()
    while len(result) < length:
        chunk = sock.recv(length - len(result))
        if not chunk:
            raise EOFError("SOCKS client disconnected")
        result.extend(chunk)
    return bytes(result)


class SocksHandler(Handler):
    def handle(self):
        try:
            version, count = recv_exact(self.request, 2)
            methods = recv_exact(self.request, count)
            if version != 5 or 0 not in methods:
                self.request.sendall(b"\x05\xff")
                return
            self.request.sendall(b"\x05\x00")
            version, command, _, address_type = recv_exact(self.request, 4)
            if version != 5 or command != 1:
                self.request.sendall(b"\x05\x07\x00\x01" + b"\x00" * 6)
                return
            if address_type == 1:
                host = socket.inet_ntoa(recv_exact(self.request, 4))
            elif address_type == 3:
                length = recv_exact(self.request, 1)[0]
                host = recv_exact(self.request, length).decode("ascii")
            else:
                self.request.sendall(b"\x05\x08\x00\x01" + b"\x00" * 6)
                return
            port = struct.unpack("!H", recv_exact(self.request, 2))[0]
            success = b"\x05\x00\x00\x01" + b"\x00" * 6
            self.relay((host, port), lambda: self.request.sendall(success))
        except (EOFError, OSError, ValueError) as exc:
            print(f"SOCKS error: {type(exc).__name__}: {exc}", flush=True)


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--parent-ip", required=True)
    parser.add_argument("--parent-name", required=True)
    parser.add_argument("--username", required=True)
    parser.add_argument("--domain", required=True)
    parser.add_argument("--pipe-name", required=True)
    parser.add_argument("--listen", type=int)
    parser.add_argument("--target")
    parser.add_argument("--port", type=int)
    parser.add_argument("--socks", type=int)
    args = parser.parse_args()
    if not os.environ.get("KRB5CCNAME"):
        parser.error("KRB5CCNAME must point to a valid CIFS ccache")
    if args.listen is None and args.socks is None:
        parser.error("select --listen or --socks")
    if args.listen is not None and (args.target is None or args.port is None):
        parser.error("--listen requires --target and --port")
    if not args.pipe_name.isascii() or not args.pipe_name.replace("_", "").replace("-", "").isalnum():
        parser.error("--pipe-name must use ASCII letters, digits, underscore or hyphen")
    args.pipe_path = "\\" + args.pipe_name
    servers = []
    try:
        if args.listen is not None:
            server = Server(("127.0.0.1", args.listen), Handler)
            server.target = (args.target, args.port)
            server.settings = args
            servers.append(server)
            print(f"127.0.0.1:{args.listen} -> {args.target}:{args.port}", flush=True)
        if args.socks is not None:
            server = Server(("127.0.0.1", args.socks), SocksHandler)
            server.settings = args
            servers.append(server)
            print(f"SOCKS5 127.0.0.1:{args.socks} -> SMB named pipe", flush=True)
        for server in servers[1:]:
            threading.Thread(target=server.serve_forever, daemon=True).start()
        servers[0].serve_forever()
    finally:
        for server in servers:
            server.server_close()


if __name__ == "__main__":
    main()

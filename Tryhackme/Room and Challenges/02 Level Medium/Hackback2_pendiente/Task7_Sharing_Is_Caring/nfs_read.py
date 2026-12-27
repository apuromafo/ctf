#!/usr/bin/env python3
"""Minimal NFSv3 (AUTH_UNIX) client for HackBack2 - Sharing Is Caring.

No nfs-common / root privileges on Linux required: binds a privileged source
port (<1024) before connecting, exactly like the Linux NFS client does.

Usage:
  python nfs_read.py <host> <export> [path ...]          # list directory
  python nfs_read.py <host> <export> <file> --read       # print file contents

Examples (from Windows PowerShell or Linux):
  python nfs_read.py 10.80.150.92 /mnt/notes
  python nfs_read.py 10.80.150.92 /mnt/notes creds.txt --read
"""
import socket
import struct
import sys
import time

HOST = sys.argv[1] if len(sys.argv) > 1 else '10.80.150.92'
EXPORT = sys.argv[2] if len(sys.argv) > 2 else '/mnt/notes'
ARGS = sys.argv[3:]
READ_MODE = '--read' in ARGS
TARGET = [a for a in ARGS if a != '--read']
MOUNTD_PORT = 20048
NFS_PORT = 2049


def u32(v): return struct.pack('>I', v & 0xffffffff)
def u64(v): return struct.pack('>Q', v & 0xffffffffffffffff)
def opaque(b):
    if isinstance(b, str): b = b.encode()
    return u32(len(b)) + b + b'\x00' * ((4 - len(b) % 4) % 4)


def unix_cred(uid=0, gid=0, host='localhost'):
    """AUTH_SYS (flavor 1) credential blob."""
    blob = u32(int(time.time())) + opaque(host) + u32(uid) + u32(gid) + u32(0)
    return u32(1) + opaque(blob)


class XDR:
    def __init__(self, data): self.d = data; self.p = 0
    def u32(self):
        v = struct.unpack('>I', self.d[self.p:self.p+4])[0]; self.p += 4; return v
    def u64(self):
        v = struct.unpack('>Q', self.d[self.p:self.p+8])[0]; self.p += 8; return v
    def opaque(self):
        n = self.u32(); b = self.d[self.p:self.p+n]
        self.p += n + ((4 - n % 4) % 4)
        return b
    def skip(self, n): self.p += n


class Client:
    """NFS ONC-RPC v2 over TCP with record marking and a privileged source port."""
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.s = None
        self.xid = 0x12345670

    def connect(self):
        for src in range(900, 1024):
            s = socket.socket()
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(('0.0.0.0', src))
                s.connect((self.host, self.port))
                s.settimeout(10)
                self.s = s
                return
            except OSError:
                s.close()
        raise RuntimeError('no privileged source port (900-1023) available')

    def recv_exact(self, n):
        b = b''
        while len(b) < n:
            c = self.s.recv(n - len(b))
            if not c: raise RuntimeError('connection closed')
            b += c
        return b

    def call(self, prog, vers, proc, args):
        if self.s is None: self.connect()
        self.xid += 1
        body = (u32(self.xid) + u32(0) + u32(2) + u32(prog) + u32(vers) + u32(proc)
                + unix_cred() + u32(0) + u32(0) + args)
        self.s.sendall(u32(0x80000000 | len(body)) + body)
        size = struct.unpack('>I', self.recv_exact(4))[0] & 0x7fffffff
        data = self.recv_exact(size)
        x = XDR(data)
        assert x.u32() == self.xid, 'xid mismatch'
        assert x.u32() == 1 and x.u32() == 0, 'not an accepted RPC reply'
        x.u32(); x.u32()  # reply verifier (flavor, len)
        acc = x.u32()
        if acc != 0: raise RuntimeError('accept_stat=%d raw=%s' % (acc, data.hex()))
        return x


def fattr3_skip(x):
    """NFSv3 fattr3 is a fixed 84-byte structure."""
    x.skip(84)


def main():
    m = Client(HOST, MOUNTD_PORT)
    x = m.call(100005, 3, 1, opaque(EXPORT))  # MNT3
    status = x.u32()
    print('MNT3 status:', status)
    if status != 0: sys.exit(1)
    fh = x.opaque()

    n = Client(HOST, NFS_PORT)
    for part in TARGET:
        x = n.call(100003, 3, 3, opaque(fh) + opaque(part))  # LOOKUP3
        status = x.u32()
        if status != 0:
            print('LOOKUP3 %r status: %d' % (part, status)); sys.exit(1)
        fh = x.opaque()
        if x.u32(): fattr3_skip(x)  # post_op_attr

    if READ_MODE:
        out = b''
        offset = 0
        while True:
            x = n.call(100003, 3, 6, opaque(fh) + u64(offset) + u32(65536))  # READ3
            status = x.u32()
            if status != 0: raise RuntimeError('READ3 status %d' % status)
            if x.u32(): fattr3_skip(x)  # file_attributes
            count = x.u32()
            eof = x.u32()
            dlen = x.u32()
            out += x.d[x.p:x.p+dlen]
            offset += count
            if eof or count == 0: break
        sys.stdout.buffer.write(out)
    else:
        cookie = u64(0)
        cookieverf = u64(0)
        while True:
            x = n.call(100003, 3, 16, opaque(fh) + cookie + cookieverf
                       + u32(4096) + u32(65536))  # READDIRPLUS3
            status = x.u32()
            if status != 0: raise RuntimeError('READDIRPLUS3 status %d' % status)
            if x.u32(): fattr3_skip(x)  # dir_attributes
            cookieverf = x.d[x.p:x.p+8]; x.skip(8)
            # This server returns entry3 records (fileid, name, cookie, nextentry)
            while True:
                if not x.u32(): break  # nextentry
                fileid = x.u64()
                name = x.opaque().decode('utf-8', 'replace')
                cookie = x.u64()
                print('  %-40s fileid=%-12d cookie=%d' % (name, fileid, cookie))
            if x.u32(): break  # eof
            cookieverf = u64(0)


if __name__ == '__main__':
    main()

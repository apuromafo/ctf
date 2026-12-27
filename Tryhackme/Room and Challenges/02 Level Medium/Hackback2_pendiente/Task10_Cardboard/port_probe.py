import socket, concurrent.futures, sys

HOST = sys.argv[1] if len(sys.argv) > 1 else '10.80.181.217'

def probe(port):
    try:
        s = socket.socket()
        s.settimeout(2.0)
        s.connect((HOST, port))
        try:
            b = s.recv(256)
        except OSError:
            b = b''
        if not b:
            try:
                s.sendall(b'GET / HTTP/1.0\r\nHost: cardboard\r\n\r\n')
                b = s.recv(256)
            except OSError:
                pass
        s.close()
        if b:
            return (port, b[:140])
    except Exception:
        return None
    return None

with concurrent.futures.ThreadPoolExecutor(max_workers=50) as ex:
    for r in ex.map(probe, range(1, 10001)):
        if r:
            print(r[0], repr(r[1]), flush=True)

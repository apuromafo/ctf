import socket, time, sys

HOST = '10.80.181.217'
SEQ = [5555, 3632, 7777]

def knock(proto='tcp', seq=SEQ, gap=0.5):
    for p in seq:
        if proto == 'tcp':
            s = socket.socket()
            s.settimeout(1)
            try: s.connect((HOST, p))
            except Exception as e: print('tcp', p, e)
            s.close()
        else:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.sendto(b'', (HOST, p))
            s.close()
        time.sleep(gap)

def check():
    for p in [21, 22, 23, 25, 80, 443, 2121, 3306, 5555, 3632, 7777, 8080]:
        try:
            s = socket.create_connection((HOST, p), timeout=2)
            s.settimeout(1.5)
            try:
                b = s.recv(120)
            except Exception:
                b = b''
            s.close()
            if b: print('   PORT', p, repr(b[:100]), flush=True)
        except Exception as e:
            print('   PORT', p, 'ERR', type(e).__name__, flush=True)

for proto in ['tcp', 'udp']:
    for seq in [SEQ, list(reversed(SEQ))]:
        print('=== knock', proto, seq, flush=True)
        knock(proto, seq)
        check()

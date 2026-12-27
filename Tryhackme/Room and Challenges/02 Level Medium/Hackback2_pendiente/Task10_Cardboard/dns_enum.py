import socket, struct, random

HOST = '10.80.181.217'

def query(name, rtype):
    tid = random.randint(0, 65535)
    q = struct.pack('>HHHHHH', tid, 0x0100, 1, 0, 0, 0)
    for label in name.split('.'):
        q += bytes([len(label)]) + label.encode()
    q += b'\x00' + struct.pack('>HH', rtype, 1)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(2)
    try:
        s.sendto(q, (HOST, 53))
        d, _ = s.recvfrom(4096)
    except Exception:
        return None
    finally:
        s.close()
    # parse answers
    ancount = struct.unpack('>H', d[6:8])[0]
    p = 12
    for _ in range(struct.unpack('>H', d[4:6])[0]):
        while d[p] != 0: p += d[p] + 1
        p += 5
    out = []
    for _ in range(ancount):
        if d[p] & 0xc0 == 0xc0:
            p += 2
        else:
            while d[p] != 0: p += d[p] + 1
            p += 1
        rt, rc, ttl, rdlen = struct.unpack('>HHIH', d[p:p+10]); p += 10
        rdata = d[p:p+rdlen]; p += rdlen
        if rt in (1, 2, 5, 15, 16):
            if rt == 16:
                parts = []; i = 0
                while i < len(rdata):
                    n = rdata[i]
                    parts.append(rdata[i+1:i+1+n])
                    i += 1 + n
                val = b''.join(parts)
            elif rt in (1, 2, 5):
                parts = []
                i = 0
                while i < len(rdata):
                    n = rdata[i]
                    if n & 0xc0 == 0xc0:
                        break
                    parts.append(rdata[i+1:i+1+n].decode('utf-8', 'replace'))
                    i += 1 + n
                val = '.'.join(parts).encode()
            else:
                val = rdata
            out.append((rt, val.decode('utf-8', 'replace')))
        else:
            out.append((rt, rdata.hex()))
    return out

names = ['cardboard.com', 'ns1.cardboard.com', 'ns2.cardboard.com', 'admin.cardboard.com',
         'mail.cardboard.com', 'www.cardboard.com', 'ftp.cardboard.com', 'flag.cardboard.com',
         'flag1.cardboard.com', 'flag2.cardboard.com', 'flag3.cardboard.com', 'flag4.cardboard.com',
         'flag5.cardboard.com', 'secret.cardboard.com', 'dave.cardboard.com', 'test.cardboard.com',
         'dev.cardboard.com', 'web.cardboard.com', 'mail', 'admin', 'ftp', 'www']
types = [1, 15, 16, 5, 2, 12, 33]
for n in names:
    for rt in types:
        r = query(n, rt)
        if r:
            print('%-25s rt=%-2d %s' % (n, rt, r), flush=True)

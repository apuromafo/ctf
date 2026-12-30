from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

CT = bytes.fromhex('606896a1f71134052436b737ce3c5fe7')
KBASE, IBASE = b'hey', b'seed'

def mk(base, n, fill, mode):
    if mode == 'pad': return (base + bytes([fill]) * n)[:n]
    if mode == 'pre': return (bytes([fill]) * n + base)[-n:]
    if mode == 'rep': return (base * (n // len(base) + 1))[:n]
    if mode == 'xor': return bytes([base[i % len(base)] ^ fill for i in range(n)])

found = 0
for kmode in ('pad', 'pre', 'rep', 'xor'):
    for imode in ('pad', 'pre', 'rep', 'xor'):
        krange = range(256) if kmode in ('pad', 'pre', 'xor') else [0]
        irange = range(256) if imode in ('pad', 'pre', 'xor') else [0]
        for kf in krange:
            key = mk(KBASE, 16, kf, kmode)
            for ivf in irange:
                iv = mk(IBASE, 16, ivf, imode)
                pt = AES.new(key, AES.MODE_CBC, iv).decrypt(CT)
                # check 10 printable + valid PKCS7 padding (6 bytes of 0x06) or any valid unpad with printable
                try:
                    u = unpad(pt, 16)
                    if all(32 <= c < 127 for c in u):
                        print('VALID CBC', kmode, kf, imode, ivf, repr(u), flush=True)
                        found += 1
                except Exception:
                    pass
print('found', found, flush=True)

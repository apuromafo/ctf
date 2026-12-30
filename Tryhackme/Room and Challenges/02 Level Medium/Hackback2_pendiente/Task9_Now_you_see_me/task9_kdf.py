import hashlib, base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

CT = bytes.fromhex('606896a1f71134052436b737ce3c5fe7')
PH = b'alwaysThinkoutsideTheBox'

def evp(password, salt, n, digest='md5', count=1):
    h = getattr(hashlib, digest)
    out, d = b'', b''
    while len(out) < n:
        d = h(d + password + (salt or b'')).digest()
        for _ in range(1, count): d = h(d).digest()
        out += d
    return out[:n]

def candidates():
    for pwd in [b'hey', b'seed', b'heyseed', b'seedhey', PH, b'key=hey', b'iv=seed']:
        for salt in [None, b'seed', b'hey', b'heyseed', b'seedhey', PH[:8], b'12345678']:
            for dig in ['md5', 'sha1', 'sha256', 'sha512']:
                for count in [1, 2, 100, 2048]:
                    blk = evp(pwd, salt, 48, dig, count)
                    yield (f'evp({pwd!r},{salt!r},{dig},{count})', blk[:16], blk[16:32], blk[32:48])
        for salt in [b'seed', b'hey', b'heyseed', PH[:8]]:
            for dig in ['sha1', 'sha256', 'sha512']:
                for it in [1, 100, 1000, 2048, 4096, 10000, 100000]:
                    try:
                        blk = hashlib.pbkdf2_hmac(dig, pwd, salt, it, dklen=48)
                        yield (f'pbkdf2({pwd!r},{salt!r},{dig},{it})', blk[:16], blk[16:32], blk[32:48])
                    except Exception: pass
        for salt in [b'seed', b'hey']:
            try:
                blk = hashlib.scrypt(pwd, salt=salt, n=16384, r=8, p=1, dklen=48)
                yield (f'scrypt({pwd!r},{salt!r})', blk[:16], blk[16:32], blk[32:48])
            except Exception: pass

cts = [('artist', CT), ('b64phrase', base64.b64decode('alwaysThinkoutsideTheBox')[:16])]
n = 0; found = 0
for name, k128, iv, k256 in candidates():
    n += 1
    for ks, key in [(128, k128), (256, k256)]:
        for cname, ct in cts:
            for mode in ('CBC','CFB','OFB'):
                try:
                    pt = AES.new(key, getattr(AES, 'MODE_' + mode), iv).decrypt(ct)
                    try:
                        u = unpad(pt, 16)
                        if all(32 <= c < 127 for c in u):
                            print('VALID', name, ks, cname, mode, repr(u), flush=True); found += 1
                    except Exception: pass
                except Exception: pass
print('tested', n, 'found', found, flush=True)

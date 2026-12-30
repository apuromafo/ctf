import hashlib, itertools
from Crypto.Cipher import AES

CTS = {
 'png_artist': bytes.fromhex('606896a1f71134052436b737ce3c5fe7'),
}
words = ['hey', 'seed', 'alwaysThinkoutsideTheBox', 'alwaysThinkOutsideThebox',
         'alwaysThinkoutsideThebox', 'AlwaysThinkOutsideTheBox', 'heyseed', 'seedhey',
         'key=hey', 'iv=seed', 'key=hey iv=seed']

def deriv(s, n):
    b = s.encode()
    out = []
    for ch in [b'\x00', b' ', b'0', b'x', b'\xff']:
        out.append((f'pad{ch!r}', b.ljust(n, ch)[:n]))
    out.append(('repeat', (b * (n // len(b) + 1))[:n]))
    out.append(('md5', hashlib.md5(b).digest()))
    out.append(('sha256', hashlib.sha256(b).digest()))
    out.append(('sha1', hashlib.sha1(b).digest()))
    out.append(('md5hex', hashlib.md5(b).hexdigest().encode()[:n]))
    out.append(('sha256hex', hashlib.sha256(b).hexdigest().encode()[:n]))
    # openssl EVP_BytesToKey style with no salt
    d = b''
    while len(d) < n + 16:
        d += hashlib.md5(d + b).digest()
    out.append(('evp', d[:n]))
    # unique by value
    seen = set(); res = []
    for name, v in out:
        if len(v) == n and v not in seen:
            seen.add(v); res.append((name, v))
    return res

keys, ivs = [], []
for n in [16, 24, 32]:
    for w in words:
        for name, v in deriv(w, n):
            keys.append((n, w, name, v))
for w in words:
    for name, v in deriv(w, 16):
        ivs.append((w, name, v))

print('keys', len(keys), 'ivs', len(ivs), flush=True)
hits = 0
for cname, ct in CTS.items():
    for kn, kw, km, k in keys:
        for iw, im, iv in ivs:
            for mode in ['CBC', 'CFB', 'OFB']:
                try:
                    pt = AES.new(k, getattr(AES, 'MODE_' + mode), iv).decrypt(ct)
                    if all(32 <= c < 127 for c in pt):
                        print('HIT', cname, kn, kw, km, '|', iw, im, '|', mode, repr(pt), flush=True)
                        hits += 1
                except Exception: pass
print('hits', hits, flush=True)

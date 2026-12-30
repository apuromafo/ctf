import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

CT = bytes.fromhex('606896a1f71134052436b737ce3c5fe7')
PH = 'alwaysThinkoutsideTheBox'
WORDS = ['hey', 'seed', PH, 'alwaysThinkOutsideThebox', 'flag6: alwaysThinkoutsideTheBox',
         'heyseed', 'seedhey', 'key=hey', 'iv=seed', 'key=hey iv=seed',
         'heyseed' + PH, PH + 'hey', PH + 'seed', 'hey' + PH, 'seed' + PH,
         PH[:16], PH[8:], PH[:24]]

def deriv(s, n):
    b = s.encode()
    out = []
    for ch in [b'\x00', b' ', b'0', b'A', b'\xff', b'.', b'_', b'x']:
        out.append((f'pad{ch!r}', (b + ch * n)[:n]))
    out.append(('repeat', (b * (n // max(1, len(b)) + 1))[:n]))
    out.append(('md5', hashlib.md5(b).digest()))
    out.append(('sha256', hashlib.sha256(b).digest()))
    out.append(('sha1', hashlib.sha1(b).digest()))
    out.append(('sha512', hashlib.sha512(b).digest()))
    out.append(('md5hex', hashlib.md5(b).hexdigest().encode()))
    out.append(('sha256hex', hashlib.sha256(b).hexdigest().encode()))
    d = b''
    while len(d) < n + 16:
        d += hashlib.md5(d + b).digest()
    out.append(('evp', d))
    out.append(('raw', b))
    seen = set(); res = []
    for name, v in out:
        if len(v) == n and v not in seen:
            seen.add(v); res.append((name, v))
    return res

keys = []
for n in (16, 24, 32):
    for w in WORDS:
        for nm, v in deriv(w, n):
            keys.append((n, w, nm, v))
ivs = []
for w in WORDS:
    for nm, v in deriv(w, 16):
        ivs.append((w, nm, v))
print('keys', len(keys), 'ivs', len(ivs), flush=True)

def score(pt):
    n = sum(32 <= c < 127 for c in pt)
    pk = None
    try: pk = unpad(pt, 16)
    except Exception: pass
    if pk and all(32 <= c < 127 for c in pk):
        return 100, pk
    if n >= 10 and all(32 <= c < 127 for c in pt[:10]):
        return n, pt[:10]
    return 0, None

best = []
for kn, kw, km, k in keys:
    cands = [('ECB', None)]
    for iw, im, iv in ivs:
        for mode in ('CBC', 'CFB', 'OFB'):
            cands.append((mode, iv))
    for mode, iv in cands:
        try:
            c = AES.new(k, getattr(AES, 'MODE_' + mode), iv) if iv is not None else AES.new(k, AES.MODE_ECB)
            pt = c.decrypt(CT)
            sc, val = score(pt)
            if sc >= 10:
                print('HIT', sc, kn, kw, km, '|', mode, repr(val), 'raw', repr(pt), flush=True)
        except Exception:
            pass
print('DONE', flush=True)

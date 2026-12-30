import hashlib, itertools, base64, re
from Crypto.Cipher import AES

CTS = {
 'png_artist': bytes.fromhex('606896a1f71134052436b737ce3c5fe7'),
 'b64_phrase': base64.b64decode('alwaysThinkoutsideTheBox'),
}

PH = 'alwaysThinkoutsideTheBox'
WORDS = ['hey', 'seed', PH, 'alwaysThinkOutsideThebox', 'flag6: alwaysThinkoutsideTheBox',
         'heyseed', 'seedhey', 'key=hey', 'iv=seed', 'key=hey iv=seed']

def deriv(s, n):
    b = s.encode()
    out = []
    for ch in [b'\x00', b' ', b'0', b'A', b'\xff']:
        out.append((f'pad{ch!r}', (b + ch * n)[:n]))
    out.append(('repeat', (b * (n // len(b) + 1))[:n]))
    out.append(('md5', hashlib.md5(b).digest()))
    out.append(('sha256', hashlib.sha256(b).digest()))
    out.append(('sha1', hashlib.sha1(b).digest()))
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
hits = 0
for cname, ct in CTS.items():
    for kn, kw, km, k in keys:
        cands = [('ECB', None)] if len(ct) == 16 else []
        for iw, im, iv in ivs:
            for mode in ('CBC', 'CFB', 'OFB'):
                cands.append((mode, iv))
        for mode, iv in cands:
            try:
                c = AES.new(k, getattr(AES, 'MODE_' + mode), iv) if iv is not None else AES.new(k, AES.MODE_ECB)
                pt = c.decrypt(ct)
                printable = sum(32 <= x < 127 for x in pt) / len(pt)
                if printable > 0.75 or b'THM' in pt or b'flag' in pt.lower():
                    print('HIT', cname, kn, kw, km, '|', iw if iv is not None else '-', im if iv is not None else '-', '|', mode, repr(pt), flush=True)
                    hits += 1
            except Exception:
                pass
print('hits', hits, flush=True)

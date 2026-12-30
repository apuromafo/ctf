import base64, itertools
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

CT_B64 = 'alwaysThinkOutsideThebox'
ct = base64.b64decode(CT_B64)
print('ct len', len(ct), ct.hex(), flush=True)

def variants(s, n=16):
    b = s.encode()
    out = {'nullpad': b.ljust(n, b'\x00'), 'spacepad': b.ljust(n, b' '),
           'repeat': (b * (n // len(b) + 1))[:n]}
    return out

for kmode, key in variants('hey').items():
    for imode, iv in variants('seed').items():
        for mode in ['CBC','ECB','CFB','OFB','CTR']:
            try:
                c = AES.new(key, getattr(AES, 'MODE_' + mode), iv if mode != 'ECB' and mode != 'CTR' else b'\x00'*16)
                pt = c.decrypt(ct)
                printable = all(32 <= x < 127 for x in pt)
                if printable or b'THM' in pt or b'flag' in pt.lower():
                    print(kmode, imode, mode, repr(pt), 'unpad:', repr(unpad(pt, 16)) if pt[-1] <= 16 else 'n/a', flush=True)
            except Exception as e:
                pass

# Also try key/iv as md5/sha256 of hey/seed
import hashlib
for kf in [hashlib.md5, hashlib.sha256]:
    for vf in [hashlib.md5, hashlib.sha256]:
        key = kf(b'hey').digest()[:16]
        iv = vf(b'seed').digest()[:16]
        pt = AES.new(key, AES.MODE_CBC, iv).decrypt(ct)
        if all(32 <= x < 127 for x in pt):
            print('HASH', kf.__name__, vf.__name__, repr(pt), flush=True)

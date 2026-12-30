import hashlib, base64, itertools
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

CT = bytes.fromhex('606896a1f71134052436b737ce3c5fe7')

def keyvars(s):
    b = s.encode()
    return {
        'null': b.ljust(16, b'\0'),
        'space': b.ljust(16, b' '),
        'repeat': (b * (16 // len(b) + 1))[:16],
        'md5': hashlib.md5(b).digest(),
        'sha256_16': hashlib.sha256(b).digest()[:16],
    }

kvs = keyvars('hey')
ivs = keyvars('seed')
for kn, k in kvs.items():
    for ivn, iv in ivs.items():
        for mode in ['CBC', 'CFB', 'OFB']:
            try:
                pt = AES.new(k, getattr(AES, 'MODE_' + mode), iv).decrypt(CT)
                if all(32 <= x < 127 for x in pt):
                    print('HIT', kn, ivn, mode, repr(pt), 'unpad', repr(unpad(pt,16)) if pt[-1]<=16 else '', flush=True)
            except Exception: pass

# key/iv from phrase
phrase = 'alwaysThinkOutsideThebox'
pvs = keyvars(phrase)
for kn, k in {**kvs, **{'phrase_'+a: b for a,b in pvs.items()}}.items():
    for ivn, iv in {**ivs, **{'phrase_'+a: b for a,b in pvs.items()}}.items():
        for mode in ['CBC', 'CFB', 'OFB']:
            try:
                pt = AES.new(k, getattr(AES, 'MODE_' + mode), iv).decrypt(CT)
                if all(32 <= x < 127 for x in pt):
                    print('HIT2', kn, ivn, mode, repr(pt), 'unpad', repr(unpad(pt,16)) if pt[-1]<=16 else '', flush=True)
            except Exception: pass

# ECB / raw key variants
for kn, k in {**kvs, **{'phrase_'+a: b for a,b in pvs.items()}}.items():
    pt = AES.new(k, AES.MODE_ECB).decrypt(CT)
    if all(32 <= x < 127 for x in pt):
        print('ECB HIT', kn, repr(pt), flush=True)
print('DONE', flush=True)

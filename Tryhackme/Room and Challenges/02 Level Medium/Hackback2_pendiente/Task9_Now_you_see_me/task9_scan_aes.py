import os, sys, struct, zlib
from PIL import Image
import numpy as np
from Crypto.Cipher import AES

ROOT = r'C:\Users\pente\Documents\Github\Github_Apuromafo\ctf\Tryhackme\Room and Challenges\02 Level Medium\Hackback2_pendiente\Task9_Now_you_see_me'
EXTRA = [r'C:\Users\pente\AppData\Local\Temp\opencode\stegoHackBack2.png']

def kdf(s):
    b = s.encode()
    return {
        'null': (b + b'\0' * 16)[:16],
        'space': (b + b' ' * 16)[:16],
        'repeat': (b * (16 // len(b) + 1))[:16],
        'md5': __import__('hashlib').md5(b).digest(),
    }

KEYV = list(kdf('hey').items())
IVV = list(kdf('seed').items())
CIPHERS = []
for kn, k in KEYV:
    for ivn, iv in IVV:
        CIPHERS.append((f'{kn}/{ivn}', AES.new(k, AES.MODE_CBC, iv)))
        CIPHERS.append((f'{kn}/{ivn}:ECB', AES.new(k, AES.MODE_ECB)))

def check(name, data):
    hits = 0
    n = len(data)
    for off in range(0, n - 15):
        ct = data[off:off+16]
        for tag, c in CIPHERS:
            pt = c.decrypt(ct)
            p = pt[-1]
            if 1 <= p <= 16 and pt[-p:] == bytes([p]) * p:
                plain = pt[:-p]
                if plain and all(32 <= x < 127 for x in plain):
                    print('HIT', name, 'off', off, tag, repr(plain), flush=True)
                    hits += 1
    return hits

files = []
for dp, dn, fn in os.walk(ROOT):
    for f in fn: files.append(os.path.join(dp, f))
files += EXTRA

total = 0
for p in files:
    if not os.path.isfile(p): continue
    d = open(p, 'rb').read()
    print('SCAN', os.path.basename(p), len(d), flush=True)
    total += check(os.path.basename(p), d)
    # LSB stream for images
    if p.lower().endswith(('.png', '.jpg', '.jpeg')):
        try:
            im = Image.open(p).convert('RGBA')
            a = np.array(im)
            for ch, cn in enumerate('RGBA'):
                bits = (a[:, :, ch] & 1).flatten()
                bs = np.packbits(bits).tobytes()
                total += check(os.path.basename(p) + f':LSB-{cn}', bs)
        except Exception as e:
            print('  IMG ERR', e, flush=True)
print('TOTAL HITS', total, flush=True)

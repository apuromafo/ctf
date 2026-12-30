import sys, re, numpy as np
from PIL import Image

path = sys.argv[1] if len(sys.argv) > 1 else r'C:\Users\pente\AppData\Local\Temp\opencode\stegoHackBack2.png'
im = Image.open(path).convert('RGBA')
a = np.array(im)
print('shape', a.shape, flush=True)

def bits_to_bytes(bits):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        out.append(int(''.join(str(b) for b in bits[i:i+8]), 2))
    return bytes(out)

for ch, name in enumerate('RGBA'):
    plane = a[:, :, ch] & 1
    for order in ['row', 'col']:
        flat = plane.flatten(order='C' if order=='row' else 'F')
        for msbfirst in [True, False]:
            bs = flat if msbfirst else flat[::-1]
            data = bits_to_bytes(bs)
            txt = re.findall(rb'[ -~]{8,}', data)
            hits = [t for t in txt if any(k in t.lower() for k in [b'think',b'box',b'flag',b'hey',b'seed',b'aes',b'key',b'iv',b'outside',b'thm'])]
            if hits or (len(txt) > 2 and any(len(t)>20 for t in txt)):
                print('LSB', name, order, 'msb' if msbfirst else 'lsb', 'hits', [h[:120] for h in hits[:5]], 'sample', [t[:60] for t in txt[:3]], flush=True)

# JSteg-like: LSB of DCT coefficients is hard without jpeg lib; skip for PNG
# also check RGB LSB interleaved
plane = a[:, :, :3] & 1
flat = plane.flatten()
data = bits_to_bytes(flat)
txt = [t for t in re.findall(rb'[ -~]{8,}', data) if any(k in t.lower() for k in [b'think',b'box',b'flag',b'hey',b'seed',b'aes',b'key',b'outside'])]
print('RGB interleaved hits', txt[:10], flush=True)

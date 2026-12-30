import struct, zlib, numpy as np
from PIL import Image

p = r'C:\Users\pente\AppData\Local\Temp\opencode\stegoHackBack2.png'
d = open(p, 'rb').read()
# decompress IDAT
i = 8; idat = b''
while i < len(d):
    ln = struct.unpack('>I', d[i:i+4])[0]; typ = d[i+4:i+8]; body = d[i+8:i+8+ln]
    if typ == b'IDAT': idat += body
    i += 12 + ln
    if typ == b'IEND': break
raw = zlib.decompress(idat)
print('IDAT raw len', len(raw), 'expected', 609 * (1 + 776 * 4), flush=True)

im = Image.open(p).convert('RGBA')
a = np.array(im)

def bits_to_bytes(bits):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        out.append(int(''.join(map(str, bits[i:i+8])), 2))
    return bytes(out)

for ch, name in enumerate('RGBA'):
    plane = (a[:, :, ch] & 1).flatten()
    for rev in [False, True]:
        b = bits_to_bytes(plane[::-1] if rev else plane)
        print('LSB', name, 'rev' if rev else 'fwd', len(b), 'first64', b[:64].hex(), flush=True)

# RGB interleaved LSB first 64 bytes
plane = (a[:, :, :3] & 1).flatten()
b = bits_to_bytes(plane)
print('LSB RGB', len(b), 'first64', b[:64].hex(), flush=True)

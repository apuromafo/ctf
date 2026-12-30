import os, re, struct, zlib, hashlib
from PIL import Image

p = r'C:\Users\pente\Documents\Github\Github_Apuromafo\ctf\Tryhackme\Room and Challenges\02 Level Medium\Hackback2_pendiente\Task9_Now_you_see_me\default_tryhackme.png'
d = open(p, 'rb').read()
print('len', len(d), 'head', d[:20])
im = Image.open(p)
print('IMG', im.size, im.mode, im.format, im.info)
i = 8
while i < len(d):
    ln = struct.unpack('>I', d[i:i+4])[0]
    typ = d[i+4:i+8]
    body = d[i+8:i+8+ln]
    print('CHUNK', typ, ln, repr(body[:200]) if typ != b'IDAT' else '(IDAT)')
    i += 12 + ln
    if typ == b'IEND': break
print('STRINGS', [m.decode('latin1') for m in re.findall(rb'[ -~]{8,}', d)][:40])

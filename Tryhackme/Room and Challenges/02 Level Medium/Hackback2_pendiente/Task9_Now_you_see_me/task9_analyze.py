import os, re, sys, hashlib
from PIL import Image, ExifTags

D = r'C:\Users\pente\Documents\Github\Github_Apuromafo\ctf\Tryhackme\Room and Challenges\02 Level Medium\Hackback2_pendiente\Task9_Now_you_see_me'

def strings(data, minlen=6):
    return [m.decode('latin1') for m in re.findall(rb'[ -~]{%d,}' % minlen, data)]

for fn in sorted(os.listdir(D)):
    p = os.path.join(D, fn)
    if not os.path.isfile(p): continue
    data = open(p, 'rb').read()
    if len(data) > 5_000_000: continue
    hits = [s for s in strings(data, 8) if any(k in s.lower() for k in
            ['think', 'box', 'outside', 'hey', 'seed', 'aes', 'flag', 'cbc', 'key', 'pass', 'iv='])]
    if hits:
        print('==', fn, len(data), '==')
        for h in hits[:25]: print('  ', h[:200])

jpg = open(os.path.join(D, 'alan_1570997818295.jpg'), 'rb').read()
print('=== JPG ===', len(jpg))
eoi = jpg.rfind(b'\xff\xd9')
print('last EOI at', eoi, 'trailing', len(jpg) - eoi - 2)
if eoi < len(jpg) - 2:
    tail = jpg[eoi+2:]
    open(r'C:\Users\pente\AppData\Local\Temp\opencode\task9_jpg_tail.bin','wb').write(tail)
    print('tail head', repr(tail[:100]))
    print('tail strings', strings(tail, 6)[:20])
im = Image.open(os.path.join(D, 'alan_1570997818295.jpg'))
print('IMAGE', im.size, im.mode, im.format)
exif = im.getexif()
for k, v in exif.items():
    print('EXIF', ExifTags.TAGS.get(k, k), repr(v)[:300])
print('INFO keys', list(im.info.keys()))
for k, v in im.info.items():
    if k != 'exif': print('INFO', k, repr(v)[:300])

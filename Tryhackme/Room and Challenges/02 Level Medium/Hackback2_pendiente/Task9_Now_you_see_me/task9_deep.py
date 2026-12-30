import os, re, zlib, gzip, tarfile, io, base64, hashlib, sys
from PIL import Image, ExifTags

D = r'C:\Users\pente\Documents\Github\Github_Apuromafo\ctf\Tryhackme\Room and Challenges\02 Level Medium\Hackback2_pendiente\Task9_Now_you_see_me'
OUT = r'C:\Users\pente\AppData\Local\Temp\opencode\task9_extract'
os.makedirs(OUT, exist_ok=True)

def check_blob(name, data):
    # look for gzip/bzip2/zip/tar/base64/strings
    tags = []
    if data[:2] == b'\x1f\x8b': tags.append('gzip')
    if data[:3] == b'BZh': tags.append('bzip2')
    if data[:4] == b'PK\x03\x04': tags.append('zip')
    if data[:4] == b'\x89PNG': tags.append('png')
    if data[:3] == b'\xff\xd8\xff': tags.append('jpg')
    if data[:4] == b'\x7fELF': tags.append('elf')
    ss = [m.decode('latin1') for m in re.findall(rb'[ -~]{8,}', data)]
    interesting = [s for s in ss if any(k in s.lower() for k in ['think','outside','box','flag','aes','hey','seed','key','iv','pass','password','cbc'])]
    b64 = [m.decode() for m in re.findall(rb'[A-Za-z0-9+/]{24,}={0,2}', data)]
    if tags or interesting or b64:
        print('BLOB', name, len(data), tags, 'interesting', interesting[:8], 'b64count', len(b64), flush=True)
        if b64: print('  b64 sample', [b[:80] for b in b64[:3]], flush=True)
    return tags

for fn in sorted(os.listdir(D)):
    p = os.path.join(D, fn)
    if not os.path.isfile(p): continue
    data = open(p, 'rb').read()
    if fn.lower().endswith(('.jpg','.jpeg','.png')):
        im = Image.open(p)
        ex = im.getexif()
        print('IMG', fn, im.size, im.mode, len(data), 'EXIF', {ExifTags.TAGS.get(k,k): str(v)[:120] for k,v in ex.items()}, flush=True)
        if fn.lower().endswith('.jpg'):
            i = data.rfind(b'\xff\xd9')
            if i < len(data)-2:
                tail = data[i+2:]
                check_blob(fn+':TAIL', tail)
                open(os.path.join(OUT, fn+'.tail'), 'wb').write(tail)
                # try decompress gzip
                try:
                    dec = gzip.decompress(tail)
                    print('  GZIP OK', len(dec), flush=True)
                    check_blob(fn+':TAILGZ', dec)
                    open(os.path.join(OUT, fn+'.tail.gzdec'), 'wb').write(dec)
                except Exception as e:
                    # search gzip header inside tail
                    for m in re.finditer(b'\x1f\x8b\x08', tail):
                        try:
                            dec = gzip.decompress(tail[m.start():])
                            print('  GZIP@', m.start(), len(dec), flush=True)
                            check_blob(fn+':TAILGZ@'+str(m.start()), dec)
                            open(os.path.join(OUT, fn+'.tail.gzdec'), 'wb').write(dec)
                            break
                        except Exception: pass
        elif fn.lower().endswith('.png'):
            i = data.rfind(b'IEND\xaeB`\x82')
            if i < len(data)-8:
                tail = data[i+8:]
                check_blob(fn+':TAIL', tail)
                open(os.path.join(OUT, fn+'.tail'), 'wb').write(tail)
    else:
        check_blob(fn, data)

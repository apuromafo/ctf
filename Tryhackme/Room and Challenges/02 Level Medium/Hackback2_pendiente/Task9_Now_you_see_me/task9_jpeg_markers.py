import os, re, sys

D = r'C:\Users\pente\Documents\Github\Github_Apuromafo\ctf\Tryhackme\Room and Challenges\02 Level Medium\Hackback2_pendiente\Task9_Now_you_see_me'

def jpeg_segments(data):
    i = 2
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1; continue
        while i < len(data) and data[i] == 0xFF: i += 1
        if i >= len(data): break
        marker = data[i]; i += 1
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7: continue
        if marker == 0xDA:  # SOS: entropy-coded data follows
            yield ('SOS', i, b'')
            break
        if i + 2 > len(data): break
        ln = int.from_bytes(data[i:i+2], 'big')
        body = data[i+2:i+ln]
        yield (hex(marker), i+2, body)
        i += ln

for fn in sorted(os.listdir(D)):
    p = os.path.join(D, fn)
    if not os.path.isfile(p) or not fn.lower().endswith(('.jpg', '.jpeg')): continue
    d = open(p, 'rb').read()
    print('==', fn, len(d), flush=True)
    for m, off, b in jpeg_segments(d):
        if m == 'SOS': continue
        if m in ('0xfe',) or len(b) < 200:
            print(' ', m, off, len(b), repr(b[:200]), flush=True)
        else:
            ss = [s.decode('latin1') for s in re.findall(rb'[ -~]{8,}', b)]
            if any(any(k in s.lower() for k in ['think','box','flag','hey','seed','aes','key','iv','outside']) for s in ss):
                print('  INTERESTING', m, off, len(b), ss[:5], flush=True)

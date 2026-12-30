import struct, zlib, sys
p = r'C:\Users\pente\AppData\Local\Temp\opencode\stegoHackBack2.png'
d = open(p, 'rb').read()
i = 8
while i < len(d):
    ln = struct.unpack('>I', d[i:i+4])[0]
    typ = d[i+4:i+8]
    body = d[i+8:i+8+ln]
    crc = d[i+8+ln:i+12+ln]
    print(typ, ln, 'crc_ok', struct.pack('>I', zlib.crc32(typ+body)&0xffffffff) == crc,
          repr(body[:120]) if typ not in (b'IDAT',) else '(IDAT)', flush=True)
    if typ in (b'tEXt', b'iTXt', b'zTXt'):
        print('  TEXT', body[:1000], flush=True)
    i += 12 + ln
    if typ == b'IEND': break

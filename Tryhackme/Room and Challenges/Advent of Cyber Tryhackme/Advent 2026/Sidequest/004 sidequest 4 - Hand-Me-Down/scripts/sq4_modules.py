import struct
import sys

data = open(sys.argv[1], "rb").read()
if data[:4] != b"MDMP":
    raise SystemExit("not a minidump")
streams, directory_rva = struct.unpack_from("<II", data, 8)
for i in range(streams):
    kind, size, rva = struct.unpack_from("<III", data, directory_rva + i * 12)
    if kind != 4:
        continue
    count, = struct.unpack_from("<I", data, rva)
    print("modules:", count)
    for n in range(count):
        off = rva + 4 + n * 108
        base, image_size, checksum, stamp, name_rva = struct.unpack_from("<QIIII", data, off)
        length, = struct.unpack_from("<I", data, name_rva)
        name = data[name_rva + 4:name_rva + 4 + length].decode("utf-16le", "replace")
        if len(sys.argv) < 3 or sys.argv[2].lower() in name.lower():
            print(f"0x{base:016x} {image_size:8d} {name}")
    break
else:
    print("module list stream missing")

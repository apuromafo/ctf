"""Convert a PE image recovered at memory RVAs into a file tools can parse."""

from pathlib import Path
import struct
import sys


if len(sys.argv) != 3:
    raise SystemExit("usage: sq4_fix_pe.py <mapped_image> <output_pe>")

source, target = map(Path, sys.argv[1:3])
data = bytearray(source.read_bytes())
if len(data) < 0x40 or data[:2] != b"MZ":
    raise SystemExit("mapped image does not start with MZ")

pe = struct.unpack_from("<I", data, 0x3C)[0]
if data[pe:pe + 4] != b"PE\0\0":
    raise SystemExit("PE header is missing")

coff = pe + 4
sections = struct.unpack_from("<H", data, coff + 2)[0]
optional_size = struct.unpack_from("<H", data, coff + 16)[0]
table = coff + 20 + optional_size
if table + sections * 40 > len(data):
    raise SystemExit("section table exceeds image")

for index in range(sections):
    offset = table + index * 40
    virtual_address = struct.unpack_from("<I", data, offset + 12)[0]
    raw_size = struct.unpack_from("<I", data, offset + 16)[0]
    if virtual_address + raw_size > len(data):
        raise SystemExit(f"section {index} exceeds mapped image")
    struct.pack_into("<I", data, offset + 20, virtual_address)

target.write_bytes(data)
print(target)

import struct
import sys

data = open(sys.argv[1], "rb").read()
base = int(sys.argv[2], 0)
size = int(sys.argv[3], 0)
out = bytearray(size)
filled = 0
streams, directory_rva = struct.unpack_from("<II", data, 8)
for i in range(streams):
    kind, stream_size, rva = struct.unpack_from("<III", data, directory_rva + i * 12)
    if kind == 9:
        count, data_rva = struct.unpack_from("<QQ", data, rva)
        for n in range(count):
            addr, length = struct.unpack_from("<QQ", data, rva + 16 + n * 16)
            left, right = max(base, addr), min(base + size, addr + length)
            if left < right:
                src = data_rva + (left - addr)
                out[left - base:right - base] = data[src:src + right - left]
                filled += right - left
            data_rva += length
    elif kind == 5:
        count, = struct.unpack_from("<I", data, rva)
        for n in range(count):
            addr, length, data_rva = struct.unpack_from("<QII", data, rva + 4 + n * 16)
            left, right = max(base, addr), min(base + size, addr + length)
            if left < right:
                src = data_rva + (left - addr)
                out[left - base:right - base] = data[src:src + right - left]
                filled += right - left
open(sys.argv[4], "wb").write(out)
print(f"recovered {filled} of {size} bytes, signature={out[:2]!r}")

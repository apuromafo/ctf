#!/usr/bin/env python3
"""Find a deleted 48-byte AES keyfile in a sparse image and decrypt a ledger.

The target keyfile contains a 32-byte AES-256 key followed by a 16-byte CBC IV.
Requires the Python `cryptography` package. No key or flag is stored in this script.
"""

import argparse
import collections
import errno
import math
import os
from pathlib import Path
import re

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


KEYFILE_BYTES = 48
ZERO_RUN = 64
CHUNK_BYTES = 512 * 1024


def entropy(data: bytes) -> float:
    counts = collections.Counter(data)
    return -sum((count / len(data)) * math.log2(count / len(data)) for count in counts.values())


def data_extents(fd: int, size: int):
    """Use sparse file extents when available; otherwise scan the whole image."""
    cursor = 0
    while cursor < size:
        try:
            start = os.lseek(fd, cursor, os.SEEK_DATA)
        except OSError as error:
            if error.errno == errno.ENXIO:
                return
            if error.errno in (errno.EINVAL, errno.ENOTSUP):
                yield 0, size
                return
            raise
        try:
            end = os.lseek(fd, start, os.SEEK_HOLE)
        except OSError as error:
            if error.errno in (errno.EINVAL, errno.ENOTSUP, errno.ENXIO):
                end = size
            else:
                raise
        yield start, min(end, size)
        cursor = end


def candidate_keys(image: Path, minimum_entropy: float):
    fd = os.open(image, os.O_RDONLY)
    try:
        size = os.fstat(fd).st_size
        seen: set[int] = set()
        for start, end in data_extents(fd, size):
            print(f"Scanning extent {start}–{end} ({end - start} bytes)", flush=True)
            carry = b""
            for offset in range(start, end, CHUNK_BYTES):
                os.lseek(fd, offset, os.SEEK_SET)
                chunk = os.read(fd, min(CHUNK_BYTES, end - offset))
                combined = carry + chunk
                base = offset - len(carry)
                for match in re.finditer(b"\x00{" + str(ZERO_RUN).encode() + b",}", combined):
                    position = base + match.start() - KEYFILE_BYTES
                    if position < 0 or position in seen or match.start() < KEYFILE_BYTES:
                        continue
                    seen.add(position)
                    candidate = combined[match.start() - KEYFILE_BYTES:match.start()]
                    if entropy(candidate) >= minimum_entropy:
                        yield position, candidate
                carry = combined[-(KEYFILE_BYTES + ZERO_RUN - 1):]
    finally:
        os.close(fd)


def decrypt(ciphertext: bytes, keyfile: bytes, marker: bytes) -> bytes | None:
    decryptor = Cipher(algorithms.AES(keyfile[:32]), modes.CBC(keyfile[32:])).decryptor()
    padded = decryptor.update(ciphertext) + decryptor.finalize()
    padding = padded[-1]
    if padding < 1 or padding > 16 or padded[-padding:] != bytes([padding]) * padding:
        return None
    plaintext = padded[:-padding]
    return plaintext if marker in plaintext else None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Reconstructed sparse EBS image")
    parser.add_argument("ciphertext", type=Path, help="Encrypted ledger downloaded from S3")
    parser.add_argument("--output", type=Path, help="Write recovered plaintext here")
    parser.add_argument("--marker", default="THM{", help="Known text expected in plaintext")
    parser.add_argument("--min-entropy", type=float, default=4.5)
    args = parser.parse_args()
    data = args.ciphertext.read_bytes()
    if not data or len(data) % 16:
        parser.error("Ciphertext must have a nonzero length divisible by 16")
    marker = args.marker.encode()
    tested = 0
    for offset, candidate in candidate_keys(args.image, args.min_entropy):
        tested += 1
        plaintext = decrypt(data, candidate, marker)
        if plaintext is None:
            continue
        print(f"Recovered keyfile bytes at image offset {offset}; tested {tested} candidates")
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_bytes(plaintext)
            print(f"Recovered plaintext: {args.output}")
        else:
            print(plaintext.decode("utf-8", errors="replace"))
        return
    raise SystemExit(f"No matching keyfile found after testing {tested} candidates")


if __name__ == "__main__":
    main()

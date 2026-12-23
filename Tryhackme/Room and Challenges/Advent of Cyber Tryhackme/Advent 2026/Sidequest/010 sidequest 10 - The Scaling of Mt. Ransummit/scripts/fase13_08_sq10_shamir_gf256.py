#!/usr/bin/env python3
# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
"""Reconstruct a 3-of-5 bytewise Shamir secret in AES GF(256).

Input: a JSON list (or {"shares": [...]}) with at least three entries
{"x": 1, "hex": "..."}. Keep the input and output private: they are key
material from the authorized SQ10 lab.
"""

import argparse
import json
import os
from pathlib import Path


def multiply(a: int, b: int) -> int:
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        carry = a & 0x80
        a = (a << 1) & 0xFF
        if carry:
            a ^= 0x1B  # AES polynomial x^8 + x^4 + x^3 + x + 1.
        b >>= 1
    return result


def power(a: int, exponent: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = multiply(result, a)
        a = multiply(a, a)
        exponent >>= 1
    return result


def divide(a: int, b: int) -> int:
    if b == 0:
        raise ValueError("duplicate or zero-denominator share indices")
    return multiply(a, power(b, 254))


def interpolate(points: list[tuple[int, bytes]], x: int) -> bytes:
    length = len(points[0][1])
    output = bytearray(length)
    for index, (xi, yi) in enumerate(points):
        basis = 1
        for other, (xj, _) in enumerate(points):
            if index != other:
                basis = multiply(basis, divide(x ^ xj, xi ^ xj))
        for offset, byte in enumerate(yi):
            output[offset] ^= multiply(byte, basis)
    return bytes(output)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("shares", type=Path, help="private JSON file of shares")
    parser.add_argument("--output", type=Path, default=Path("/tmp/sq10_wallet_key.bin"))
    args = parser.parse_args()
    raw = json.loads(args.shares.read_text(encoding="utf-8"))
    records = raw["shares"] if isinstance(raw, dict) else raw
    if not isinstance(records, list) or len(records) < 3:
        parser.error("at least three shares are required")
    points = []
    for entry in records:
        x = int(entry.get("x", entry.get("index")))
        if not 1 <= x <= 255:
            parser.error("each share x must be 1..255")
        value = bytes.fromhex(entry["hex"])
        points.append((x, value))
    if len({x for x, _ in points}) != len(points):
        parser.error("share x indices must be distinct")
    if len({len(value) for _, value in points}) != 1:
        parser.error("share byte lengths differ")

    basis = points[:3]
    for x, value in points[3:]:
        if interpolate(basis, x) != value:
            raise SystemExit(f"Share x={x} is inconsistent with the first three")
    secret = interpolate(basis, 0)
    os.umask(0o077)
    args.output.write_bytes(secret)
    args.output.chmod(0o600)
    print(f"Recovered {len(secret)} bytes into {args.output}; verified {len(points) - 3} extra shares")


if __name__ == "__main__":
    main()

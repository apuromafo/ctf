#!/usr/bin/env python3
# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
"""Reconstruct the SQ10 wallet key from three private shard files.

The KMS file is JSON with a ``value`` hex field; the signer and SQL files
contain only a 32-character hex shard. No shard or reconstructed key is
printed. Keep all inputs and output outside a public repository.
"""

import argparse
import json
import os
from pathlib import Path

from fase13_08_sq10_shamir_gf256 import interpolate


def read_hex(text: str, label: str) -> bytes:
    try:
        value = bytes.fromhex(text.strip())
    except ValueError as exc:
        raise SystemExit(f"{label}: invalid hex") from exc
    if len(value) != 16:
        raise SystemExit(f"{label}: expected 16 bytes, found {len(value)}")
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--kms-json", required=True, type=Path)
    parser.add_argument("--signer-text", required=True, type=Path)
    parser.add_argument("--sql-text", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    kms = json.loads(args.kms_json.read_text(encoding="utf-8"))
    share1 = read_hex(kms["value"], "KMS shard 1")
    share2 = read_hex(args.signer_text.read_text(encoding="utf-8"), "signer shard 2")
    share3 = read_hex(args.sql_text.read_text(encoding="utf-8"), "SQL shard 3")

    key = interpolate([(1, share1), (2, share2), (3, share3)], 0)
    if len(key) != 16:
        raise SystemExit("unexpected key length")
    os.umask(0o077)
    args.output.write_bytes(key)
    args.output.chmod(0o600)
    print(f"Wrote {len(key)} private key bytes to {args.output}")


if __name__ == "__main__":
    main()

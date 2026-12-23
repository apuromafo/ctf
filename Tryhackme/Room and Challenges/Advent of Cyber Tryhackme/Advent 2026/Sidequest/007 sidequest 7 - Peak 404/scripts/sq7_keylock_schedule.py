#!/usr/bin/env python3
"""Publish a shared monotonic deadline for the two local Key Lock slots."""

import argparse
import os
from pathlib import Path
import time


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, required=True)
    parser.add_argument("--delay", type=float, default=6.0,
                        help="seconds until TURN (default: 6)")
    args = parser.parse_args()
    if args.delay <= 0:
        parser.error("--delay must be positive")

    deadline = time.monotonic_ns() + int(args.delay * 1_000_000_000)
    temporary = args.file.with_name(args.file.name + ".tmp")
    temporary.write_text(str(deadline), encoding="ascii")
    os.replace(temporary, args.file)
    print(f"deadline_ns={deadline} file={args.file}", flush=True)


if __name__ == "__main__":
    main()

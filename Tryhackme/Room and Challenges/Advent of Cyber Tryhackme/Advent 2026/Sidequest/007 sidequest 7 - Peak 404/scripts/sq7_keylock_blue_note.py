#!/usr/bin/env python3
"""Race BLUE ABORT+NOTE with a RED TURN; optionally retain a fake policy."""

import argparse
from pathlib import Path
import socket
import time

from sq7_keylock_turn import recv_reply, wait_for_deadline


def wait_for_policy(path: Path) -> bytes:
    while not path.exists():
        time.sleep(0.02)
    policy_hex = path.read_bytes().strip()
    if len(policy_hex) != 64:
        raise ValueError("fake policy must be exactly 32 bytes (64 hex characters)")
    try:
        bytes.fromhex(policy_hex.decode("ascii"))
    except (ValueError, UnicodeError) as exc:
        raise ValueError("policy file does not contain ASCII hex") from exc
    return policy_hex


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, choices=(32, 48), required=True)
    parser.add_argument("--deadline-file", type=Path, required=True)
    parser.add_argument("--offset-ns", type=int, default=1_000_000,
                        help="send after RED TURN; use 1ms for NOTE32, 2ms for NOTE48")
    parser.add_argument("--policy-file", type=Path,
                        help="retain this BLUE socket and install a 32-byte policy")
    args = parser.parse_args()

    note_hex = (b"41" if args.size == 32 else b"42") * args.size
    with socket.create_connection(("127.0.0.1", 9401), timeout=5) as conn:
        conn.settimeout(5)
        print("BANNER:", repr(conn.recv(4096)), flush=True)
        print(f"ARMED size={args.size} deadline_file={args.deadline_file}",
              flush=True)
        deadline = wait_for_deadline(args.deadline_file, args.offset_ns)
        actual = time.monotonic_ns()
        conn.sendall(b"ABORT\nNOTE " + note_hex + b"\n")
        print(f"SENT offset_ns={actual - deadline}", flush=True)
        print("RESPONSE:", repr(recv_reply(conn, 0.4)), flush=True)

        if args.policy_file is None:
            return

        print(f"WAITING_POLICY file={args.policy_file}", flush=True)
        policy_hex = wait_for_policy(args.policy_file)
        # Keep this same connection and replace its NOTE with the fake policy.
        conn.sendall(b"NOTE 00\nNOTE " + policy_hex + b"\n")
        print("POLICY_SENT size=32", flush=True)
        print("POLICY_RESPONSE:", repr(recv_reply(conn, 1.0)), flush=True)


if __name__ == "__main__":
    main()

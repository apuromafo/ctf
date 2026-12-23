#!/usr/bin/env python3
# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
"""POST a private reconstructed SQ10 key to the wallet through summit-sign.

The key is read as 16 raw bytes, sent only through SSH stdin, and never printed.
The complete HTTP response is saved to a new private file.
"""

import argparse
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
from urllib.parse import urlsplit


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proxychains-config", required=True, type=Path)
    parser.add_argument("--signer-host", required=True)
    parser.add_argument("--signer-user", required=True)
    parser.add_argument("--signer-password-file", required=True, type=Path)
    parser.add_argument("--known-hosts", required=True, type=Path)
    parser.add_argument("--wallet-url", required=True, help="HTTP(S) URL ending in /unlock")
    parser.add_argument("--key-file", required=True, type=Path, help="16 raw key bytes")
    parser.add_argument("--output", required=True, type=Path, help="new private response file")
    parser.add_argument("--timeout", type=int, default=90)
    args = parser.parse_args()

    parsed_url = urlsplit(args.wallet_url)
    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc or parsed_url.path != "/unlock":
        parser.error("--wallet-url must be an HTTP(S) URL ending in /unlock")
    if parsed_url.username or parsed_url.password or parsed_url.query or parsed_url.fragment:
        parser.error("--wallet-url must not contain credentials, query or fragment")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if not args.proxychains_config.is_file() or not args.signer_password_file.is_file():
        parser.error("proxychains config and signer password file must exist")
    if not args.known_hosts.parent.is_dir() or not args.output.parent.is_dir():
        parser.error("known-hosts and output parent directories must exist")
    if not args.key_file.is_file():
        parser.error("--key-file is missing")
    key_bytes = args.key_file.read_bytes()
    if len(key_bytes) != 16:
        parser.error("--key-file must contain exactly 16 raw bytes")

    payload = json.dumps({"key": key_bytes.hex()}, separators=(",", ":")).encode()
    remote_command = (
        "curl -sS -i -m 20 -X POST -H 'Content-Type: application/json' "
        "--data-binary @- " + shlex.quote(args.wallet_url)
    )
    command = [
        "proxychains4", "-q", "-f", str(args.proxychains_config.resolve()),
        "sshpass", "-f", str(args.signer_password_file.resolve()),
        "ssh", "-T", "-o", "PreferredAuthentications=password",
        "-o", "PubkeyAuthentication=no", "-o", "ConnectTimeout=35",
        "-o", "StrictHostKeyChecking=accept-new",
        "-o", "UserKnownHostsFile=" + str(args.known_hosts.resolve()),
        "-l", args.signer_user, args.signer_host, remote_command,
    ]

    # Reserve the destination before sending a request to avoid overwriting a
    # prior response or submitting the same key merely because a file exists.
    os.umask(0o077)
    try:
        fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        parser.error("--output already exists; choose a new private filename")
    try:
        result = subprocess.run(command, input=payload, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=args.timeout)
        with os.fdopen(fd, "wb") as response_file:
            fd = -1
            response_file.write(result.stdout)
    except (subprocess.TimeoutExpired, OSError) as exc:
        if fd >= 0:
            os.close(fd)
            fd = -1
        args.output.unlink(missing_ok=True)
        parser.exit(1, f"SSH request failed: {type(exc).__name__}\n")
    finally:
        if fd >= 0:
            os.close(fd)

    head, separator, body = result.stdout.partition(b"\r\n\r\n")
    if not separator:
        head, _, body = result.stdout.partition(b"\n\n")
    match = re.search(rb"HTTP/\d(?:\.\d)?\s+(\d{3})", head)
    status = match.group(1).decode() if match else "unknown"
    try:
        parsed_body = json.loads(body)
        ok = parsed_body.get("ok") if isinstance(parsed_body, dict) else None
        ok = ok if type(ok) is bool else None
    except (ValueError, UnicodeDecodeError):
        ok = None
    print(f"ssh_exit={result.returncode} http_status={status} ok={ok} "
          f"response_bytes={len(result.stdout)} saved={args.output}")
    if result.returncode:
        parser.exit(1, "SSH or remote curl failed; check the private response file and connection.\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
"""Save one SQ10 KMS custody-mirror response to a private local file.

The target URL and KMS address must come from the user's own lab instance.
Response bodies are never printed because they may contain credentials or shards.
"""

import argparse
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import ProxyHandler, Request, build_opener


MAX_BYTES = 2_000_000


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kms-base", required=True, help="for example, http://<IP_KMS>:8080")
    parser.add_argument("--target", required=True, help="URL fetched by the KMS mirror")
    parser.add_argument("--output", required=True, type=Path, help="new private output file")
    parser.add_argument("--timeout", type=float, default=60.0)
    args = parser.parse_args()

    if urlsplit(args.kms_base).scheme not in ("http", "https"):
        parser.error("--kms-base must be an HTTP(S) URL")
    if urlsplit(args.target).scheme not in ("http", "https", "file"):
        parser.error("--target must be an HTTP(S) or file URL")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")

    mirror_url = args.kms_base.rstrip("/") + "/kms/v1/custody/mirror?" + urlencode({"target": args.target})
    # Ignore HTTP_PROXY in the caller's environment. proxychains4, if used,
    # still intercepts the socket connecting to the lab KMS.
    opener = build_opener(ProxyHandler({}))
    try:
        with opener.open(Request(mirror_url, method="GET"), timeout=args.timeout) as response:
            status = response.status
            body = response.read(MAX_BYTES + 1)
    except HTTPError as exc:
        parser.exit(1, f"KMS returned HTTP {exc.code}\n")
    except URLError as exc:
        parser.exit(1, f"KMS request failed: {type(exc.reason).__name__}\n")

    if len(body) > MAX_BYTES:
        parser.exit(1, "KMS response exceeds the 2 MB safety limit\n")

    # O_EXCL avoids silently replacing a previous shard or credential file.
    fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(body)
    print(f"HTTP {status}; {len(body)} bytes saved to {args.output}")


if __name__ == "__main__":
    main()

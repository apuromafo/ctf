#!/usr/bin/env python3
"""Troca um grant temporário de contractor por um token para o scope pedido."""

import argparse
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grant", type=Path, help="JSON devolvido pelo onboarding JIT")
    parser.add_argument("scope", help="scope Entra, por exemplo api://.../.default")
    parser.add_argument("output", type=Path, help="arquivo para gravar apenas o JWT")
    args = parser.parse_args()

    grant = json.loads(args.grant.read_text(encoding="utf-8"))
    form = urlencode({
        "client_id": grant["clientId"],
        "client_secret": grant["clientSecret"],
        "grant_type": "client_credentials",
        "scope": args.scope,
    }).encode("ascii")
    url = f"https://login.microsoftonline.com/{grant['tenantId']}/oauth2/v2.0/token"
    request = Request(url, data=form, headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urlopen(request, timeout=20) as response:
        token = json.load(response)["access_token"]

    descriptor = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(descriptor, "w", encoding="ascii") as destination:
        destination.write(token)
    os.chmod(args.output, 0o600)
    print(f"Token gravado em {args.output}")


if __name__ == "__main__":
    main()

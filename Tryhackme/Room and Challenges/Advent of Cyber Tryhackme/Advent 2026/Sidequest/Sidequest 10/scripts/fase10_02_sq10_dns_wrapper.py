#!/usr/bin/env python3
# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
"""Aplica um mapa DNS apenas ao processo Python do Impacket informado."""

import ipaddress
import os
import runpy
import socket
import sys


def parse_map(raw):
    mapping = {}
    for pair in raw.split(","):
        if not pair.strip():
            continue
        host, sep, address = pair.partition("=")
        if not sep:
            raise ValueError("SQ10_DNS_MAP exige host=IP separado por vírgula")
        mapping[host.strip().lower().rstrip(".")] = str(ipaddress.ip_address(address.strip()))
    return mapping


if len(sys.argv) < 2:
    raise SystemExit("Uso: SQ10_DNS_MAP=host=IP,... sq10_dns_wrapper.py <SCRIPT_IMPACKET> [args]")

mapping = parse_map(os.environ["SQ10_DNS_MAP"])
script, arguments = sys.argv[1], sys.argv[2:]
original_getaddrinfo = socket.getaddrinfo
original_gethostbyname = socket.gethostbyname
original_gethostbyname_ex = socket.gethostbyname_ex


def mapped(host):
    return mapping.get(host.lower().rstrip("."), host) if isinstance(host, str) else host


def getaddrinfo(host, *args, **kwargs):
    return original_getaddrinfo(mapped(host), *args, **kwargs)


def gethostbyname(host):
    return original_gethostbyname(mapped(host))


def gethostbyname_ex(host):
    return original_gethostbyname_ex(mapped(host))


socket.getaddrinfo = getaddrinfo
socket.gethostbyname = gethostbyname
socket.gethostbyname_ex = gethostbyname_ex
sys.argv = [script, *arguments]
runpy.run_path(script, run_name="__main__")

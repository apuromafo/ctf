#!/usr/bin/env python3
"""Reconstitui a prova de SQ5 a partir dos artefatos fornecidos pela sala."""

import argparse
import hashlib
import hmac
import json
import math
import mmap
import re
import struct
import subprocess
import tempfile
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def tshark(pcap, display_filter, *fields, keylog=None):
    cmd = ['tshark', '-r', str(pcap)]
    if keylog:
        cmd += ['-o', f'tls.keylog_file:{keylog}']
    cmd += ['-Y', display_filter, '-T', 'fields']
    for field in fields:
        cmd += ['-e', field]
    return subprocess.check_output(cmd, stderr=subprocess.DEVNULL, text=True).splitlines()


def tls_prf(secret, label, seed, length):
    seed = label + seed
    a = hmac.new(secret, seed, hashlib.sha256).digest()
    result = bytearray()
    while len(result) < length:
        result += hmac.new(secret, a + seed, hashlib.sha256).digest()
        a = hmac.new(secret, a, hashlib.sha256).digest()
    return bytes(result[:length])


def rc4(key, data):
    state = list(range(256))
    j = 0
    for i in range(256):
        j = (j + state[i] + key[i % len(key)]) % 256
        state[i], state[j] = state[j], state[i]
    i = j = 0
    out = bytearray()
    for byte in data:
        i = (i + 1) % 256
        j = (j + state[i]) % 256
        state[i], state[j] = state[j], state[i]
        out.append(byte ^ state[(state[i] + state[j]) % 256])
    return bytes(out)


def recover_token(process_dump):
    with open(process_dump, 'rb') as source:
        data = mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ)
        name = r'\StringFileInfo\040904b0\DepotToken'.encode('utf-16le')
        marker = data.find(name)
        if marker < 0:
            raise ValueError('DepotToken não apareceu no dump do processo')
        base = -1
        pos = marker
        while pos >= max(0, marker - 0x10000):
            pos = data.rfind(b'MZ', max(0, marker - 0x10000), pos)
            if pos < 0:
                break
            pe_offset = struct.unpack_from('<I', data, pos + 0x3c)[0]
            if 0 < pe_offset < 4096 and data[pos + pe_offset:pos + pe_offset + 4] == b'PE\0\0':
                base = pos
                break
        if base < 0:
            raise ValueError('Imagem PE da VERSION.dll não encontrada')
        obf_pos = data.find(b'DEPOT_SESSION\0', base, marker + 0x1000)
        if obf_pos < 0:
            raise ValueError('Marcador da sessão ausente na DLL')
        obf_pos += len(b'DEPOT_SESSION\0')
        while data[obf_pos] == 0:
            obf_pos += 1
        obfuscated = data[obf_pos:obf_pos + 23]
        env_name = 'DEPOT_SESSION='.encode('utf-16le')
        env_pos = data.find(env_name)
        if env_pos < 0:
            raise ValueError('Variável DEPOT_SESSION não encontrada')
        env_pos += len(env_name)
        end = data.find(b'\0\0', env_pos)
        if end < 0:
            raise ValueError('Valor de DEPOT_SESSION incompleto')
        if (end - env_pos) % 2:
            end += 1
        session = data[env_pos:end].decode('utf-16le').encode('ascii')
        token = bytes(b ^ session[i % len(session)] for i, b in enumerate(obfuscated))
        return token, session.decode(), base


def factor_certificate(pcap, hostname):
    for row in tshark(pcap, 'tls.handshake.certificate',
                      'frame.number', 'tcp.stream', 'tls.handshake.certificate'):
        frame, stream, certs = row.split('\t', 2)
        for cert_hex in certs.split(','):
            try:
                cert = x509.load_der_x509_certificate(bytes.fromhex(cert_hex))
            except ValueError:
                continue
            if hostname not in cert.subject.rfc4514_string():
                continue
            numbers = cert.public_key().public_numbers()
            n, e = numbers.n, numbers.e
            a = math.isqrt(n)
            if a * a < n:
                a += 1
            for attempts in range(1_000_000):
                b2 = a*a - n
                b = math.isqrt(b2)
                if b*b == b2:
                    p, q = a-b, a+b
                    d = pow(e, -1, (p-1)*(q-1))
                    key = rsa.RSAPrivateNumbers(
                        p=p, q=q, d=d, dmp1=d % (p-1), dmq1=d % (q-1),
                        iqmp=pow(q, -1, p),
                        public_numbers=rsa.RSAPublicNumbers(e, n),
                    ).private_key()
                    return stream, attempts, key
                a += 1
            raise ValueError('Os fatores do certificado não são próximos')
    raise ValueError(f'Certificado de {hostname} não encontrado')


def recover_master(pcap, stream, private):
    rows = tshark(pcap, f'tcp.stream=={stream} && tls.handshake.type',
                  'frame.number', 'tls.handshake.type', 'tls.handshake.random',
                  'tls.handshake.epms', 'tcp.payload')
    client = server = encrypted = None
    transcript = bytearray()
    for row in rows:
        _, types, random_hex, epms_hex, tcp_hex = row.split('\t')
        types = types.split(',')
        if '1' in types:
            client = bytes.fromhex(random_hex)
        if '2' in types:
            server = bytes.fromhex(random_hex)
        if '16' in types:
            encrypted = bytes.fromhex(epms_hex)
        payload = bytes.fromhex(tcp_hex)
        while len(payload) >= 5:
            record_type = payload[0]
            length = int.from_bytes(payload[3:5], 'big')
            fragment = payload[5:5 + length]
            if record_type == 22:
                transcript += fragment
            if record_type == 20:
                break
            payload = payload[5 + length:]
    if not all((client, server, encrypted)):
        raise ValueError('A troca de chaves TLS está incompleta')
    premaster = private.decrypt(encrypted, padding.PKCS1v15())
    session_hash = hashlib.sha256(transcript).digest()
    master = tls_prf(premaster, b'extended master secret', session_hash, 48)
    return client, master


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('process_dump', type=Path, help='dump do PID de DepotView.exe')
    parser.add_argument('pcap', type=Path, help='capture.pcapng da sala')
    parser.add_argument('--hostname', default='silent-night.thm')
    args = parser.parse_args()
    token, session, dll_offset = recover_token(args.process_dump)
    print(f'DEPOT_SESSION: {session}; VERSION.dll no offset {dll_offset:#x}')
    stream, attempts, private = factor_certificate(args.pcap, args.hostname)
    print(f'TLS stream {stream}; fatoração de Fermat: {attempts} incrementos')
    client, master = recover_master(args.pcap, stream, private)
    with tempfile.TemporaryDirectory() as temp:
        keylog = Path(temp) / 'sslkeylog.txt'
        keylog.write_text(f'CLIENT_RANDOM {client.hex()} {master.hex()}\n')
        bodies = tshark(args.pcap, f'tcp.stream=={stream} && http.file_data',
                        'http.file_data', keylog=keylog)
    manifest = next(
        (json.loads(bytes.fromhex(h)) for h in bodies if h), None)
    if not manifest or manifest.get('cipher') != 'rc4' or manifest.get('encoding') != 'hex':
        raise ValueError('Manifesto RC4/hex não encontrado no tráfego')
    second = rc4(token, bytes.fromhex(manifest['sealed']))
    print('Manifesto:', manifest['manifest'], manifest['cipher'], manifest['key'])
    print('Prova reconstruída:', (token + second).decode('ascii'))


if __name__ == '__main__':
    main()

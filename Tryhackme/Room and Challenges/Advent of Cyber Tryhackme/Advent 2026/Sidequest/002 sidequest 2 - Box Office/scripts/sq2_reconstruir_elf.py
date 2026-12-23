"""Reconstrói o cabeçalho ELF escondido no átomo free do vídeo da SQ2."""

import argparse
import re
import struct
from pathlib import Path


def atomos(dados):
    pos = 0
    while pos + 8 <= len(dados):
        tamanho = struct.unpack_from(">I", dados, pos)[0]
        tipo = dados[pos + 4 : pos + 8]
        cabecalho = 8
        if tamanho == 1:
            tamanho = struct.unpack_from(">Q", dados, pos + 8)[0]
            cabecalho = 16
        elif tamanho == 0:
            tamanho = len(dados) - pos
        if tamanho < cabecalho or pos + tamanho > len(dados):
            raise ValueError(f"Átomo MP4 inválido em {pos}")
        yield pos, tamanho, tipo, dados[pos + cabecalho : pos + tamanho]
        pos += tamanho


def reconstruir(entrada, saida):
    dados = bytearray(entrada.read_bytes())
    candidatos = []
    for pos, tamanho, tipo, conteudo in atomos(dados):
        print(f"{pos:>9} {tamanho:>9} {tipo.decode('ascii', 'replace')}")
        if tipo == b"free":
            candidatos += re.findall(
                rb"(?<![0-9A-Fa-f])7f454c46[0-9A-Fa-f]{120}(?![0-9A-Fa-f])",
                conteudo,
            )
    if len(candidatos) != 1:
        raise ValueError(f"Esperado um cabeçalho ELF; encontrados {len(candidatos)}")
    cabecalho_elf = bytes.fromhex(candidatos[0].decode())
    assert len(cabecalho_elf) == 64
    dados[:64] = cabecalho_elf
    saida.write_bytes(dados)
    print(f"ELF recuperado: {saida}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("video", type=Path)
    parser.add_argument("saida", type=Path)
    args = parser.parse_args()
    reconstruir(args.video, args.saida)

#!/usr/bin/env python3
"""Mostra o cabecalho de um .rpyc do Ren'Py (formato "RENPY RPC2").

O .rpyc guarda os dados em ate tres "slots" comprimidos, e o slot 1
comeca com o dicionario que traz o `version` do script. Comparar esse
numero entre o mod e o motor do jogo diz se os .rpyc carregam.

Uso: rpyc_info.py <arquivo.rpyc> [<arquivo.rpyc> ...]
"""

import struct
import sys
import zlib

CABECALHO = b"RENPY RPC2"


def slots(dados):
    """Devolve {slot: (inicio, tamanho)} do cabecalho do .rpyc."""
    if not dados.startswith(CABECALHO):
        return {"legado": (0, len(dados))}

    achados = {}
    posicao = len(CABECALHO)
    while posicao + 12 <= len(dados):
        slot, inicio, tamanho = struct.unpack("III", dados[posicao:posicao + 12])
        if slot == 0:
            break
        achados[slot] = (inicio, tamanho)
        posicao += 12
    return achados


def abrir(dados, inicio, tamanho):
    return zlib.decompress(dados[inicio:inicio + tamanho])


def resumo(caminho):
    with open(caminho, "rb") as f:
        dados = f.read()

    print("=" * 70)
    print("arquivo:", caminho, "|", len(dados), "bytes")
    print("  cabecalho:", "RPC2" if dados.startswith(CABECALHO) else "antigo (zlib puro)")

    for slot, (inicio, tamanho) in sorted(slots(dados).items()):
        try:
            cru = abrir(dados, inicio, tamanho)
        except zlib.error as erro:
            print("  slot %s: erro ao descomprimir (%s)" % (slot, erro))
            continue
        print("  slot %s: %d bytes comprimidos, %d descomprimidos" % (slot, tamanho, len(cru)))
        # O comeco do slot 1 traz o dicionario {'version': N, 'key': ...}.
        print("    inicio:", repr(cru[:120]))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    for argumento in sys.argv[1:]:
        try:
            resumo(argumento)
        except OSError as erro:
            print("nao consegui ler %s: %s" % (argumento, erro))

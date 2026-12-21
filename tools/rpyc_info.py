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


def ler_version(cru):
    """Tira o `version` do inicio do pickle, sem precisar do Ren'Py."""
    achado = {}
    # No protocolo 2, a chave 'version' vem seguida de um inteiro: 'J' = int32,
    # 'K' = 1 byte, 'M' = 2 bytes. Antes dela vem o tamanho da string.
    for indice in [i for i in range(min(len(cru), 400)) if cru.startswith(b"version", i)][:2]:
        depois = cru[indice + 7:indice + 24]
        if depois[:1] == b"\x00":
            depois = depois[1:]
        marca, resto = depois[:1], depois[1:]
        valor = None
        if marca == b"J" and len(resto) >= 4:
            valor = struct.unpack("<i", resto[:4])[0]
        elif marca == b"K" and resto:
            valor = resto[0]
        elif marca == b"M" and len(resto) >= 2:
            valor = struct.unpack("<H", resto[:2])[0]
        if valor is not None:
            achado["version"] = valor
            break
    if b"unlocked" in cru[:200]:
        achado["key"] = "unlocked"
    return achado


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
        print("    pickle:", repr(cru[:24]))
        print("    dados:", ler_version(cru))
        if b"C:\\Users\\" in cru:
            inicio = cru.find(b"C:\\Users\\")
            print("    compilado em:", cru[inicio:inicio + 70].decode("latin-1", "replace"))


def procurar(caminho, agulha, margem=500):
    """Mostra os trechos do .rpyc em volta de um texto (para ler condicoes)."""
    with open(caminho, "rb") as f:
        dados = f.read()
    alvo = agulha.encode("utf-8")
    achados = 0
    for slot, (inicio, tamanho) in sorted(slots(dados).items()):
        try:
            cru = abrir(dados, inicio, tamanho)
        except zlib.error:
            continue
        for posicao in range(len(cru)):
            if not cru.startswith(alvo, posicao):
                continue
            comeco = max(0, posicao - margem)
            trecho = cru[comeco:posicao + margem]
            print("--- slot %s, posicao %d ---" % (slot, posicao))
            print(trecho.decode("utf-8", "replace"))
            achados += 1
            if achados >= 4:
                return
        if achados:
            return
    if not achados:
        print("nao achei", agulha)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    if sys.argv[1] == "--procura":
        procurar(sys.argv[2], sys.argv[3])
    else:
        for argumento in sys.argv[1:]:
            try:
                resumo(argumento)
            except OSError as erro:
                print("nao consegui ler %s: %s" % (argumento, erro))

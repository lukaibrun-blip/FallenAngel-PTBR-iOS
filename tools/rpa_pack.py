#!/usr/bin/env python3
"""Empacota pastas num arquivo .rpa do Ren'Py (formato RPA-3.0).

O DDLC classifica os arquivos por extensao nos .rpa (options.rpy,
build.classify), e os nomes dentro do arquivo sao os caminhos relativos
a `game/`, sem prefixo de pasta.

Uso: rpa_pack.py <arquivo.rpa> <pasta> [<pasta> ...]
     rpa_pack.py <arquivo.rpa> --extensoes png jpg -- <pasta> [<pasta> ...]

Sem `--extensoes`, entram todos os arquivos das pastas.
"""

import os
import pickle
import sys
import zlib

CHAVE = 0x42424242


def listar(pastas, extensoes=None):
    """Devolve (nome dentro do rpa, caminho no disco), ordenado por nome.

    Cada pasta vem como `caminho` ou `caminho|prefixo`: com prefixo, os
    nomes dentro do .rpa comecam por ele (o DDLC referencia `gui/font/
    Aller_Rg.ttf` e `bg/house.png`, que sao roots diferentes).
    """
    itens = {}
    for item in pastas:
        pasta, _, prefixo = item.partition("|")
        prefixo = prefixo.strip("/")
        for raiz, _, arquivos in os.walk(pasta):
            for arquivo in sorted(arquivos):
                if extensoes and os.path.splitext(arquivo)[1].lower() not in extensoes:
                    continue
                caminho = os.path.join(raiz, arquivo)
                relativo = os.path.relpath(caminho, pasta).replace(os.sep, "/")
                nome = "%s/%s" % (prefixo, relativo) if prefixo else relativo
                itens.setdefault(nome, caminho)
    return sorted(itens.items())


def montar(destino, pastas, extensoes=None):
    entradas = []
    with open(destino, "wb") as saida:
        saida.write(b"RPA-3.0 %016x %08x\n" % (0, CHAVE))
        for nome, caminho in listar(pastas, extensoes):
            with open(caminho, "rb") as f:
                dados = f.read()
            inicio = saida.tell()
            saida.write(dados)
            entradas.append((nome, inicio, len(dados)))

        # O RPA-3.0 guarda o deslocamento E o tamanho com XOR da chave: o
        # RPAv3ArchiveHandler do Ren'Py faz `offset ^ key` e `dlen ^ key` no
        # indice (renpy/loader.py). Sem o XOR no tamanho, o Ren'Py lia do
        # inicio do arquivo ate' o fim do .rpa: imagem e fonte ainda abriam
        # (o decodificador para no fim dos dados), mas texto lido com
        # renpy.file (poemwords.txt) vinha com lixo depois do fim.
        indice = {
            nome: [(inicio ^ CHAVE, tamanho ^ CHAVE, b"")]
            for nome, inicio, tamanho in entradas
        }
        deslocamento = saida.tell()
        saida.write(zlib.compress(pickle.dumps(indice, protocol=2), 3))
        saida.seek(0)
        saida.write(b"RPA-3.0 %016x %08x\n" % (deslocamento, CHAVE))

    print("%s: %d arquivos, %.1f MB" % (
        destino, len(entradas), os.path.getsize(destino) / (1024.0 * 1024.0),
    ))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)

    argumentos = sys.argv[1:]
    destino = argumentos.pop(0)
    extensoes = None
    if "--extensoes" in argumentos:
        corte = argumentos.index("--extensoes")
        argumentos.pop(corte)
        resto = argumentos[corte:]
        separador = resto.index("--") if "--" in resto else len(resto)
        extensoes = {"." + extensao.lower().lstrip(".") for extensao in resto[:separador]}
        argumentos = argumentos[:corte] + resto[separador + 1:]
    if "--" in argumentos:
        argumentos.remove("--")

    montar(destino, argumentos, extensoes)

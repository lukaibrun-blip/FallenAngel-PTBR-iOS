#!/usr/bin/env python3
"""Empacota uma pasta num arquivo .rpa do Ren'Py (formato RPA-3.0).

O DDLC espera achar os assets dentro de arquivos .rpa (images.rpa,
audio.rpa...) e reclama se eles nao estiverem la. Este script monta
esses arquivos a partir das pastas soltas.

Uso: rpa_pack.py <pasta de origem> <arquivo.rpa> [prefixo]

O prefixo (opcional) e posto na frente de cada nome dentro do arquivo;
com `--plano` os nomes ficam como estao na pasta.
"""

import os
import pickle
import struct
import sys
import zlib

CHAVE = 0x42424242


def montar(origem, destino, prefixo=""):
    entradas = []
    with open(destino, "wb") as saida:
        # O cabecalho guarda o deslocamento (em hexadecimal) do indice,
        # que so e escrito no fim; o preenchimento e refeito depois.
        cabecalho = b"RPA-3.0 %016x %08x\n" % (0, CHAVE)
        saida.write(cabecalho)

        for raiz, _, arquivos in os.walk(origem):
            for arquivo in sorted(arquivos):
                caminho = os.path.join(raiz, arquivo)
                relativo = os.path.relpath(caminho, origem).replace(os.sep, "/")
                nome = prefixo + relativo
                with open(caminho, "rb") as f:
                    dados = f.read()
                inicio = saida.tell()
                saida.write(dados)
                entradas.append((nome, inicio, len(dados)))

        indice = {
            nome: [(inicio ^ CHAVE, tamanho, b"")]
            for nome, inicio, tamanho in entradas
        }
        deslocamento = saida.tell()
        saida.write(zlib.compress(pickle.dumps(indice, protocol=2), 3))

        saida.seek(0)
        saida.write(b"RPA-3.0 %016x %08x\n" % (deslocamento, CHAVE))

    print("%s: %d arquivos, %.1f MB -> %s" % (
        origem, len(entradas),
        os.path.getsize(destino) / (1024.0 * 1024.0), destino,
    ))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    prefixo = ""
    argumentos = sys.argv[1:]
    if "--plano" in argumentos:
        argumentos.remove("--plano")
    if len(argumentos) > 2:
        prefixo = argumentos[2].strip("/") + "/"
    montar(argumentos[0], argumentos[1], prefixo)

#!/usr/bin/env python3
"""Inspeciona arquivos .rpa (arquivos do Ren'Py) sem precisar do Ren'Py.

Lista o conteudo, mostra o tamanho de cada arquivo e procura palavras
conhecidas dentro dos scripts compilados, para identificar o mod.

Uso: inspect_rpa.py <arquivo.rpa> [<arquivo.rpa> ...]
"""

import collections
import os
import pickle
import sys
import zlib

# Palavras procuradas dentro dos .rpyc (que ficam em zlib dentro do .rpa).
# Guardadas como bytes UTF-8 porque os textos do Ren'Py sao UTF-8.
PALAVRAS = {
    "pt_voce": "você",
    "pt_nao": "não",
    "pt_entao": "então",
    "pt_porque": "porque",
    "pt_obrigad": "obrigad",
    "pt_traducao": "tradu",
    "en_you": "you",
    "en_the": " the ",
    "en_because": "because",
    "marca_fallen_angel": "Fallen Angel",
    "marca_fallenangel": "fallenangel",
    "marca_noa": "Noa",
    "marca_ddlc": "Doki Doki",
}


def ler_indice(caminho):
    """Le o indice do .rpa e devolve (versao, chave, entradas)."""
    with open(caminho, "rb") as f:
        cabecalho = f.readline().decode("utf-8", "replace").strip()
        partes = cabecalho.split()
        if not partes or not partes[0].startswith("RPA-"):
            raise ValueError("nao parece um .rpa: %r" % cabecalho)
        versao = partes[0]
        if versao in ("RPA-3.0", "RPA-3.2"):
            deslocamento = int(partes[1], 16)
            chave = int(partes[2], 16)
        elif versao == "RPA-2.0":
            deslocamento = int(partes[1], 16)
            chave = 0
        else:  # RPA-1.0
            deslocamento = int(partes[1])
            chave = 0
        f.seek(deslocamento)
        indice = pickle.loads(zlib.decompress(f.read()), encoding="latin-1")
    return versao, chave, indice


def ler_arquivo(f, entrada, chave):
    """Devolve os bytes de uma entrada do indice."""
    if len(entrada) >= 3:
        deslocamento, tamanho, prefixo = entrada[0], entrada[1], entrada[2]
        deslocamento ^= chave
    else:
        deslocamento, tamanho, prefixo = entrada[0], entrada[1], b""
    f.seek(deslocamento)
    dados = f.read(tamanho)
    if prefixo:
        dados = prefixo + dados[len(prefixo):]
    return dados


def texto_legivel(nome, dados):
    """Devolve o texto de um arquivo do .rpa, quando der."""
    if nome.endswith(".rpyc"):
        try:
            return zlib.decompress(dados)
        except zlib.error:
            return dados
    if nome.endswith((".rpy", ".txt", ".json")):
        return dados
    return None


def main(arquivos):
    for caminho in arquivos:
        print("=" * 70)
        print("arquivo:", caminho)
        try:
            versao, chave, indice = ler_indice(caminho)
        except Exception as erro:  # noqa: BLE001 - relatorio, nao programa
            print("  ERRO ao ler o indice:", erro)
            continue

        print("  formato:", versao)
        print("  arquivos dentro:", len(indice))

        extensoes = collections.Counter()
        total = 0
        nomes = []
        for nome, entrada in sorted(indice.items()):
            tamanho = entrada[1]
            total += tamanho
            extensoes[os.path.splitext(nome)[1].lower() or "(sem extensao)"] += 1
            nomes.append((nome, tamanho))

        print("  tamanho declarado: %.1f MB" % (total / (1024.0 * 1024.0)))
        print("  por extensao:", ", ".join(
            "%s=%d" % (ext, quantos) for ext, quantos in extensoes.most_common(12)
        ))
        print("  lista completa:")
        for nome, tamanho in nomes:
            print("    %10d  %s" % (tamanho, nome))

        # Linguagem e marcas, olhando dentro dos scripts compilados.
        contagem = collections.Counter()
        with open(caminho, "rb") as f:
            for nome, entrada in sorted(indice.items()):
                if not nome.endswith((".rpyc", ".rpy")):
                    continue
                dados = texto_legivel(nome, ler_arquivo(f, entrada, chave))
                if dados is None:
                    continue
                for rotulo, palavra in PALAVRAS.items():
                    contagem[rotulo] += dados.count(palavra.encode("utf-8"))

        print("  ocorrencias de palavras nos scripts:")
        for rotulo in PALAVRAS:
            print("    %-22s %d" % (rotulo, contagem[rotulo]))

        print("  trechos com 'Fallen Angel':")
        mostrados = 0
        with open(caminho, "rb") as f:
            for nome, entrada in sorted(indice.items()):
                if not nome.endswith((".rpyc", ".rpy")):
                    continue
                dados = texto_legivel(nome, ler_arquivo(f, entrada, chave))
                if not dados or b"Fallen Angel" not in dados:
                    continue
                print("    em", nome)
                for trecho in dados.split(b"Fallen Angel")[:3]:
                    print("      ...", trecho[-90:].decode("utf-8", "replace"))
                mostrados += 1
                if mostrados >= 5:
                    break


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1:])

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

MAXIMO_NOMES = 4000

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
    "marca_noa": "Noa",
    "marca_yuri": "Yuri",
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


def campos(entrada):
    """Normaliza a entrada do indice para uma lista de pedacos (deslocamento, tamanho, prefixo).

    O formato varia entre empacotadores: as vezes a entrada e uma tupla,
    as vezes uma lista com os pedacos do arquivo, e os numeros podem vir
    com XOR da chave aplicado.
    """
    valores = entrada
    # Desembrulha listas de um elemento so, tipo [(inicio, tamanho, prefixo)].
    while isinstance(valores, (list, tuple)) and len(valores) == 1 \
            and isinstance(valores[0], (list, tuple)):
        valores = valores[0]

    if isinstance(valores, int):
        return [(valores, 0, b"")]

    itens = list(valores)
    if itens and all(isinstance(item, (list, tuple)) for item in itens):
        pedacos = []
        for item in itens:
            pedacos.extend(campos(item))
        return pedacos

    deslocamento = itens[0] if itens else 0
    tamanho = itens[1] if len(itens) > 1 else 0
    prefixo = itens[2] if len(itens) > 2 else b""
    if isinstance(prefixo, str):
        prefixo = prefixo.encode("latin-1")
    return [(deslocamento, tamanho, prefixo)]


def ajustar(valor, chave, limite):
    """Tira o XOR da chave quando o numero nao cabe no arquivo."""
    if isinstance(valor, int) and valor > limite:
        return valor ^ chave
    return valor


def tamanho_do_rpa(entrada, chave, limite):
    """Tamanho total declarado, ja sem o XOR."""
    total = 0
    for deslocamento, tamanho, _ in campos(entrada):
        total += ajustar(tamanho, chave, limite)
    return total


def ler_arquivo(f, entrada, chave, limite):
    """Devolve os bytes de uma entrada do indice."""
    pedacos = []
    for deslocamento, tamanho, prefixo in campos(entrada):
        deslocamento = ajustar(deslocamento, chave, limite)
        tamanho = ajustar(tamanho, chave, limite)
        if deslocamento <= limite and tamanho:
            f.seek(deslocamento)
            dados = f.read(tamanho)
            if prefixo and len(prefixo) <= len(dados):
                dados = prefixo + dados[len(prefixo):]
            pedacos.append(dados)
    return b"".join(pedacos)


def texto_legivel(nome, dados):
    """Devolve o texto de um arquivo do .rpa, quando der."""
    if nome.endswith(".rpyc"):
        for tentativa in (
            lambda d: zlib.decompress(d),
            lambda d: zlib.decompress(d, -15),
            lambda d: zlib.decompressobj().decompress(d),
        ):
            try:
                return tentativa(dados)
            except zlib.error:
                continue
        return dados
    if nome.endswith((".rpy", ".txt", ".json")):
        return dados
    return None


def amostra(dados, limite=2500):
    """Trechos de texto legivel dentro de dados binarios, para bater o olho."""
    import re
    pedacos = re.findall(rb"[\x20-\x7e\xc0-\xff]{10,}", dados or b"")
    texto = " | ".join(pedaco.decode("utf-8", "replace") for pedaco in pedacos)
    return texto[:limite]


def extrair(caminho, nome_saida, destino):
    """Escreve um arquivo de dentro do .rpa no disco."""
    versao, chave, indice = ler_indice(caminho)
    if nome_saida not in indice:
        raise KeyError("%s nao esta em %s" % (nome_saida, caminho))
    limite = os.path.getsize(caminho)
    with open(caminho, "rb") as f:
        dados = ler_arquivo(f, indice[nome_saida], chave, limite)
    with open(destino, "wb") as f:
        f.write(dados)
    print("%s -> %s (%d bytes, %s)" % (nome_saida, destino, len(dados), versao))


def nomes_do_rpa(caminho):
    """Imprime um nome de arquivo por linha, para uso em scripts."""
    _, _, indice = ler_indice(caminho)
    for nome in sorted(indice):
        print(nome)


def main(arquivos):
    for caminho in arquivos:
        print("=" * 70)
        print("arquivo:", caminho)
        try:
            versao, chave, indice = ler_indice(caminho)
        except Exception as erro:  # noqa: BLE001 - relatorio, nao programa
            print("  ERRO ao ler o indice:", erro)
            continue

        print("  formato:", versao, "| chave:", hex(chave))
        print("  arquivos dentro:", len(indice))
        print("  amostra crua do indice:")
        for nome, entrada in sorted(indice.items())[:3]:
            print("    %r -> %r" % (nome, entrada))

        limite = os.path.getsize(caminho)
        extensoes = collections.Counter()
        pastas = collections.Counter()
        total = 0
        nomes = []
        for nome, entrada in sorted(indice.items()):
            tamanho = tamanho_do_rpa(entrada, chave, limite)
            total += tamanho
            extensoes[os.path.splitext(nome)[1].lower() or "(sem extensao)"] += 1
            pastas[nome.split("/")[0] + ("/" if "/" in nome else "")] += 1
            nomes.append((nome, tamanho))

        print("  tamanho declarado: %.1f MB" % (total / (1024.0 * 1024.0)))
        print("  por extensao:", ", ".join(
            "%s=%d" % (ext, quantos) for ext, quantos in extensoes.most_common(12)
        ))
        print("  por pasta:", ", ".join(
            "%s=%d" % (pasta, quantos) for pasta, quantos in pastas.most_common(20)
        ))
        print("  lista de arquivos:")
        for nome, tamanho in nomes[:MAXIMO_NOMES]:
            print("    %10d  %s" % (tamanho, nome))
        if len(nomes) > MAXIMO_NOMES:
            print("    ... e mais %d arquivos" % (len(nomes) - MAXIMO_NOMES))

        contagem = collections.Counter()
        trechos = []
        preferidos = ("chapter_1.rpyc", "chapter0.rpyc", "script.rpyc")
        amostras = []
        with open(caminho, "rb") as f:
            for nome, entrada in sorted(indice.items()):
                if not nome.endswith((".rpyc", ".rpy")):
                    continue
                bruto = ler_arquivo(f, entrada, chave, limite)
                dados = texto_legivel(nome, bruto)
                if not dados:
                    continue
                for rotulo, palavra in PALAVRAS.items():
                    contagem[rotulo] += dados.count(palavra.encode("utf-8"))
                if b"Fallen Angel" in dados and len(trechos) < 5:
                    trecho = dados.split(b"Fallen Angel")[0][-90:]
                    trechos.append((nome, trecho.decode("utf-8", "replace")))
                if nome in preferidos and len(amostras) < 2:
                    amostras.append((nome, len(bruto), len(dados), amostra(dados)))

        print("  ocorrencias de palavras nos scripts:")
        for rotulo in PALAVRAS:
            print("    %-22s %d" % (rotulo, contagem[rotulo]))
        for nome, bruto, legivel, texto in amostras:
            print("  amostra de %s (%d bytes crus, %d legiveis):" % (nome, bruto, legivel))
            print("    " + texto)
        if trechos:
            print("  trechos antes de 'Fallen Angel':")
            for nome, trecho in trechos:
                print("    em %s: ...%s" % (nome, trecho))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    if sys.argv[1] == "--nomes":
        for argumento in sys.argv[2:]:
            nomes_do_rpa(argumento)
    elif sys.argv[1] == "--extrair":
        # --extrair <rpa> <nome dentro do rpa> <arquivo de saida>
        extrair(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        main(sys.argv[1:])

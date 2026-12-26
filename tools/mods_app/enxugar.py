#!/usr/bin/env python3
"""Enxuga um jogo montado do app: imagens viram WebP, audio vira Vorbis
~96 kbps e video .webm e' reencodado em 720p VP9.

Os nomes dos arquivos e os caminhos dentro dos .rpa nao mudam: o Ren'Py
7.4.11 olha o conteudo do arquivo para saber o formato (pygame_sdl2 /
SDL_image, que tem WebP), entao um .png com bytes de WebP carrega igual.
Os .rpa sao abertos, o conteudo convertido e o arquivo remontado com
tools/rpa_pack.py.

Uso: enxugar.py <pasta_do_jogo> [...]
"""

import concurrent.futures
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import inspect_rpa
import rpa_pack

IMAGENS = (".png", ".jpg", ".jpeg", ".webp")
AUDIOS = (".ogg", ".opus")
VIDEOS = (".webm",)
SOBRAS = (".psd", ".sai", ".rpyb")

QUALIDADE_WEBP = 90
QUALIDADE_VORBIS = "2"
VIDEO_LARGURA = 1280
VIDEO_CRF = "34"


def converte_imagem(caminho):
    """Troca o conteudo da imagem por WebP (mesmo nome). Devolve (antes, depois)."""
    antes = os.path.getsize(caminho)
    tmp = caminho + ".novo"
    try:
        with Image.open(caminho) as im:
            im.load()
            if im.mode == "P":
                im = im.convert("RGBA" if "transparency" in im.info else "RGB")
            elif im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGBA")
            im.save(tmp, "WEBP", quality=QUALIDADE_WEBP, method=3)
        depois = os.path.getsize(tmp)
        if depois < antes:
            os.replace(tmp, caminho)
            return (antes, depois)
    except Exception as erro:
        print("  imagem nao convertida: %s (%s)" % (caminho, erro))
    if os.path.exists(tmp):
        os.remove(tmp)
    return (antes, antes)


def converte_audio(caminho):
    """Reencoda o audio para Vorbis ~96 kbps (mesmo nome). Devolve (antes, depois)."""
    antes = os.path.getsize(caminho)
    if antes < 120 * 1024:
        return (antes, antes)
    tmp = caminho + ".novo.ogg"
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", caminho, "-vn",
         "-map_metadata", "-1", "-c:a", "libvorbis", "-q:a", QUALIDADE_VORBIS, tmp],
        capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(tmp):
        print("  audio nao convertido: %s (%s)" % (caminho, (r.stderr or "").strip()[:160]))
        if os.path.exists(tmp):
            os.remove(tmp)
        return (antes, antes)
    depois = os.path.getsize(tmp)
    if depois < antes * 0.92:
        os.replace(tmp, caminho)
        return (antes, depois)
    os.remove(tmp)
    return (antes, antes)


def converte_video(caminho):
    """Reencoda o .webm em 720p VP9. Devolve (antes, depois)."""
    antes = os.path.getsize(caminho)
    tmp = caminho + ".novo.webm"
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", caminho,
         "-vf", "scale='min(%d,iw)':-2" % VIDEO_LARGURA,
         "-c:v", "libvpx-vp9", "-crf", VIDEO_CRF, "-b:v", "0",
         "-row-mt", "1", "-deadline", "good", "-cpu-used", "4",
         "-pix_fmt", "yuv420p",
         "-c:a", "libvorbis", "-q:a", "3",
         tmp],
        capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(tmp):
        print("  video nao convertido: %s (%s)" % (caminho, (r.stderr or "").strip()[:160]))
        if os.path.exists(tmp):
            os.remove(tmp)
        return (antes, antes)
    depois = os.path.getsize(tmp)
    if depois < antes * 0.95:
        os.replace(tmp, caminho)
        return (antes, depois)
    os.remove(tmp)
    return (antes, antes)


def trabalho(item):
    tipo, caminho = item
    if tipo == "imagem":
        antes, depois = converte_imagem(caminho)
    elif tipo == "audio":
        antes, depois = converte_audio(caminho)
    else:
        antes, depois = converte_video(caminho)
    return (tipo, caminho, antes, depois)


def junta(pasta):
    """Lista os arquivos que valem converter e apaga as sobras. Devolve (trabalhos, sobras)."""
    trabalhos = []
    sobras = 0
    for raiz, _, arquivos in os.walk(pasta):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            ext = os.path.splitext(nome)[1].lower()
            if ext in SOBRAS:
                sobras += os.path.getsize(caminho)
                os.remove(caminho)
            elif ext in IMAGENS:
                trabalhos.append(("imagem", caminho))
            elif ext in AUDIOS:
                trabalhos.append(("audio", caminho))
            elif ext in VIDEOS:
                trabalhos.append(("video", caminho))
    return trabalhos, sobras


def tamanho(pasta):
    total = 0
    for raiz, _, arquivos in os.walk(pasta):
        for nome in arquivos:
            total += os.path.getsize(os.path.join(raiz, nome))
    return total


def extrai_rpa(caminho_rpa, destino):
    """Extrai todos os arquivos de um .rpa para uma pasta, mantendo os nomes."""
    versao, chave, indice = inspect_rpa.ler_indice(caminho_rpa)
    limite = os.path.getsize(caminho_rpa)
    with open(caminho_rpa, "rb") as f:
        for nome, entrada in indice.items():
            pedacos = []
            for deslocamento, tamanho_pedaco, prefixo in inspect_rpa.campos(entrada):
                deslocamento = inspect_rpa.ajustar(deslocamento, chave, limite)
                tamanho_pedaco = inspect_rpa.ajustar(tamanho_pedaco, chave, limite)
                f.seek(deslocamento)
                dados = f.read(tamanho_pedaco)
                if prefixo:
                    dados = prefixo + dados[len(prefixo):]
                pedacos.append(dados)
            alvo = os.path.join(destino, nome)
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            with open(alvo, "wb") as saida:
                saida.write(b"".join(pedacos))


def resolve_grupo(nome, itens):
    """Roda os trabalhos num pool e imprime o resumo de um tipo."""
    if not itens:
        return 0, 0
    antes = depois = 0
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for tipo, caminho, a, d in pool.map(trabalho, itens, chunksize=1):
            antes += a
            depois += d
    print("  %-7s %3d  %7.1f MB -> %7.1f MB" % (
        nome, len(itens), antes / 1048576.0, depois / 1048576.0))
    return antes, depois


def enxuga_jogo(pasta):
    total_antes = tamanho(pasta)
    print("== %s (%.1f MB)" % (pasta, total_antes / 1048576.0))

    sobras_total = 0
    rpas = sorted(n for n in os.listdir(pasta) if n.lower().endswith(".rpa"))
    for nome_rpa in rpas:
        caminho_rpa = os.path.join(pasta, nome_rpa)
        tmp = tempfile.mkdtemp(prefix="enxugar-")
        try:
            extrai_rpa(caminho_rpa, tmp)
            trabalhos, sobras = junta(tmp)
            sobras_total += sobras

            print("  .rpa %s: %d arquivos para converter" % (nome_rpa, len(trabalhos)))
            by_type = {"imagem": [], "audio": [], "video": []}
            for item in trabalhos:
                by_type[item[0]].append(item)
            for tipo, rotulo in (("imagem", "imagens"), ("audio", "audio"), ("video", "video")):
                resolve_grupo(rotulo, by_type[tipo])

            novo_rpa = caminho_rpa + ".novo"
            rpa_pack.montar(novo_rpa, [tmp])
            os.replace(novo_rpa, caminho_rpa)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    trabalhos, sobras = junta(pasta)
    sobras_total += sobras
    by_type = {"imagem": [], "audio": [], "video": []}
    for item in trabalhos:
        by_type[item[0]].append(item)
    print("  soltos: %d imagens, %d audios, %d videos" % (
        len(by_type["imagem"]), len(by_type["audio"]), len(by_type["video"])))
    for tipo, rotulo in (("imagem", "imagens"), ("audio", "audio"), ("video", "video")):
        resolve_grupo(rotulo, by_type[tipo])

    total_depois = tamanho(pasta)
    print("  sobras apagadas: %.1f MB" % (sobras_total / 1048576.0))
    print("  total: %.1f MB -> %.1f MB" % (
        total_antes / 1048576.0, total_depois / 1048576.0))
    return total_antes, total_depois


def main(pastas):
    som_antes = som_depois = 0
    for pasta in pastas:
        antes, depois = enxuga_jogo(pasta)
        som_antes += antes
        som_depois += depois
    print()
    print("== enxugado: %.1f MB -> %.1f MB (economia de %.1f MB)" % (
        som_antes / 1048576.0, som_depois / 1048576.0, (som_antes - som_depois) / 1048576.0))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1:])

# Sonda do teste de fumaca — so no CI, nao vai no .ipa.
#
# O workflow smoke.yml copia este arquivo para dentro do jogo montado como
# zz_smoke.rpy e roda o jogo sem tela por 30 segundos. A sonda anota, no
# arquivo indicado por SMOKE_OUT, em que ponto o jogo chegou: se o init
# terminou e se o menu principal apareceu na tela. Com isso o relatorio
# distingue "morreu antes do menu" (tem traceback e nao tem a marca do menu)
# de "chegou ao menu e ficou rodando ate o timeout".

init 2000 python:
    import io as _fumaca_io
    import os as _fumaca_os
    import time as _fumaca_time

    _fumaca_saida = _fumaca_os.environ.get("SMOKE_OUT", "")

    def _fumaca_marca(texto):
        if not _fumaca_saida:
            return

        try:
            with _fumaca_io.open(_fumaca_saida, "a", encoding="utf-8") as _f:
                _f.write(u"%s %s\n" % (_fumaca_time.strftime("%H:%M:%S"), texto))
        except Exception:
            pass

    _fumaca_no_menu = False

    def _fumaca_marca_menu():
        global _fumaca_no_menu

        if not _fumaca_no_menu:
            _fumaca_no_menu = True
            _fumaca_marca("MENU PRINCIPAL NA TELA (o jogo chegou ao menu sem erro)")

    _fumaca_marca("init 2000 rodou: o init do jogo chegou ao fim")

    try:
        _fumaca_marca("tela %dx%d, variants [%s], renderer %s" % (
            config.screen_width,
            config.screen_height,
            " ".join([ v for v in config.variants if v ]),
            getattr(config, "renderer", "?")))
    except Exception:
        pass

    config.overlay_screens.append("zz_fumaca")

init 2000 screen zz_fumaca():
    if _fumaca_saida and main_menu and not _fumaca_no_menu:
        timer 0.1 action Function(_fumaca_marca_menu)

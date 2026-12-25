# Sonda do teste de fumaca — so no CI, nao vai no .ipa.
#
# O workflow smoke.yml copia este arquivo para dentro do jogo montado como
# zz_smoke.rpy e roda o jogo sem tela por 30 segundos. A sonda anota, no
# arquivo indicado por SMOKE_OUT, em que ponto o jogo chegou: se o init
# terminou, se o contexto do menu principal entrou e se a tela do menu
# principal apareceu. Com isso o relatorio distingue "morreu antes do menu"
# (tem traceback e nao tem a marca do menu) de "chegou ao menu e ficou rodando
# ate o timeout".
#
# A checagem vai num config.interact_callbacks e nao numa screen de overlay
# porque o Ren'Py desliga o overlay dentro dos menus (suppress_overlay =
# True em _enter_menu); o callback roda no comeco de cada interacao.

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

    _fumaca_contexto = False
    _fumaca_no_menu = False

    def _fumaca_checa():
        global _fumaca_contexto, _fumaca_no_menu

        if not _fumaca_saida:
            return

        try:
            if main_menu and not _fumaca_contexto:
                _fumaca_contexto = True
                _fumaca_marca("contexto do menu principal entrou")

            if not _fumaca_no_menu and renpy.get_screen("main_menu") is not None:
                _fumaca_no_menu = True
                _fumaca_marca("MENU PRINCIPAL NA TELA (o jogo chegou ao menu sem erro)")
        except Exception as _erro:
            _fumaca_marca("a sonda falhou: %r" % (_erro,))

    _fumaca_marca("init 2000 rodou: o init do jogo chegou ao fim")

    try:
        _fumaca_marca("tela %dx%d, variants [%s], renderer %s" % (
            config.screen_width,
            config.screen_height,
            " ".join([ v for v in config.variants if v ]),
            getattr(config, "renderer", "?")))
    except Exception:
        pass

    config.interact_callbacks.append(_fumaca_checa)

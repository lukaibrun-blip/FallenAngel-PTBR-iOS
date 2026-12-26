# Sonda do teste do app "DDLC Mods PT-BR" (so' no CI; nao vai no .ipa).
#
# O workflow mods-app.yml copia esta sonda como zz_teste.rpy para os quatro
# jogos do app (a tela de escolha e os tres mods) e roda base/main.py com o
# SDL sem tela. A sonda anota em SMOKE_OUT em que jogo o app esta, se a tela
# de escolha apareceu, se o menu principal do mod apareceu e, 2 segundos
# depois do menu do mod, aperta o "Voltar" sozinha (uma tela de teste com
# timer, porque o menu fica esperando um toque) para o teste ver a volta para
# a tela de escolha.

init 2000 python:
    import io as _t_io
    import os as _t_os
    import time as _t_time

    _t_saida = _t_os.environ.get("SMOKE_OUT", "")

    def _t_marca(texto):
        if not _t_saida:
            return

        try:
            with _t_io.open(_t_saida, "a", encoding="utf-8") as _f:
                _f.write(u"%s %s\n" % (_t_time.strftime("%H:%M:%S"), texto))
        except Exception:
            pass

    _t_jogo = _t_os.path.basename(config.gamedir)
    _t_marca("init 2000 rodou no jogo %s" % _t_jogo)

    _t_viu = None
    _t_interacoes = 0
    _t_voltou = False

    def _t_aperta_voltar():
        global _t_voltou

        if not _t_voltou:
            _t_voltou = True
            _t_marca("chamando o Voltar de dentro de %s" % _t_jogo)
            ddlcmods_voltar()

    def _t_checa():
        global _t_viu, _t_interacoes

        if not _t_saida:
            return

        _t_interacoes += 1

        if (_t_interacoes <= 8) or (_t_interacoes % 200 == 0):
            _t_marca("interacao %d no jogo %s (telas: menu=%s escolha=%s voltar=%s)" % (
                _t_interacoes,
                _t_jogo,
                renpy.get_screen("main_menu") is not None,
                renpy.get_screen("ddlcmods_escolha") is not None,
                renpy.get_screen("ddlcmods_voltar") is not None))

        try:
            if _t_viu is None:
                if renpy.get_screen("main_menu") is not None:
                    _t_viu = "menu"
                    _t_marca("MENU PRINCIPAL NA TELA no jogo %s" % _t_jogo)
                    renpy.display.screen.show_screen("zz_teste_voltar")
                elif renpy.get_screen("ddlcmods_escolha") is not None:
                    _t_viu = "escolha"
                    _t_marca("TELA DE ESCOLHA NA TELA no jogo %s" % _t_jogo)
        except Exception as _erro:
            _t_marca("a sonda falhou: %r" % (_erro,))

    config.interact_callbacks.append(_t_checa)


init 2000 screen zz_teste_voltar():
    zorder 400
    timer 2.0 action Function(_t_aperta_voltar)

# Botao "Voltar" do app "DDLC Mods PT-BR" — entra so' nos mods, no app
# combinado (os .ipa sozinhos do Fallen Angel e do Salvation nao o tem).
#
# O app roda os dois mods no mesmo processo do Ren'Py, um de cada vez. O
# "Voltar" conta ao main.py do app para abrir a tela de escolha no lugar do
# mod: escreve "escolha" em DDLCMODS_PROXIMO e chama renpy.quit(); o main.py
# le isso quando o Ren'Py sai e roda base/game.
#
# A tela do botao e' mostrada por um config.interact_callbacks: ele roda no
# comeco de cada interacao, inclusive nos menus do mod (onde o Ren'Py desliga
# o overlay), entao o botao aparece tanto no jogo quanto no menu principal.
# O visual vai em propriedades de cada widget, sem styles com nome proprio (o
# Ren'Py ja' passou pela tela de escolha antes de chegar aqui).

init -1488 python:
    import os as _ddlcmods_os

    def ddlcmods_voltar():
        _ddlcmods_os.environ["DDLCMODS_PROXIMO"] = "escolha"
        renpy.quit()

    def _ddlcmods_mostra_voltar():
        try:
            if renpy.get_screen("ddlcmods_voltar") is None:
                # O show_screen interno do renpy.display.screen, e nao o
                # renpy.show_screen: o renpy.show_screen pede restart da
                # interacao, e reiniciar no meio de uma interacao que veio do
                # ui.interact (como o _gl_test do comeco do jogo) perde o
                # pausebehavior dele e a interacao fica parada.
                renpy.display.screen.show_screen("ddlcmods_voltar")
        except Exception:
            pass

    config.interact_callbacks.append(_ddlcmods_mostra_voltar)


screen ddlcmods_voltar():
    zorder 300

    button:
        xpos 20
        ypos 16
        padding (26, 12)
        background Solid("#121212cc")
        hover_background Solid("#2a2a2add")
        action Function(ddlcmods_voltar)

        text "Voltar":
            font "DejaVuSans.ttf"
            size 28
            color "#ffffff"
            outlines []

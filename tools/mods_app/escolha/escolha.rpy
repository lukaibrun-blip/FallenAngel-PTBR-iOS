# Tela de escolha do app "DDLC Mods PT-BR": os dois mods, um cartao para cada.
#
# Tocar num cartao chama ddlcmods_escolher(), que escreve o nome do jogo em
# DDLCMODS_PROXIMO e chama renpy.quit(). O main.py do app le isso na saida do
# Ren'Py e abre o jogo do mod (base/game_fallenangel ou base/game_salvation)
# no lugar desta tela, no mesmo processo.

init python:
    import os as _ddlcmods_os

    def ddlcmods_escolher(jogo):
        _ddlcmods_os.environ["DDLCMODS_PROXIMO"] = jogo
        renpy.quit()

    def _ddlcmods_teste_escolhe():
        # So' no teste do CI: a sonda do teste poe uma fila de jogos em
        # DDLCMODS_TESTE; aqui sai o proximo da fila, como se o cartao dele
        # tivesse sido tocado.
        fila = [ i for i in _ddlcmods_os.environ.get("DDLCMODS_TESTE", "").split(",") if i ]

        if not fila:
            return

        _ddlcmods_os.environ["DDLCMODS_TESTE"] = ",".join(fila[1:])
        ddlcmods_escolher(fila[0])

    # So' no teste do CI: a fila de jogos que a sonda do teste pediu.
    ddlcmods_fila_de_teste = _ddlcmods_os.environ.get("DDLCMODS_TESTE", "")


# Os estilos de tudo o que esta tela usa, com fonte, tamanho e cores
# explicitos: esta tela roda no mesmo processo do Ren'Py que os mods, e quando
# o jogador aperta "Voltar" o que os mods definiram em style continua
# definido.
style ddlcmods_titulo is default:
    font "DejaVuSans.ttf"
    size 66
    color "#ffffff"
    outlines []
    text_align 0.5

style ddlcmods_cartao is default:
    xsize 900
    ysize 200
    background Solid("#1c1c1c")
    hover_background Solid("#2a2a2a")

style ddlcmods_texto is default:
    font "DejaVuSans.ttf"
    color "#ffffff"
    outlines []

style ddlcmods_nome is ddlcmods_texto:
    size 46
    bold True

style ddlcmods_descricao is ddlcmods_texto:
    size 26
    color "#bdbdbd"


screen ddlcmods_escolha():
    add Solid("#121212")

    text "DDLC Mods PT-BR":
        style "ddlcmods_titulo"
        xalign 0.5
        ypos 72

    vbox:
        xalign 0.5
        yalign 0.57
        spacing 44

        use ddlcmods_cartao("fallenangel", "icones/fallenangel.png", "Fallen Angel PT-BR", "O mod original de Doki Doki Fallen Angel")
        use ddlcmods_cartao("salvation", "icones/salvation.png", "Salvation PT-BR", "Salva a Sayori: o mod Salvation em PT-BR")

    if ddlcmods_fila_de_teste:
        timer 1.0 action Function(_ddlcmods_teste_escolhe)


screen ddlcmods_cartao(jogo, icone, nome, descricao):
    button:
        style "ddlcmods_cartao"
        action Function(ddlcmods_escolher, jogo)

        hbox:
            spacing 44
            yalign 0.5
            xoffset 56

            add icone xysize (120, 120) yalign 0.5

            vbox:
                yalign 0.5
                spacing 14

                text nome style "ddlcmods_nome"
                text descricao style "ddlcmods_descricao"


# A tela de escolha e' o jogo inteiro: nao ha menu principal antes dela.
label main_menu:
    return

label start:
    call screen ddlcmods_escolha
    return

# Ajuste de tela para iOS.
#
# O Ren'Py no iPhone liga o variant "small" (renpy/main.py, choose_variants:
# aparelho com idiom 0 recebe 'phone' e 'small'). O gui.rpy do mod tem um
# bloco justamente para esse variant:
#
#     if renpy.variant("small"):
#         gui.textbox_height = 240
#         gui.text_xpos = 90
#         gui.text_width = 1100
#         gui.text_size = 30
#
# e o screens.rpy do mod usa esses valores: a janela do dialogo fica com
# 240 px de altura, a caixa (textboxred.png, 816x146) encosta no rodape
# dessa janela e o texto comeca em x=90, y=62. Com a caixa indo de x=232
# a 1048, o texto sai 40 px a esquerda da caixa e 32 px acima do topo
# dela. Era esse o "texto fora da caixa".
#
# O mod foi desenhado em 1280x720, entao o layout de PC (o que o gui.rpy
# usa quando "small" nao esta ativo) e o certo: janela de 182 px, texto em
# x=268, y=62, largura 744 -> texto dentro da caixa, com 36 px de margem
# de cada lado. O DDLC base para iOS tambem desliga o bloco small (deixa
# um "if False" no gui.rpy dele).
#
# Sao tres correcoes, e nenhuma muda nada quando a tela virtual ja e
# 1280x720 no PC.

# 1. Tira o variant "small" antes de qualquer init rodar: roda no parse
#    do arquivo, entao vale mesmo antes do gui.rpy do mod (init -2), que
#    e quem le renpy.variant("small"). "touch" e "phone" continuam, so o
#    tamanho de tela volta a ser o de PC.
#
#    O import precisa ser "as": no store, renpy e a fachada de funcoes que
#    os arquivos comuns usam (@renpy.pure, renpy.variant...). Um
#    "import renpy.config" simples rebindaria o nome renpy para o pacote,
#    e o init -1600 de 00action_data.rpy quebrava com
#    "'module' object has no attribute 'pure'" -- o app saia na abertura.
python early:
    import renpy.config as _ios_config

    _ios_config.variants = [ v for v in _ios_config.variants if v != "small" ]

# 2. A resolucao virtual volta a ser a do mod. O porte de iOS calcula a
#    tela a partir do tamanho fisico do aparelho (config.adjust_view_size),
#    o que deixa a largura virtual acima de 1280 num iPhone deitado.
init 900 python:
    config.adjust_view_size = None
    config.screen_width = 1280
    config.screen_height = 720

# 3. Rede de seguranca: a janela do dialogo passa a ter a largura do mod e a
#    ficar centrada, em vez de esticar ate a borda da tela. Numa tela de 1280
#    o resultado e identico ao xfill True que o mod usa.
init 901:
    style window:
        xfill False
        xsize 1280
        xalign 0.5

# 4. Musica do menu: o splash do mod toca o tema do menu e o _start do
#    Ren'Py toca o config.main_menu_music de novo em seguida. Aqui a gente
#    para o canal "music" ao entrar no menu e toca o tema uma vez so, para
#    nao sobrar som de tras.
label before_main_menu:
    $ renpy.music.stop(channel="music")
    $ renpy.music.play(config.main_menu_music, channel="music", loop=True)
    return

# Diagnostico temporario: mostra no canto o que esta tocando em cada canal
# (sai na proxima build).
init 900 python:
    config.overlay_screens.append("zz_som")

screen zz_som():
    zorder 400
    frame:
        xpos 0
        ypos 0
        background "#000000cc"
        padding (8, 6)
        text ("music: %s\npoem: %s\nsound: %s\nfade: %s" % (
            renpy.music.get_playing("music"),
            renpy.music.get_playing("music_poem"),
            renpy.music.get_playing("sound"),
            config.fade_music)) size 22 color "#ffffff"

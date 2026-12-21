# Ajuste de tela para iOS.
#
# O mod posiciona o texto em coordenadas absolutas (gui.text_xpos = 268) e
# ancora a caixa de dialogo em xalign 0.5 dentro de uma janela com
# xfill True (screens.rpy, "style window"). Isso so alinha enquanto a tela
# virtual do jogo tiver os 1280 px para os quais o mod foi desenhado: numa
# tela mais larga a caixa anda para o centro e o texto fica para fora dela.
#
# Sao duas correcoes, e nenhuma muda nada quando a tela virtual ja e 1280.

# 1. A resolucao virtual volta a ser a do mod. O porte de iOS calcula a tela
#    a partir do tamanho fisico do aparelho (config.adjust_view_size), o que
#    deixa a largura virtual acima de 1280 num iPhone deitado.
init 900 python:
    config.adjust_view_size = None
    config.screen_width = 1280
    config.screen_height = 720

# 2. Rede de seguranca: a janela do dialogo passa a ter a largura do mod e a
#    ficar centrada, em vez de esticar ate a borda da tela. Numa tela de 1280
#    o resultado e identico ao xfill True que o mod usa.
init 901:
    style window:
        xfill False
        xsize 1280
        xalign 0.5

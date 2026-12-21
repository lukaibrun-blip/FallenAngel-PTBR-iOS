# Ajuste de tela para iOS — Doki Doki Salvation.
#
# E o mesmo conserto que fizemos no Fallen Angel: no iPhone o Ren'Py liga o
# variant "small" (renpy/main.py, choose_variants), e o gui.rpy do mod pode
# trocar tamanhos e posicoes da caixa e do texto por causa dele. O mod foi
# desenhado em 1280x720, entao o layout de PC e o certo.
#
# Sao tres correcoes, e nenhuma muda nada quando a tela virtual ja e
# 1280x720 no PC.

# 1. Tira o variant "small" antes de qualquer init rodar: roda no parse do
#    arquivo, entao vale mesmo antes do gui.rpy do mod (init -2), que e quem
#    le renpy.variant("small"). "touch" e "phone" continuam.
#
#    O import precisa ser "as": no store, renpy e a fachada de funcoes que os
#    arquivos comuns usam (@renpy.pure, renpy.variant...). Um
#    "import renpy.config" simples rebindaria o nome renpy para o pacote, e o
#    init de 00action_data.rpy quebrava com "'module' object has no attribute
#    'pure'" -- o app saia na abertura.
python early:
    import renpy.config as _ios_config

    _ios_config.variants = [ v for v in _ios_config.variants if v != "small" ]

# 2. A resolucao virtual volta a ser a do mod (1280x720). O porte de iOS
#    calcula a tela a partir do tamanho fisico do aparelho
#    (config.adjust_view_size), o que deixa a largura virtual acima de 1280
#    num iPhone deitado.
init 900 python:
    config.adjust_view_size = None
    config.screen_width = 1280
    config.screen_height = 720

# 3. Rede de seguranca: a janela do dialogo passa a ter a largura do mod e a
#    ficar centrada, em vez de esticar ate a borda da tela. Numa tela de 1280
#    o resultado e identico ao xfill True do mod.
init 901:
    style window:
        xfill False
        xsize 1280
        xalign 0.5

# 4. O screens.rpy do jogo (feito num Ren'Py mais novo) chama
#    HideInterface('window'), mas no 7.4.11 o HideInterface nao aceita
#    argumento: o prepare das screens quebra com
#    "TypeError: object() takes no parameters." e o jogo nao abre.
#    Aqui o HideInterface passa a aceitar (e ignorar) o argumento.
init -1490 python:
    _hide_interface_original = HideInterface

    def HideInterface(layer=None):
        return _hide_interface_original()

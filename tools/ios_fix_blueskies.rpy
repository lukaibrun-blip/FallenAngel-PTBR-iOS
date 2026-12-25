# Ajuste de tela para iOS — Doki Doki Blue Skies.
#
# E o mesmo conserto que fizemos no Fallen Angel e no Salvation: no iPhone o
# Ren'Py liga o variant "small" (renpy/main.py, choose_variants), e o gui.rpy
# do mod pode trocar tamanhos e posicoes da caixa e do texto por causa dele.
# O mod foi desenhado para a tela de PC do Ren'Py, entao o layout de PC e o
# certo.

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

# 2. A resolucao virtual fica a que o proprio mod define (config.screen_width
#    e config.screen_height do options.rpy). O porte de iOS calcula a tela a
#    partir do tamanho fisico do aparelho (config.adjust_view_size), o que
#    deixa a largura virtual diferente da do mod num iPhone deitado.
init 900 python:
    config.adjust_view_size = None

# 3. Rede de seguranca: a janela do dialogo passa a ter a largura da tela do
#    mod e a ficar centrada, em vez de esticar ate a borda da tela. Numa tela
#    com a largura do mod o resultado e identico ao do proprio mod.
init 901:
    style window:
        xfill False
        xsize config.screen_width
        xalign 0.5

# 4. As versoes mais novas do Ren'Py aceitam HideInterface(layer), que tira da
#    tela so a camada pedida; no 7.4.11 o HideInterface nao aceita argumento
#    ("TypeError: object() takes no parameters." no prepare das screens). Aqui
#    ele passa a aceitar (e ignorar) o argumento, em vez de derrubar o jogo.
init -1490 python:
    _hide_interface_original = HideInterface

    def HideInterface(layer=None):
        return _hide_interface_original()

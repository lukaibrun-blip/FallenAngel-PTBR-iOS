# Ajuste para iOS — Doki Doki Blue Skies.
#
# E a mesma familia de conserto que fizemos no Fallen Angel e no Salvation,
# mais uma coisa que so o Blue Skies tem: o jogo veio do APK do Android.

# 1. No iPhone o Ren'Py liga o variant "small" (renpy/main.py,
#    choose_variants), e o gui.rpy do mod troca tamanhos e posicoes da caixa e
#    do texto por causa dele. O mod foi desenhado em 1280x720, entao o layout
#    de PC e o certo.
#
#    Roda no parse do arquivo, entao vale mesmo antes do gui.rpy do mod
#    (init offset -2), que e quem le renpy.variant("small"). "touch", "phone"
#    e o resto continuam.
#
#    O import precisa ser "as": no store, renpy e a fachada de funcoes que os
#    arquivos comuns usam (@renpy.pure, renpy.variant...). Um
#    "import renpy.config" simples rebindaria o nome renpy para o pacote, e o
#    init de 00action_data.rpy quebrava com "'module' object has no attribute
#    'pure'" -- o app saia na abertura.
python early:
    import os as _ios_os
    import __main__ as _ios_main
    import renpy as _ios_renpy
    import renpy.config as _ios_config
    import renpy.savelocation as _ios_savelocation

    _ios_config.variants = [ v for v in _ios_config.variants if v != "small" ]

    # 2. O options.rpy do jogo (do APK do Android) aponta os saves para
    #    /sdcard/Android/data/com.blueskies.ddlc/DDLC_Blue_Skies. No iOS essa
    #    pasta nao existe: o FileLocation do savelocation.init nao consegue
    #    criar nem escrever nada la, fica inativo, e o jogo nao salva (nem
    #    guarda o persistent). Antes de o Ren'Py montar a pasta de save,
    #    volta config.savedir para a Documents do app, que e o que o
    #    path_to_saves do iOS devolve.
    def _ios_arruma_savedir():
        if not _ios_renpy.ios:
            return

        caminho = _ios_config.savedir or ""

        if caminho.startswith("/sdcard") or caminho.startswith("/storage") or not _ios_os.path.isdir(caminho):
            try:
                _ios_config.savedir = _ios_main.path_to_saves(_ios_config.gamedir)
            except Exception:
                _ios_config.savedir = _ios_os.path.join(_ios_os.environ.get("HOME", ""), "Documents")

    _ios_savelocation_init = _ios_savelocation.init

    def _ios_savelocation_init_com_ajuste():
        _ios_arruma_savedir()
        return _ios_savelocation_init()

    _ios_savelocation.init = _ios_savelocation_init_com_ajuste

    # 3. O script.rpy do mod (o do DDLC, com o caminho do Android no lugar)
    #    escreve "hxppy thxughts.png" em /sdcard/Android/data/com.blueskies.ddlc
    #    no fim do dia 7: tenta abrir com file() e, no erro, grava com open(),
    #    que tambem nao tem try. No iOS /sdcard/ nao existe e o open() sem try
    #    derrubava o jogo no fim do dia 7. Aqui open() e file() do store levam
    #    qualquer caminho /sdcard/... para Documents/sdcard/... do app, criando
    #    a pasta quando precisar; todo o resto passa igual para o Python.
    import __builtin__ as _ios_builtins

    _ios_open = _ios_builtins.open
    _ios_file = _ios_builtins.file

    def _ios_mapa_sdcard(nome):
        if isinstance(nome, basestring) and nome.startswith("/sdcard/"):
            return _ios_os.path.join(_ios_config.savedir, "sdcard", nome[len("/sdcard/"):])

        return nome

    def _ios_prepara_pasta(nome):
        try:
            pasta = _ios_os.path.dirname(nome)

            if pasta and not _ios_os.path.isdir(pasta):
                _ios_os.makedirs(pasta)
        except Exception:
            pass

    def open(*args, **kwargs):
        if args:
            args = list(args)
            args[0] = _ios_mapa_sdcard(args[0])
            _ios_prepara_pasta(args[0])

        return _ios_open(*args, **kwargs)

    def file(*args, **kwargs):
        if args:
            args = list(args)
            args[0] = _ios_mapa_sdcard(args[0])
            _ios_prepara_pasta(args[0])

        return _ios_file(*args, **kwargs)

# 4. A resolucao virtual fica a que o proprio mod define (config.screen_width
#    e config.screen_height do options.rpy: 1280x720). O porte de iOS calcula
#    a tela a partir do tamanho fisico do aparelho
#    (config.adjust_view_size), o que deixa a largura virtual diferente da do
#    mod num iPhone deitado.
init 900 python:
    config.adjust_view_size = None

# 5. Rede de seguranca: a janela do dialogo passa a ter a largura da tela do
#    mod e a ficar centrada, em vez de esticar ate a borda da tela. Numa tela
#    com a largura do mod o resultado e identico ao do proprio mod.
init 901:
    style window:
        xfill False
        xsize config.screen_width
        xalign 0.5

# 6. As versoes mais novas do Ren'Py aceitam HideInterface(layer), que tira da
#    tela so a camada pedida; no 7.4.11 o HideInterface nao aceita argumento
#    ("TypeError: object() takes no parameters." no prepare das screens, e o
#    jogo nao abre). Aqui ele passa a aceitar (e ignorar) o argumento.
init -1490 python:
    _hide_interface_original = HideInterface

    def HideInterface(layer=None):
        return _hide_interface_original()

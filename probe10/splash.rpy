init python:
    menu_trans_time = 1

    splash_message_default = "Este jogo é um trabalho não oficial de um fã, não afiliado ao Team Salvato."

    splash_messages = [
    "Por favor apoie Doki Doki Literature Club.",
    "Monika está te observando.",
    "Siga-nos no Twitter! @blueskiesmod",
    "Visite o nosso site! http://www.blueskiesmod.club",
    "Visite o site Doki Doki Translate Company para mais MODS!"
    "Continue sorrindo. Como você sempre faz. Até que o céu azul afaste as nuvens negras.",
    "Me diga então, Diga então.",
    "Wake me Up! Wake me up Inside, i Can't wake up, Wake me Up Inside, SAVE MEEE!!!",
    "Assumindo o controle direto deste mod.",
    "Nenhum arrependimento em comissões NSFW (Rance curtiu).",
    "dQw4w9WgXcQ",
    "Salve-me antes que eu caia em desespero...",
    "A música é apenas ar frito.",
    "Watashi ga kita!!!",
    "Mangas não são literatura.",
    "Sozinho de novo naturalmente.",
    "Se não conseguir quebrar a casca do ovo, o pintinho morrerá sem nascer.",
    "Após 2 anos de desenvolvimento. Esperançosamente, a espera valerá a pena.",
    "-... . / ... ..- .-. . / - --- / -.. .-. .. -. -.- / -.-- --- ..- .-. / -.. --- -.- .. - .. -. .",
    "El Psy Kongroo",
    "Teoria da Relatividade... é tão romântica. Mas é tão trágica também.",
    "I am mad scientist! It's so cool! Sonuvabitch!",
    "Huh? Meu relógio parou de funcionar...",
    "Leon não fez nada de errado.",
    "AVRILLAVIGNE!",
    "Essa também deve ser a vontade da causalidade.",
    "Pessoas morrem quando são mortas.",
    "Estou sentindo um 7 forte para um 8 claro neste aqui.",
    "Recorte seus malditos memes.",
    "Rota Sakurai x Mãe do MC quando?",
    "Seus dedos do pé. Entregue-os.",
    "Este é um momento pensive_skintone_5.",
    "Sem memes no #geral",
    "Microondas são tipo mmmmmmmmmmmmmmmmmmmmm",
    "Por que você está fazendo no computador? Vá lá fora é tão lindo.",
    "Você vai carregar esse peso",
    "Por que você joga esses jogos de bebê? Eu quero schüt.",
    "Este mod quase matou os Diretores. Por favor, dê seu amor a eles. <3",
    "Este mod quase matou os Tradutores. Por favor, dê seu amor a eles. <3",
    "E o Blue Skies? quando sai?",
    "Blue Skies 2 so em 2031",
    "Se você ver essa mensagem, Parabens você ganhou um biscoito!",
    "Rance observa você vendo hentai.",
    "Se você ver essa mensagem, Mande Print Pro Rance para receber seu Biscoito.",

    ]

image splash_warning = ParameterizedText(style="splash_text", xalign=0.5, yalign=0.5)


image menu_logo:
    "/mod_assets/Logo.png"
    subpixel True
    xcenter 240
    ycenter 120
    zoom 0.60
    menu_logo_move

image menu_bg:
    topleft
    "/mod_assets/gui/menu_bg.png"
    menu_bg_move

image game_menu_bg:
    topleft
    "/mod_assets/gui/game_menu.png"
    menu_bg_loop

image menu_fade:
    "white"
    menu_fadeout

image menu_art_y:
    subpixel True
    "/mod_assets/gui/menu_art_y.png"
    xcenter 790
    ycenter 550
    zoom 1.50
    menu_art_move(1.00, 780, 1.00)

image menu_art_n:
    subpixel True
    "/mod_assets/gui/menu_art_n.png"
    xcenter 1100
    ycenter 640
    zoom 1.58
    menu_art_move(1.00, 1100, 1.00)

image menu_art_s:
    subpixel True
    "/mod_assets/gui/menu_art_s.png"
    xcenter 480
    ycenter 580
    zoom 0.68
    menu_art_move(1.00, 520, 1.00)

image menu_art_m:
    subpixel True
    "/mod_assets/gui/menu_art_m.png"
    xcenter 1000
    ycenter 640
    zoom 1.00
    menu_art_move(1.00, 1000, 1.00)

image menu_art_y_ghost:
    subpixel True
    "gui/menu_art_y_ghost.png"
    xcenter 600
    ycenter 335
    zoom 0.60
    menu_art_move(0.54, 600, 0.60)

image menu_art_n_ghost:
    subpixel True
    "gui/menu_art_n_ghost.png"
    xcenter 750
    ycenter 385
    zoom 0.58
    menu_art_move(0.58, 750, 0.58)

image menu_art_s_ghost:
    subpixel True
    "gui/menu_art_s_ghost.png"
    xcenter 510
    ycenter 500
    zoom 0.68
    menu_art_move(0.68, 510, 0.68)

image menu_art_m_ghost:
    subpixel True
    "gui/menu_art_m_ghost.png"
    xcenter 1000
    ycenter 640
    zoom 1.00
    menu_art_move(1.00, 1000, 1.00)

image menu_art_s_glitch:
    subpixel True
    "gui/menu_art_s_break.png"
    xcenter 470
    ycenter 600
    zoom 0.68
    menu_art_move(.8, 470, .8)

image menu_art_good:
    subpixel True
    "/mod_assets/gui/menu_art_good.png"
    xcenter 780
    ycenter 325
    zoom 1.50
    menu_art_move(1.00, 780, 1.00)

image menu_nav:
    "/mod_assets/gui/main_menu.png"
    menu_nav_move

image menu_particles:
    2.481
    xpos 224
    ypos 104
    ParticleBurst("gui/menu_particle.png", explodeTime=0, numParticles=20, particleTime=2.0, particleXSpeed=6, particleYSpeed=4).sm
    particle_fadeout

transform particle_fadeout:
    easeout 1.5 alpha 0





















transform menu_bg_move:
    subpixel True
    topleft
    parallel:
        xoffset 0 yoffset 0
        linear 3.0 xoffset 0 yoffset 0
        repeat
    parallel:
        ypos 0
        time 0
        ease_cubic 0 ypos 0

transform menu_bg_loop:
    subpixel True
    topleft
    parallel:
        xoffset 0 yoffset 0
        linear 3.0 xoffset 0 yoffset 0
        repeat

transform menu_logo_move:
    subpixel True
    yoffset -300
    time 1.925
    easein_bounce 1.5 yoffset 0

transform menu_nav_move:
    subpixel True
    xoffset 0
    time 0
    easein_quint 0 xoffset 0

transform menu_fadeout:
    easeout 0.75 alpha 0
    time 2.481
    alpha 0.4
    linear 0.5 alpha 0

transform menu_art_move(z, x, z2):
    subpixel True
    yoffset 0 + (1200 * z)
    xoffset (740 - x) * z * 0.5
    zoom z2 * 0.75
    time 1.0
    parallel:
        ease 1.75 yoffset 0
    parallel:
        pause 0.75
        ease 1.5 zoom z2 xoffset 0

image intro:
    truecenter
    "white"
    0.5
    "mod_assets/teamlogo.jpg" with Dissolve(0.5, alpha=True)
    2.5
    "white" with Dissolve(0.5, alpha=True)
    0.5

image warning:
    truecenter
    "white"
    "splash_warning" with Dissolve(0.5, alpha=True)
    2.5
    "white" with Dissolve(0.5, alpha=True)
    0.5

image tos = "/mod_assets/warning2.png"
image tos2 = "/mod_assets/warning_colour.png"


label splashscreen:


    default persistent.first_run = False
    if not persistent.first_run:
        $ persistent.initial_extract = False
        $ quick_menu = False
        scene white
        pause 0.5
        scene tos
        with Dissolve(1.0)
        pause 1.0
        "[config.name] é um mod de Doki Doki Literature Club feito por fãs que não é afiliado ao Team Salvato."
        "Ele é projetado para ser jogado somente após o jogo oficial ter sido concluído e contém spoilers do jogo oficial."
        menu:
            "Jogando [config.name] você confirma que terminou o DDLC."
            "Concordo.":
                pass
        "Por último, este mod contém conteúdo NSFW, incluindo nudez, que pode ser desativado nas configurações."

        scene tos2
        with Dissolve(1.5)
        pause 1.0




        scene white
        with Dissolve(1.5)

        $ persistent.first_run = True



    $ basedir = config.basedir.replace('\\', '/')



    if persistent.autoload and not _restart:
        jump autoload


    $ config.allow_skipping = False


    show white
    $ persistent.ghost_menu = False
    $ splash_message = splash_message_default
    if persistent.route:


        if persistent.route == "Sayori":
            $ config.main_menu_music = audio.say_menu
        elif persistent.route == "Natsuki":
            $ config.main_menu_music = audio.nat_menu
        else:
            $ config.main_menu_music = audio.yuri_menu
    else:
        $ config.main_menu_music = audio.t1
    $ renpy.music.play(config.main_menu_music)
    show intro with Dissolve(0.5, alpha=True)
    pause 2.5
    hide intro with Dissolve(0.5, alpha=True)

    if persistent.playthrough == 0 or 1 and renpy.random.randint(0, 2) == 0:
        $ splash_message = renpy.random.choice(splash_messages)
    show splash_warning "[splash_message]" with Dissolve(0.5, alpha=True)
    pause 2.0
    hide splash_warning with Dissolve(0.5, alpha=True)
    $ config.allow_skipping = True
    return

label warningscreen:
    hide intro
    show warning
    pause 3.0

label after_load:
    $ config.allow_skipping = allow_skipping
    $ _dismiss_pause = config.developer
    $ persistent.ghost_menu = False
    $ style.say_dialogue = style.normal

    if anticheat != persistent.anticheat:
        stop music
        scene black
        "The save file could not be loaded."
        "Are you trying to cheat?"

        $ renpy.utter_restart()
    return



label autoload:
    python:

        if "_old_game_menu_screen" in globals():
            _game_menu_screen = _old_game_menu_screen
            del _old_game_menu_screen
        if "_old_history" in globals():
            _history = _old_history
            del _old_history
        renpy.block_rollback()


        renpy.context()._menu = False
        renpy.context()._main_menu = False
        main_menu = False
        _in_replay = None


    $ renpy.pop_call()
    jump expression persistent.autoload

label before_main_menu:

    if persistent.route:


        if persistent.route == "Sayori":
            $ config.main_menu_music = audio.say_menu
        elif persistent.route == "Natsuki":
            $ config.main_menu_music = audio.nat_menu
        else:
            $ config.main_menu_music = audio.yuri_menu
    else:
        $ config.main_menu_music = audio.t1
    return

label quit:
    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

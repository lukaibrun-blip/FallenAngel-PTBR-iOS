



init -100 python:

    for archive in ['audio','images','scripts','fonts']:
        if not archive in config.archives:
            
            renpy.error("DDLC archive files not found in /game folder. Check installation and try again.")





init python:
    menu_trans_time = 1

    splash_message_default = "Este jogo é uma obra de fãs não oficial, não afiliada à Team Salvato.\n\nTradução: Pedro"

    splash_messages = [
    "Por favor, apoie o Doki Doki Literature Club.\n\nTradução: Pedro",
    "A Monika está te vendo programar.\n\nTradução:Pedro"
    ]

image splash_warning = ParameterizedText(style="splash_text", xalign=0.5, yalign=0.5)


image menu_logo:
    "/mod_assets/logo.png"
    subpixel True
    xcenter 240
    ycenter 145
    zoom 0.50
    menu_logo_move



image menu_bg:
    topleft
    "mod_assets/menu_bg_blue.png"
    menu_bg_move

image game_menu_bg:
    topleft
    "gui/menu_bg.png"
    menu_bg_loop

image menu_fade:
    "white"
    menu_fadeout




image menu_art_y:
    "mod_assets/Yuri Fallen Angel.png"

    xalign 0.8
    yalign 0.5
    zoom 0.27
    menu_art_move(0.90, 230, 0.26)


image menu_art_n:
    subpixel True
    "gui/menu_art_n.png"
    xcenter 10680
    ycenter 240
    zoom 0.35
    menu_art_move(0.58, 230, 0.40)

image menu_art_s:
    subpixel True
    "gui/menu_art_s.png"
    xcenter 495
    ycenter 10245
    zoom 0.35
    menu_art_move(0.68, 230, 0.40)

image menu_art_m:
    subpixel True
    "gui/menu_art_m.png"
    xcenter 610
    ycenter 10260
    zoom .40
    menu_art_move(1.00, 250, .45)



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
    xcenter 1000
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

image menu_nav:
    "mod_assets/game_menu.png"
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
        linear 3.0 xoffset -100 yoffset -100
        repeat
    parallel:
        ypos 0
        time 0.65
        ease_cubic 2.5 ypos -500

transform menu_bg_loop:
    subpixel True
    topleft
    parallel:
        xoffset 0 yoffset 0
        linear 3.0 xoffset -100 yoffset -100
        repeat

transform menu_logo_move:
    subpixel True
    yoffset -300
    time 1.925
    easein_bounce 1.5 yoffset 0

transform menu_nav_move:
    subpixel True
    xoffset -2000
    time 1.5
    easein_quint 1 xoffset 0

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
    "black"
    0.5
    "bg/splash.png" with Dissolve(0.5, alpha=True)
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

image tos = "bg/warning.png"
image tos2 = "bg/warning2.png"


label splashscreen:


    default persistent.first_run = False
    if not persistent.first_run:
        $ quick_menu = False
        scene white
        pause 0.5
        scene tos
        with Dissolve(1.0)
        pause 1.0
        "[config.name] é um mod de fã do Doki Doki Literature Club que não é afiliado à Team Salvato."
        "Ele foi feito para ser jogado apenas após concluir o jogo oficial, e contém spoilers da história original."
        "Os arquivos de jogo do Doki Doki Literature Club são necessários para jogar este mod e podem ser baixados gratuitamente em: http://ddlc.moe"
        menu:
            "Ao jogar [config.name], você concorda que já concluiu o Doki Doki Literature Club e aceita quaisquer spoilers presentes nele."
            "Concordo.":
                pass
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
    $ config.main_menu_music = "/mod_assets/Title_reorch.ogg"
    $ renpy.music.play(config.main_menu_music)
    show intro with Dissolve(0.5, alpha=True)
    pause 2.5
    hide intro with Dissolve(0.5, alpha=True)

    if persistent.playthrough == 2 and renpy.random.randint(0, 3) == 0:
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
        "Não foi possível carregar o arquivo de salvamento."
        "Você está tentando trapacear?"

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

label quit:
    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

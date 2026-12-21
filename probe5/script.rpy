


label start:


    $ anticheat = persistent.anticheat


    $ chapter = 0


    $ _dismiss_pause = config.developer


    $ s_name = "Sayori"
    $ m_name = "Monika"
    $ n_name = "Natsuki"
    $ y_name = "Yuri"
    $ c_name = "Caixa"
    $ a_name = "Noa-AT"
    $ w_name = "Garçonete"
    $ q_name = "Garçom"
    $ d_name = "Dr. Lankton"
    $ p_name = "Farmacêutico"
    $ d1_name = "Médico"
    $ r_name = "Rádio"
    $ k_name = "Kenji"
    $ ba_name = "Bartender"
    $ g_name = "Cara"
    $ b_name = "Garoto"
    $ o_name = "Amy"
    $ l_name = "Mulher"
    $ nn_name = "Enfermeira"
    $ i_name = "Reflexo"


    $ quick_menu = True
    $ style.say_dialogue = style.normal
    $ allow_skipping = True
    $ config.allow_skipping = True






    call chapter0 from _call_chapter0

    call chapter1 from _call_chapter1

    call chapter2 from _call_chapter2

    call chapter3 from _call_chapter3

    call chapter4 from _call_chapter4

    call chapter5 from _call_chapter5

    call chapter6 from _call_chapter6

    call chapter7 from _call_chapter7

    call chapter9 from _call_chapter9

    call chapter10 from _call_chapter10

    call chapter11 from _call_chapter11

    call chapter13 from _call_chapter13

    call chapter14 from _call_chapter14

    call chapter16 from _call_chapter16

    call chapter17 from _call_chapter17

    return




label endgame(pause_length=4.0):
    $ quick_menu = False
    stop music fadeout 2.0
    scene black
    show end
    with dissolve_scene_full
    pause pause_length
    $ quick_menu = True
    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

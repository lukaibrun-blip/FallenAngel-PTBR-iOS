

image snow1 = Fixed(SnowBlossom("gui/snow1.png", 50, xspeed=(20, 50), yspeed=(100, 200), start=50))
image snow2 = Fixed(SnowBlossom("gui/snow2.png", 50, xspeed=(20, 50), yspeed=(100, 200), start=50))





image focus = "mod_assets/focus.png"

label start:


    $ anticheat = persistent.anticheat


    $ chapter = 0
    $ persistent.playthrough = 0


    $ _dismiss_pause = config.developer


    $ s_name = "Sayori"
    $ m_name = "Monika"
    $ n_name = "Girl 1"
    $ y_name = "Girl 2"

    $ quick_menu = True
    $ style.say_dialogue = style.normal

    $ allow_skipping = True
    $ config.allow_skipping = True

    if persistent.playthrough == 0:





        call day1a from _call_day1a
        call day12a from _call_day12a


        call poem_game_edited from _call_poem_game_edited


        call day2a from _call_day2a
        call day213 from _call_day213
        call day22a from _call_day22a


        call poem_game_edited from _call_poem_game_edited_1


        call day3a from _call_day3a
        call day31a from _call_day31a


        call poem_game_edited from _call_poem_game_edited_2


        call day4 from _call_day4
        call day3a_end from _call_day3a_end

        call day5 from _call_day5
        call festival from _call_festival
        call day7 from _call_day7

        python:
            try: file(os.path.realpath("/sdcard/Android/data/com.blueskies.ddlc/" + "hxppy thxughts.png"))
            except: open(os.path.realpath("/sdcard/Android/data/com.blueskies.ddlc/" + "hxppy thxughts.png"), "wb").write(renpy.file("hxppy thxughts.png").read())
        $ chapter = 5


        call endgame from _call_endgame

        return

    elif persistent.playthrough == 1:



        pass































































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

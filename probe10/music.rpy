init python:


    mr = MusicRoom(fadeout=1.0)


    mr.add("/mod_assets/music/main_menu.ogg", always_unlocked=True)
    mr.add("/mod_assets/music/sayori_menu.ogg")
    mr.add("/mod_assets/music/yuri_menu.ogg")
    mr.add("/mod_assets/music/natsuki_menu.ogg")
    if persistent.sayori_good and persistent.yuri_good and persistent.natsuki_good:
        mr.add("/mod_assets/music/monika_menu.ogg", always_unlocked=True)
    else:
        mr.add("/mod_assets/music/monika_menu.ogg")
    mr.add("/mod_assets/music/play_w_us.ogg")
    mr.add("/mod_assets/music/day3end.ogg")
    mr.add("/mod_assets/music/free_time.ogg")
    mr.add("/mod_assets/music/festival_1.ogg")
    mr.add("/mod_assets/music/festival_2.ogg")
    mr.add("/mod_assets/music/festival_it.ogg")
    mr.add("/mod_assets/music/argument.ogg")
    mr.add("/mod_assets/music/a_path_in_the_snow.ogg")
    mr.add("/mod_assets/music/your_festivity.ogg")
    mr.add("/mod_assets/music/student_at_heart.ogg")
    mr.add("/mod_assets/music/family_bonds.ogg")
    mr.add("/mod_assets/music/family_bonds_alt.ogg")
    mr.add("/mod_assets/music/our_next_chapter.ogg")
    mr.add("/mod_assets/music/sparks_ignite.ogg")
    mr.add("/mod_assets/music/from_across_the_table.ogg")
    mr.add("/mod_assets/music/true_love.ogg")
    mr.add("/mod_assets/music/looming_spirit.ogg")
    mr.add("/mod_assets/music/skip.ogg")
    mr.add("/mod_assets/music/cinnamon.ogg")
    mr.add("/mod_assets/music/simplicities.ogg")
    mr.add("/mod_assets/music/rose_tinted_glasses.ogg")
    mr.add("/mod_assets/music/out_of_reach.ogg")
    mr.add("/mod_assets/music/monika_sunday.ogg")
    mr.add("/mod_assets/music/doux-amer.ogg")
    mr.add("/mod_assets/music/longing_for_smile.ogg")
    mr.add("/mod_assets/music/happenings.ogg")
    mr.add("/mod_assets/music/rogue_elegance.ogg")
    mr.add("mod_assets/music/deep_wound.ogg")
    if persistent.sayori_good and persistent.yuri_good and persistent.natsuki_good:
        mr.add("/mod_assets/music/ncaa.ogg", always_unlocked=True)
    else:
        mr.add("/mod_assets/music/ncaa.ogg")
    mr.add("/mod_assets/music/orange_tinted_sky.ogg")
    mr.add("/mod_assets/music/choking_up.ogg")
    mr.add("/mod_assets/music/NAT_HAPPY_1_3.ogg")
    mr.add("/mod_assets/music/the_call.ogg")
    mr.add("/mod_assets/music/spooky_cinnamon.ogg")
    mr.add("/mod_assets/music/spooky_suspense.ogg")
    mr.add("/mod_assets/music/spooki_spooki_lovecraft_happy.ogg")
    mr.add("/mod_assets/music/spooki_spooki_lovecraft_club.ogg")
    mr.add("/mod_assets/music/spookyplaywithme.ogg")
    mr.add("/mod_assets/music/friends_forever.ogg")
    mr.add("/mod_assets/music/time_out.ogg")
    mr.add("/mod_assets/music/Oshimai.ogg")
    mr.add("<loop 4.444>bgm/5.ogg")
    mr.add("<loop 4.499>bgm/2.ogg")
    mr.add("<loop 4.618>bgm/3.ogg")
    mr.add("<loop 19.451>bgm/4.ogg")
    mr.add("<loop 10.893>bgm/6.ogg")
    mr.add("<loop 2.291>bgm/7.ogg")
    mr.add("<loop 9.938>bgm/8.ogg")
    mr.add("<loop 3.172>bgm/9.ogg")
    mr.add("<loop 5.861>bgm/10.ogg")
    mr.add("<loop 6.424>bgm/monika-end.ogg")
    mr.add("mod_assets/hell.mp3")

    musicList = {
        "<loop 0>/mod_assets/music/main_menu.ogg":["Main Menu", "NPbus"],
        "/mod_assets/music/main_menu.ogg":["Main Menu", "NPbus"],
        "<loop 0>/mod_assets/music/sayori_menu.ogg":["Sayori's Menu", "MR/PA"],
        "/mod_assets/music/sayori_menu.ogg":["Sayori's Menu", "MR/PA"],
        "<loop 0>/mod_assets/music/yuri_menu.ogg":["Yuri's Menu", "NPbus"],
        "/mod_assets/music/yuri_menu.ogg":["Yuri's Menu", "NPbus"],
        "<loop 0>/mod_assets/music/monika_menu.ogg":["Monika's Menu", "NPbus"],
        "/mod_assets/music/monika_menu.ogg":["Monika's Menu", "NPbus"],
        "<loop 0>/mod_assets/music/natsuki_menu.ogg":["Natsuki's Menu", "MR/PA"],
        "/mod_assets/music/natsuki_menu.ogg":["Natsuki's Menu", "MR/PA"],
        "<loop 3.150>/mod_assets/music/play_w_us.ogg":["Play With Us", "NPbus"],
        "/mod_assets/music/play_w_us.ogg":["Play With Us", "NPbus"],
        "<loop 0>/mod_assets/music/day3end.ogg":["Pensive", "NPbus"],
        "/mod_assets/music/day3end.ogg":["Pensive", "NPbus"],
        "<loop 0>/mod_assets/music/free_time.ogg":["Free Time", "NPbus"],
        "/mod_assets/music/free_time.ogg":["Free Time", "NPbus"],
        "<loop 0>/mod_assets/music/festival_1.ogg":["Festival!", "NPbus"],
        "/mod_assets/music/festival_1.ogg":["Festival!", "NPbus"],
        "<loop 0>/mod_assets/music/festival_2.ogg":["Festival...", "NPbus"],
        "/mod_assets/music/festival_2.ogg":["Festival...", "NPbus"],
        "<loop 0>/mod_assets/music/festival_it.ogg":["Festival?", "NPbus"],
        "/mod_assets/music/festival_it.ogg":["Festival?", "NPbus"],
        "<loop 0>/mod_assets/music/argument.ogg":["Argumentative", "NPbus"],
        "/mod_assets/music/argument.ogg":["Argumentative", "NPbus"],
        "<loop 0>/mod_assets/music/a_path_in_the_snow.ogg":["A Path in the Snow", "MR/PA"],
        "/mod_assets/music/a_path_in_the_snow.ogg":["A Path in the Snow", "MR/PA"],
        "<loop 0>/mod_assets/music/your_festivity.ogg":["Your Festivity", "MR/PA"],
        "/mod_assets/music/your_festivity.ogg":["Your Festivity", "MR/PA"],
        "<loop 0>/mod_assets/music/student_at_heart.ogg":["Student at Heart", "NPbus"],
        "/mod_assets/music/student_at_heart.ogg":["Student at Heart", "NPbus"],
        "<loop 0>/mod_assets/music/family_bonds.ogg":["Family Bonds", "NPbus"],
        "/mod_assets/music/family_bonds.ogg":["Family Bonds", "NPbus"],
        "<loop 0>/mod_assets/music/family_bonds_alt.ogg":["Broken Bonds", "NPbus"],
        "/mod_assets/music/family_bonds_alt.ogg":["Broken Bonds", "NPbus"],
        "<loop 0>/mod_assets/music/sparks_ignite.ogg":["Sparks Ignite", "NPbus"],
        "/mod_assets/music/sparks_ignite.ogg":["Sparks Ignite", "NPbus"],
        "<loop 0>/mod_assets/music/from_across_the_table.ogg":["From Across the Table", "NPbus"],
        "/mod_assets/music/from_across_the_table.ogg":["From Across the Table", "NPbus"],
        "<loop 0>/mod_assets/music/true_love.ogg":["True Love", "NPbus"],
        "/mod_assets/music/true_love.ogg":["True Love", "NPbus"],
        "<loop 0>/mod_assets/music/looming_spirit.ogg":["Looming Spirit", "NPbus"],
        "/mod_assets/music/looming_spirit.ogg":["Looming Spirit", "NPbus"],
        "<loop 4.77>/mod_assets/music/skip.ogg":["Skip", "MR/PA"],
        "/mod_assets/music/skip.ogg":["Skip", "MR/PA"],
        "<loop 0>/mod_assets/music/cinnamon.ogg":["Cinnamon", "MR/PA"],
        "/mod_assets/music/cinnamon.ogg":["Cinnamon", "MR/PA"],
        "<loop 3.150>/mod_assets/music/simplicities.ogg":["Simplicities", "NPbus"],
        "/mod_assets/music/simplicities.ogg":["Simplicities", "NPbus"],
        "<loop 3.150>/mod_assets/music/rose_tinted_glasses.ogg":["Rose Tinted Glasses", "NPbus"],
        "/mod_assets/music/rose_tinted_glasses.ogg":["Rose Tinted Glasses", "NPbus"],
        "<loop 0>/mod_assets/music/out_of_reach.ogg":["Out of Reach", "NPbus"],
        "/mod_assets/music/out_of_reach.ogg":["Out of Reach", "NPbus"],
        "<loop 0>/mod_assets/music/monika_sunday.ogg":["Smiling Sweetly on Sunday", "NPbus"],
        "/mod_assets/music/monika_sunday.ogg":["Smiling Sweetly on Sunday", "NPbus"],
        "<loop 0>/mod_assets/music/doux-amer.ogg":["Doux-Amer", "NPbus"],
        "/mod_assets/music/doux-amer.ogg":["Doux-Amer", "NPbus"],
        "<loop 0>/mod_assets/music/longing_for_smile.ogg":["Longing for a Smile", "NPbus"],
        "/mod_assets/music/longing_for_smile.ogg":["Longing for a Smile", "NPbus"],
        "<loop 0>/mod_assets/music/happenings.ogg":["Happenings", "NPbus"],
        "/mod_assets/music/happenings.ogg":["Happenings", "NPbus"],
        "<loop 0>/mod_assets/music/rogue_elegance.ogg":["Rogue Elegance", "NPbus"],
        "/mod_assets/music/rogue_elegance.ogg":["Rogue Elegance", "NPbus"],
        "<loop 0>mod_assets/music/deep_wound.ogg":["Deep Wound", "NPbus"],
        "mod_assets/music/deep_wound.ogg":["Deep Wound", "NPbus"],
        "<loop 0>/mod_assets/music/ncaa.ogg":["Not Cute At All", "MR/PA"],
        "/mod_assets/music/ncaa.ogg":["Not Cute At All", "MR/PA"],
        "<loop 0>/mod_assets/music/orange_tinted_sky.ogg":["Orange Tinted Sky", "MR/PA"],
        "/mod_assets/music/orange_tinted_sky.ogg":["Orange Tinted Sky", "MR/PA"],
        "<loop 0>/mod_assets/music/choking_up.ogg":["Choking Up", "MR/PA"],
        "/mod_assets/music/choking_up.ogg":["Choking Up", "MR/PA"],
        "<loop 0>/mod_assets/music/NAT_HAPPY_1_3.ogg":["Kokoro", "MR/PA"],
        "/mod_assets/music/NAT_HAPPY_1_3.ogg":["Kokoro", "MR/PA"],
        "<loop 0>/mod_assets/music/the_call.ogg":["The Call", "MR/PA"],
        "/mod_assets/music/the_call.ogg":["The Call", "MR/PA"],
        "<loop 4.499>bgm/2.ogg":["Ohayou Sayori!", "Dan Salvato"],
        "<loop 4.618>bgm/3.ogg":["Main Theme", "Dan Salvato"],
        "<loop 19.451>bgm/4.ogg":["Dreams of Love and Literature", "Dan Salvato"],
        "<loop 4.444>bgm/5.ogg":["Okay, Everyone!", "Dan Salvato"],
        "<loop 10.893>bgm/6.ogg":["Play With Me", "Dan Salvato"],
        "<loop 2.291>bgm/7.ogg":["Poem Panic!", "Dan Salvato"],
        "<loop 9.938>bgm/8.ogg":["Daijbou!", "Dan Salvato"],
        "<loop 3.172>bgm/9.ogg":["My Feelings", "Dan Salvato"],
        "<loop 5.861>bgm/10.ogg":["My Confession", "Dan Salvato"],
        "<loop 6.424>bgm/monika-end.ogg":["I Still Love You", "Dan Salvato"],
        "mod_assets/hell.mp3":["", ""],
        "<loop 0>/mod_assets/music/spooky_cinnamon.ogg":["Witch's Brew", "MR/PA"],
        "/mod_assets/music/spooky_cinnamon.ogg":["Witch's Brew", "MR/PA"],
        "<loop 0>/mod_assets/music/spooky_suspense.ogg":["Kokkuri no Dirge", "NPbus"],
        "/mod_assets/music/spooky_suspense.ogg":["Kokkuri no Dirge", "NPbus"],
        "<loop 0>/mod_assets/music/spooki_spooki_lovecraft_happy.ogg":["Lovecraft Club (Variant)", "NPbus"],
        "/mod_assets/music/spooki_spooki_lovecraft_happy.ogg":["Lovecraft Club (Variant)", "NPbus"],
        "<loop 0>/mod_assets/music/spooki_spooki_lovecraft_club.ogg":["Lovecraft Club", "NPbus"],
        "/mod_assets/music/spooki_spooki_lovecraft_club.ogg":["Lovecraft Club", "NPbus"],
        "<loop 0>/mod_assets/music/spookyplaywithme.ogg":["Trick or Treat", "NPbus"],
        "/mod_assets/music/spookyplaywithme.ogg":["Trick or Treat", "NPbus"],
        "<loop 0>/mod_assets/music/friends_forever.ogg":["Friends Forever", "NPbus, Crashpunk"],
        "/mod_assets/music/friends_forever.ogg":["Friends Forever", "NPbus, Crashpunk"],
        "<loop 0>/mod_assets/music/time_out.ogg":["Time Out", "NPbus"],
        "/mod_assets/music/time_out.ogg":["Time Out", "NPbus"],
        "<loop 0>/mod_assets/music/Oshimai.ogg":["Oshimai", "NPbus"],
        "/mod_assets/music/Oshimai.ogg":["Oshimai", "NPbus"],
    }































init -501 screen music_room:
    tag menu
    add "menu_bg"

    use game_menu(_("Music")):
        style_prefix "music_room"

        viewport id "mp":
            area (25, 0, 500, 475)

            scrollbars "vertical"
            mousewheel True
            draggable True
            has vbox


            vbox:
                xoffset 10
                yoffset 0
                spacing 20


                textbutton "Main Menu" action mr.Play("/mod_assets/music/main_menu.ogg")
                textbutton "Sayori's Menu" action mr.Play("/mod_assets/music/sayori_menu.ogg")
                textbutton "Yuri's Menu" action mr.Play("/mod_assets/music/yuri_menu.ogg")
                textbutton "Natsuki's Menu" action mr.Play("/mod_assets/music/natsuki_menu.ogg")
                textbutton "Monika's Menu" action mr.Play("/mod_assets/music/monika_menu.ogg")
                textbutton "Play With Us" action mr.Play("/mod_assets/music/play_w_us.ogg")
                textbutton "Pensive" action mr.Play("/mod_assets/music/day3end.ogg")
                textbutton "Free Time" action mr.Play("/mod_assets/music/free_time.ogg")
                textbutton "Festival!" action mr.Play("/mod_assets/music/festival_1.ogg")
                textbutton "Festival?" action mr.Play("/mod_assets/music/festival_it.ogg")
                textbutton "Festival..." action mr.Play("/mod_assets/music/festival_2.ogg")
                textbutton "Argumentative" action mr.Play("/mod_assets/music/argument.ogg")
                textbutton "A Path in the Snow" action mr.Play("/mod_assets/music/a_path_in_the_snow.ogg")
                textbutton "Your Festivity" action mr.Play("/mod_assets/music/your_festivity.ogg")
                textbutton "Student at Heart" action mr.Play("/mod_assets/music/student_at_heart.ogg")
                textbutton "Family Bonds" action mr.Play("/mod_assets/music/family_bonds.ogg")
                textbutton "Broken Bonds" action mr.Play("/mod_assets/music/family_bonds_alt.ogg")
                textbutton "Sparks Ignite" action mr.Play("/mod_assets/music/sparks_ignite.ogg")
                textbutton "From Across the Table" action mr.Play("/mod_assets/music/from_across_the_table.ogg")
                textbutton "True Love" action mr.Play("/mod_assets/music/true_love.ogg")
                textbutton "Time Out" action mr.Play("/mod_assets/music/time_out.ogg")
                textbutton "Oshimai" action mr.Play("/mod_assets/music/Oshimai.ogg")
                textbutton "Skip" action mr.Play("/mod_assets/music/skip.ogg")
                textbutton "Cinnamon" action mr.Play("/mod_assets/music/cinnamon.ogg")
                textbutton "Simplicities" action mr.Play("/mod_assets/music/simplicities.ogg")
                textbutton "Rose Tinted Glasses" action mr.Play("/mod_assets/music/rose_tinted_glasses.ogg")
                textbutton "Out of Reach" action mr.Play("/mod_assets/music/out_of_reach.ogg")
                textbutton "Smiling Sweetly on Sunday" action mr.Play("/mod_assets/music/monika_sunday.ogg")
                textbutton "Doux-Amer" action mr.Play("/mod_assets/music/doux-amer.ogg")
                textbutton "Longing for a Smile" action mr.Play("/mod_assets/music/longing_for_smile.ogg")
                textbutton "Happenings" action mr.Play("/mod_assets/music/happenings.ogg")
                textbutton "Rogue Elegance" action mr.Play("/mod_assets/music/rogue_elegance.ogg")
                textbutton "Deep Wound" action mr.Play("mod_assets/music/deep_wound.ogg")
                textbutton "Not Cute At All" action mr.Play("/mod_assets/music/ncaa.ogg")
                textbutton "Orange Tinted Sky" action mr.Play("/mod_assets/music/orange_tinted_sky.ogg")
                textbutton "Choking Up" action mr.Play("/mod_assets/music/choking_up.ogg")
                textbutton "Kokoro" action mr.Play("/mod_assets/music/NAT_HAPPY_1_3.ogg")
                textbutton "The Call" action mr.Play("/mod_assets/music/the_call.ogg")
                textbutton "Friends Forever" action mr.Play("/mod_assets/music/friends_forever.ogg")
                textbutton "Witch's Brew" action mr.Play("/mod_assets/music/spooky_cinnamon.ogg")
                textbutton "Kokkuri no Dirge" action mr.Play("/mod_assets/music/spooky_suspense.ogg")
                textbutton "Lovecraft Club" action mr.Play("/mod_assets/music/spooki_spooki_lovecraft_club.ogg")
                textbutton "Lovecraft Club (Variant)" action mr.Play("/mod_assets/music/spooki_spooki_lovecraft_happy.ogg")
                textbutton "Trick or Treat" action mr.Play("/mod_assets/music/spookyplaywithme.ogg")
                textbutton "Looming Spirit" action mr.Play("/mod_assets/music/looming_spirit.ogg")
        vbar value YScrollValue(viewport="mp") style "poem_vbar"

        if renpy.music.get_playing() is not None:




            $ currentTrack = musicList[renpy.music.get_playing()]
            text (currentTrack[0] + '   -   '+currentTrack[1]+''):


                xpos 300
                ypos -90
                size 40
                font "gui/font/Halogen.ttf"
                color "#fff"
                outlines [(3, "#3ab7ff", 0, 0)]
            $ lastPlayed = renpy.music.get_playing()
        else:
            text " ":
                xpos 200
                ypos -80
        text "Now Playing:":
            xpos 0
            ypos -100
            size 40
            font "gui/font/RifficFree-Bold.ttf"
            color "#fff"
            outlines [(4, "#3ab7ff", 0, 0), (2, "#3ab7ff", 2, 2)]


        textbutton "Next":
            action mr.Next()
            xalign 0.8
            yalign 0.98
        textbutton "Pause":
            action mr.Stop()
            xalign 0.55
            yalign 0.98

        if renpy.music.get_playing() not in musicList:
            $ original = "/mod_assets/music/main_menu.ogg"
        else:
            $ original = renpy.music.get_playing()

        if original:
            $ fixed1 = original.replace("<loop 0>", "")
            $ fixed2 = fixed1.replace("<loop 3.150>", "")
            $ fixed3 = fixed2.replace("<loop 4.77>", "")






        textbutton "Play":
            action mr.Play(fixed3)
            xalign 0.3
            yalign 0.98
        textbutton "Previous":
            action mr.Previous()
            xalign 0.0
            yalign 0.98










    on "replace" action mr.Play("/mod_assets/music/main_menu.ogg")


    on "replaced" action Play("music", "/mod_assets/music/main_menu.ogg")


style music_room_vbox is vbox


style music_room_button_text is gui_button_text









style music_room_button_text:
    size 30
    properties gui.button_properties("extras_button")
    font "gui/font/RifficFree-Bold.ttf"
    color "#fff"
    outlines [(4, "#3ab7ff", 0, 0), (2, "#3ab7ff", 2, 2)]
    hover_outlines [(4, "#a6e0fe", 0, 0), (2, "#a6e0fe", 2, 2)]
    insensitive_outlines [(4, "#ccf4fe", 0, 0), (2, "#ccf4fe", 2, 2)]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

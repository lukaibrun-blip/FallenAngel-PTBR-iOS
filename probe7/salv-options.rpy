













define config.name = _("Doki Doki: Salvation")





define gui.show_name = True




define config.version = "1.1"





define gui.about = _("")






define build.name = "Doki_Doki_Salvation"







define config.has_sound = True
define config.has_music = True
define config.has_voice = True













define config.main_menu_music = "menu.ogg"










define config.enter_transition = dissolve
define config.exit_transition = dissolve




define config.intra_transition = dissolve




define config.after_load_transition = None




define config.end_game_transition = None
define config.end_splash_transition = Dissolve(1.0)















define config.window = "auto"




define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)







default preferences.text_cps = 25





default preferences.afm_time = 15
















define config.save_directory = "DDS11"






define config.window_icon = "gui/window_icon.png"



define config.has_autosave = False
define config.autosave_on_quit = False
define config.autosave_slots = 0
define config.has_quicksave = False
define config.has_autosave = False
define config.developer = True
define config.rollback_enabled = config.developer





init python:




















    build.archive("scripts", "all")
    build.archive("images", "all")
    build.archive("audio", "all")
    build.archive("video", "all")
    build.archive("fonts", "all")

    build.classify("game/**.jpg", "images")
    build.classify("game/**.png", "images")
    build.classify("game/**.rpy", "scripts")
    build.classify("game/**.rpyc", "scripts")
    build.classify("game/**.txt", "scripts")
    build.classify("game/**.chr", "scripts")
    build.classify("game/**.wav", "audio")
    build.classify("game/**.ogg", "audio")
    build.classify("game/**.ttf", "fonts")
    build.classify("game/**.ogv", "video")
    build.classify("game/**.webm", "video")

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('**.rpy', None)
    build.classify('**.psd', None)
    build.classify('**.sublime-project', None)
    build.classify('**.sublime-workspace', None)
    build.classify('/music/*.*', None)
    build.classify('script-regex.txt', None)
    build.classify('/game/10', None)
    build.classify('/game/cache/*.*', None)









    build.documentation('*.html')
    build.documentation('*.txt')

    build.include_old_themes = False
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

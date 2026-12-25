init -501 screen extras():
    tag menu
    add "menu_bg"


    use game_menu(_("Extras")):
        style_prefix "extras"
        vbox:
            xoffset 10
            yoffset -45

            text _("Sabemos que os jogadores estão desampontados por não ter uma rota da Monika.")
            text _("Então aqui estão as cenas da Monika que infelizmente não conseguimos colocar")
            text _("na versão final do mod!")

            grid 1 3:

                spacing 30


                yoffset 40

                textbutton "Primeira cena exclusiva da Monika":
                    action Start("monika_exclusive_1")



                textbutton "Segunda cena exclusiva da Monika":
                    action Start("monika_exclusive_2")



                textbutton "Cena de Domingdo da Monika":
                    action Start("ch4_exclusive_monika")

style extras_vbox is vbox

style extras_text is gui_text
style extras_button_text is gui_button_text

style extras_text:
    size 30
    font "gui/font/Halogen.ttf"
    color "#fff"
    outlines [(3, "#3ab7ff", 0, 0)]



style extras_button_text:
    size 45
    properties gui.button_properties("extras_button")
    font "gui/font/RifficFree-Bold.ttf"
    color "#fff"
    outlines [(4, "#3ab7ff", 0, 0), (2, "#3ab7ff", 2, 2)]
    hover_outlines [(4, "#a6e0fe", 0, 0), (2, "#a6e0fe", 2, 2)]
    insensitive_outlines [(4, "#ccf4fe", 0, 0), (2, "#ccf4fe", 2, 2)]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

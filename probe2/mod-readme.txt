=== tutorial.txt ===

=== work/mod/Fallen Angel/README.html (sem tags) ===
Doki Doki Literature Club! Readme 
 Basic Help 
 To advance through the game, left-click or press the space or enter keys. When at a menu,
 left-click to make a choice, or use the arrow keys to select a choice and enter to activate it.
 Game Menu 
 When playing a game, press the escape key to enter the game menu. The game menu
 gives the following choices:
 Return 
 Returns to the game. 
 Save Game 
 Allows you to save a game by clicking on a save slot. 
 Load Game 
 Allows you to load a game by clicking on a save slot. Clicking on "Auto" accesses the automatic save slots. 
 Preferences 
 Changes the game preferences (options/configuration):
 Display 
 Switches between fullscreen and windowed mode. 
 Text Speed 
 Controls the rate at which text displays. The further to the right this slider is, the faster the text
 will display. All the way to the right causes text to be shown instantly. 
 Skip - Unseen Text 
 Chooses between skipping messages that have been already seen (in any play through the game), and
 skipping all messages. 
 Skip - After Choices 
 Controls if skipping stops upon reaching a menu. 
 Auto-Forward Time 
 Controls automatic advance. The further to the left this slider is, the shorter the amount of time
 before the game advances. All the way to the right means text will never auto-forward. 
 Music and Sound Volume 
 Controls the volume of the Music and Sound effect channels, respectively. The further to the
 right these are, the louder the volume. 
 Main Menu 
 Returns to the main menu, ending the current game. 
 Quit 
 Exits the game; the game will be closed and ended. 
 Key and Mouse Bindings 
 Left-click, Enter 
 Advances through the game, activates menu choices, buttons, and sliders. 
 Space 
 Advances through the game, but does not activate choices. 
 Arrow Keys 
 Navigates between menu choices, buttons, and sliders. 
 Ctrl 
 Causes skipping to occur while the ctrl key is held down. 
 Escape 
 Enters the game menu. When in the game menu, returns to the game. 
 Right-click, H 
 Hides the text window and other transient displays. 
 F 
 Toggles fullscreen mode 
 S 
 Takes a screenshot, saving it in a file named screenshotxxxx.png, where xxxx is a serial number. 
 Alt-M, Command-H 
 Hides (iconifies) the window. 
 Alt-F4, Command-Q 
 Quits the game. 
 Delete 
 When a save slot is selected, deletes that save slot. 
 Deleting Save Data & Accessing Files 
 In some cases, you may want to delete your save data to start the game completely over. To do this, navigate to the game folder and delete the file named firstrun . The next time you start the game, you will be asked to delete your save data. Select Yes, delete my existing data. The game will then start from the beginning.
 Steam 
 If you are running DDLC on Steam, you can access the game files by right-clicking the game in your Library, then selecting Properties . In the Local Files tab, click the Browse local files... button. This will open a window with the game directory.
 Mac (non-Steam) 
 Mac users can access the game directory by right-clicking on the DDLC application and selecting Show Package Contents . Then, the game directory can be found in Contents/Resources/autorun .
 Legal Notice 
 This program contains free software licensed under a number of licenses, including the GNU Lesser Public License. A
 complete list of software is available at http://www.renpy.org/doc/html/license.html .

=== work/mod/Fallen Angel/game/00action_file.rpy (inicio) ===
﻿# Copyright 2004-2017 Tom Rothamel <pytom@bishoujo.us>
#
# Permission is hereby granted, free of charge, to any person
# obtaining a copy of this software and associated documentation files
# (the "Software"), to deal in the Software without restriction,
# including without limitation the rights to use, copy, modify, merge,
# publish, distribute, sublicense, and/or sell copies of the Software,
# and to permit persons to whom the Software is furnished to do so,
# subject to the following conditions:
#
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
# NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
# LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
# OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
# WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

init -1500 python:
    ##########################################################################
    # File contstants.

    _weekday_name_long = [
        _("{#weekday}Segunda"),
        _("{#weekday}Terça"),
        _("{#weekday}Quarta"),
        _("{#weekday}Quinta"),
        _("{#weekday}Sexta"),
        _("{#weekday}Sábado"),
        _("{#weekday}Domingo"),
    ]


    _weekday_name_short = [
        _("{#weekday_short}Seg"),
        _("{#weekday_short}Ter"),
        _("{#weekday_short}Qua"),

=== work/mod/Fallen Angel/game/00layout.rpy (inicio) ===
﻿# Copyright 2004-2017 Tom Rothamel <pytom@bishoujo.us>
#
# Permission is hereby granted, free of charge, to any person
# obtaining a copy of this software and associated documentation files
# (the "Software"), to deal in the Software without restriction,
# including without limitation the rights to use, copy, modify, merge,
# publish, distribute, sublicense, and/or sell copies of the Software,
# and to permit persons to whom the Software is furnished to do so,
# subject to the following conditions:
#
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
# NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
# LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
# OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
# WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

init -1400 python:

    # basics: The width of a thumbnail.
    config.thumbnail_width = 66

    # basics: The height of a thumbnail.
    config.thumbnail_height = 50

    # Should autosave be called when the game is about to quit?
    config.autosave_on_quit = True

    # Should the confirm screen be used?
    config.confirm_screen = True

    class Layout():
        def __call__(self, func):
            setattr(self, func.func_name, func)
            return func


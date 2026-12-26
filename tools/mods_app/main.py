# @PydevCodeAnalysisIgnore

# main.py do app "DDLC Mods PT-BR".
#
# E' o main.py do porte de DDLC para iOS do Paisseon (o main.py do Ren'Py, com
# a licenca MIT logo abaixo), com uma mudanca: em vez de abrir sempre
# base/game, o app traz quatro jogos no mesmo base/ e troca de um para o outro
# no mesmo processo do Ren'Py:
#
#   base/game              a tela de escolha do app (o jogo deste arquivo)
#   base/game_fallenangel  o Fallen Angel PT-BR inteiro, do .ipa dele
#   base/game_salvation    o Salvation PT-BR inteiro, do .ipa dele
#   base/game_blueskies    o Blue Skies PT-BR inteiro, do .ipa dele
#
# A tela de escolha escreve o nome do jogo em DDLCMODS_PROXIMO e chama
# renpy.quit(); o botao "Voltar" dentro do mod faz o mesmo com "escolha". Este
# arquivo pega essa QuitException, devolve o que o Ren'Py guardou de um jogo
# para o outro (config, caches de imagem e fonte, telas, audio, canais) e
# chama renpy.main.main() de novo com o config.gamedir do jogo pedido.
#
# A janela e o OpenGL nao sao recriados na troca: a Interface do Ren'Py fica
# com started=True e continua a mesma (a resolucao virtual e' 1280x720 na tela
# de escolha e nos mods, entao nao muda nada para o desenho). Por isso a
# tela de escolha define config.adjust_view_size = None e 1280x720 no
# options.rpy dela.

# This file is part of Ren'Py. The license below applies to Ren'Py only.
# Games and other projects that use Ren'Py may use a different license.

# Copyright 2004-2021 Tom Rothamel <pytom@bishoujo.us>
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

from __future__ import print_function, absolute_import

import copy
import os
import sys
import warnings

# Functions to be customized by distributors. ################################


def path_to_common(renpy_base):
    return renpy_base + "/renpy/common"


def path_to_saves(gamedir, save_directory=None):
    """
    Igual ao do main.py do Ren'Py. Nao e' usado para escolher a pasta de save
    do app (quem escolhe e' _prepara(), que da uma pasta por jogo), mas o
    renpy.main.main() chama __main__.path_to_saves quando config.savedir esta
    vazio, entao a funcao continua aqui.
    """

    import renpy # @UnresolvedImport

    if save_directory is None:
        save_directory = renpy.config.save_directory
        save_directory = renpy.exports.fsencode(save_directory)

    # Makes sure the permissions are right on the save directory.
    def test_writable(d):
        try:
            fn = os.path.join(d, "test.txt")
            open(fn, "w").close()
            open(fn, "r").close()
            os.unlink(fn)
            return True
        except:
            return False

    # Android.
    if renpy.android:
        paths = [
            os.path.join(os.environ["ANDROID_OLD_PUBLIC"], "game/saves"),
            os.path.join(os.environ["ANDROID_PRIVATE"], "saves"),
            os.path.join(os.environ["ANDROID_PUBLIC"], "saves"),
            ]

        for rv in paths:
            if os.path.isdir(rv) and test_writable(rv):
                break

        print("Saving to", rv)

        return rv

    # iOS: a pasta Documents do app.
    if renpy.ios:
        from pyobjus import autoclass
        from pyobjus.objc_py_types import enum

        NSSearchPathDirectory = enum("NSSearchPathDirectory", NSDocumentDirectory=9)
        NSSearchPathDomainMask = enum("NSSearchPathDomainMask", NSUserDomainMask=1)

        NSFileManager = autoclass('NSFileManager')
        manager = NSFileManager.defaultManager()
        url = manager.URLsForDirectory_inDomains_(
            NSSearchPathDirectory.NSDocumentDirectory,
            NSSearchPathDomainMask.NSUserDomainMask,
            ).lastObject()

        try:
            rv = url.path().UTF8String().decode("utf-8")
        except:
            rv = url.path.UTF8String().decode("utf-8")

        print("Saving to", rv)
        return rv

    # No save directory given.
    if not save_directory:
        return os.path.join(gamedir, "saves")

    path = renpy.config.renpy_base

    while True:
        if os.path.isdir(path + "/Ren'Py Data"):
            return path + "/Ren'Py Data/" + save_directory

        newpath = os.path.dirname(path)
        if path == newpath:
            break
        path = newpath

    if renpy.macintosh:
        rv = "~/Library/RenPy/" + save_directory
        return os.path.expanduser(rv)

    elif renpy.windows:
        if 'APPDATA' in os.environ:
            return os.environ['APPDATA'] + "/RenPy/" + save_directory
        else:
            rv = "~/RenPy/" + renpy.config.save_directory
            return os.path.expanduser(rv)

    else:
        rv = "~/.renpy/" + save_directory
        return os.path.expanduser(rv)


# Returns the path to the Ren'Py base directory (containing common and the
# launcher, usually.) No iOS este arquivo e' base/main.py, entao e' a pasta
# base/ do app.
def path_to_renpy_base():
    renpy_base = os.path.dirname(os.path.realpath(sys.argv[0]))
    renpy_base = os.path.abspath(renpy_base)

    return renpy_base


##############################################################################
# O app dos mods.

# Os jogos do app: o nome que vai em DDLCMODS_PROXIMO e a pasta dentro de
# base/ que tem o jogo.
PASTAS = {
    "escolha": "game",
    "fallenangel": "game_fallenangel",
    "salvation": "game_salvation",
    "blueskies": "game_blueskies",
    }

# O jogo que abre junto com o app.
PRIMEIRO = "escolha"

# Valores do modulo renpy.config antes de qualquer jogo rodar. Sao eles que
# voltam na troca de jogo, para o que um mod mexeu no config nao ficar valendo
# no outro (cada mod tem o seu options.rpy e define o que precisa).
_config_inicial = { }


def _guarda_config(renpy):
    for k, v in vars(renpy.config).items():
        if k.startswith("__"):
            continue

        try:
            _config_inicial[k] = copy.deepcopy(v)
        except Exception:
            _config_inicial[k] = v


def _volta_config(renpy):
    for k, v in _config_inicial.items():
        try:
            setattr(renpy.config, k, copy.deepcopy(v))
        except Exception:
            setattr(renpy.config, k, v)


def _limpa(renpy, jogo):
    """
    Devolve o Ren'Py ao estado de antes de um jogo rodar, para o proximo jogo
    comecar limpo, e escolhe a pasta de saves desse jogo.
    """

    # init_system_styles e' posto pelo proprio Ren'Py ao carregar o
    # _errorhandling, antes do init de qualquer jogo, e nao esta no estado
    # inicial do config: guarda antes de devolver o config, senao a volta
    # apaga ele e o main() do proximo jogo quebra em
    # renpy.config.init_system_styles().
    _init_system_styles = getattr(renpy.config, "init_system_styles", None)
    if _init_system_styles is not None:
        _config_inicial["init_system_styles"] = _init_system_styles

    # config.renderer e config.gl2 sao gravados pelo get_draw_constructors com
    # o renderizador em uso (com RENPY_RENDERER no ambiente ele grava o nome e
    # poe gl2 = False). Sem guardar, a volta do config os devolve para "auto"
    # e True, e no jogo seguinte o _gl_performance_test ve' o renderizador de
    # software sem ter sido pedido ("sw" ou um gl2 sem models), abre a tela de
    # aviso de desempenho e espera um toque que nunca vem.
    for _nome in ("renderer", "gl2"):
        _valor = getattr(renpy.config, _nome, None)
        if _valor is not None:
            _config_inicial[_nome] = _valor

    _volta_config(renpy)

    # Uma pasta de saves por jogo: os mods sao DDLC, entao usam o mesmo
    # save_directory; sem isso eles dividiriam os saves e o persistent (e
    # carregar um save de um mod no outro quebraria). A pasta ja' fica criada
    # aqui: o ajuste de iOS do Blue Skies troca config.savedir pela Documents
    # do app quando a pasta dele ainda nao existe no savelocation.init.
    renpy.config.savedir = os.path.join(
        os.environ.get("HOME", "/tmp"), "Documents", "ddlcmods", jogo)

    try:
        if not os.path.isdir(renpy.config.savedir):
            os.makedirs(renpy.config.savedir, 0o777)
    except Exception:
        pass

    # Audio: cala o que estiver tocando e esquece os canais. O jogo seguinte
    # registra os canais dele no init (o registro so vale no init_phase).
    try:
        for c in list(renpy.audio.audio.all_channels):
            try:
                c.fadeout(0)
            except Exception:
                pass

        del renpy.audio.audio.all_channels[:]
        renpy.audio.audio.channels.clear()
    except Exception:
        pass

    # Imagens e fontes: os dois mods tem arquivos com o mesmo nome
    # (gui/textbox.png, as fontes, ...), entao o cache de um nao pode servir o
    # outro (nem o da tela de escolha).
    try:
        renpy.game.interface.kill_textures()
    except Exception:
        pass

    try:
        renpy.display.im.reset_module()
    except Exception:
        pass

    try:
        renpy.text.font.face_cache.clear()
        renpy.text.font.font_cache.clear()
        renpy.text.font.scaled_image_fonts.clear()
        renpy.text.font.image_fonts.clear()
    except Exception:
        pass

    # Arquivos: as listagens de pasta, os .rpa indexados e o mapa de nomes.
    try:
        renpy.loader.cleardirfiles()
        renpy.loader.loadable_cache.clear()
        renpy.loader.hash_cache.clear()
        renpy.loader.old_config_archives = None
        renpy.loader.quit_importer()
        renpy.loader.init_importer()
    except Exception:
        pass

    # Persistent: o backup do que foi salvo e' do jogo anterior.
    try:
        renpy.persistent.backup.clear()
        renpy.persistent.persistent_mtime = 0
    except Exception:
        pass

    # O renpy.translation guarda em old_language a ultima lingua pedida e
    # volta na hora em change_language() quando a lingua pedida e' a mesma.
    # No jogo seguinte isso pula a aplicacao dos deferred_styles (os `style`
    # de um jogo com config.defer_styles, como o DDLC/Fallen Angel) e todos os
    # estilos com nome ficam faltando. Devolve o old_language ao estado
    # inicial e esvazia a fila de estilos adiados.
    try:
        renpy.translation.old_language = "language never set"
        del renpy.translation.deferred_styles[:]
    except Exception:
        pass

    # Modulos do Ren'Py (_errorhandling, tl/None/common): o
    # renpy.exports.load_module guarda num set do processo os nomes que ja'
    # carregou e nao carrega de novo. No jogo seguinte o script e' outro, e
    # sem carregar o _errorhandling de novo o label _errorhandling (que o
    # 00library chama no fim do init) nao existiria.
    try:
        renpy.exports.loaded_modules.clear()
    except Exception:
        pass

    # Os default statements acumulam os de todos os scripts carregados no
    # processo; os do jogo anterior nao valem para o proximo. E o store guarda
    # em "_defaults_set" os nomes que ja' receberam default: sem esquecer, o
    # jogo seguinte que da' default na mesma variavel (quick_menu, nos dois
    # mods) cai em "store.quick_menu is being given a default a second time".
    try:
        del renpy.ast.default_statements[:]
    except Exception:
        pass

    try:
        for _d in renpy.python.store_dicts.values():
            _d.pop("_defaults_set", None)
    except Exception:
        pass

    try:
        del renpy.ast.define_statements[:]
    except Exception:
        pass

    # Telas definidas pelo jogo anterior (a tela de escolha e os dois mods tem
    # screens com o mesmo nome, como main_menu).
    try:
        renpy.display.screen.screens.clear()
        renpy.display.screen.screens_by_name.clear()
        renpy.display.screen.predict_cache.clear()
    except Exception:
        pass

    # O que fica de um jogo para o outro na Interface (a janela em si nao e'
    # recriada).
    try:
        ui = renpy.game.interface

        if ui is not None:
            ui.old_scene = { }
            ui.transition = { }
            ui.ongoing_transition.clear()
            ui.transition_from.clear()
            ui.transition_time.clear()
            ui.shown_window = False
            ui.suppress_transition = False
            ui.suppress_overlay = False
            ui.mouse_move = None
            ui.restart_interaction = True
            ui.force_redraw = True
            ui.first_frame = True
    except Exception:
        pass

    # O savelocation.init() do proximo jogo comeca uma thread de varredura; a
    # do jogo anterior para aqui.
    try:
        renpy.savelocation.quit()
    except Exception:
        pass


def _arruma_camadas():
    """
    A Interface e' a mesma desde a tela de escolha, e ela guarda as
    propriedades das camadas de quando foi criada. Cada jogo tem as suas
    camadas (config.layers, como a "front" do DDLC/Fallen Angel), entao elas
    sao refeitas logo depois do init do jogo, antes da primeira cena.
    """

    import renpy

    ui = renpy.game.interface

    if ui is None:
        return

    props = { }

    for layer in renpy.config.layers + renpy.config.top_layers:
        if layer in renpy.config.layer_clipping:
            x, y, w, h = renpy.config.layer_clipping[layer]
            props[layer] = dict(
                xpos=x, xanchor=0, ypos=y, yanchor=0,
                xmaximum=w, ymaximum=h, xminimum=w, yminimum=h,
                clipping=True)
        else:
            props[layer] = dict()

    ui.layer_properties = props


def _roda(renpy, renpy_base, basedir, args, jogo):
    """
    Uma volta do Ren'Py com o config.gamedir do jogo pedido. Sai por
    QuitException quando o jogo manda sair (o cartao da tela de escolha, o
    botao "Voltar").
    """

    renpy.game.args = args
    renpy.config.renpy_base = renpy_base
    renpy.config.basedir = basedir
    renpy.config.gamedir = os.path.join(basedir, PASTAS[jogo])
    renpy.config.args = [ ]
    renpy.config.logdir = basedir

    try:
        if not os.path.exists(renpy.config.logdir):
            os.makedirs(renpy.config.logdir, 0o777)
    except Exception:
        pass

    print("DDLC Mods PT-BR: abrindo %s (%s) | estilos: %d" % (jogo, renpy.config.gamedir, len(renpy.style.styles)))

    renpy.main.main()


def main():
    renpy_base = path_to_renpy_base()

    # Add paths.
    if os.path.exists(renpy_base + "/module"):
        sys.path.append(renpy_base + "/module")

    sys.path.append(renpy_base)

    if os.path.exists(renpy_base + "/renpy.zip"):
        sys.path.append(renpy_base + "/renpy.zip")

    # Ignore warnings that happen.
    warnings.simplefilter("ignore", DeprecationWarning)

    # Parse the arguments.
    try:
        import renpy.arguments
        # O renpy/display/core.py usa renpy.bootstrap.report_error; o modulo
        # precisa estar importado (o renpy.py do Ren'Py importa antes de
        # chamar o bootstrap()).
        import renpy.bootstrap
    except ImportError:
        print("Could not import Ren'Py. Please ensure you decompressed Ren'Py", file=sys.stderr)
        print("correctly, preserving the directory structure.", file=sys.stderr)
        raise

    args = renpy.arguments.bootstrap()

    # Check that we have installed pygame properly.
    try:
        import pygame_sdl2
        if not ("pygame" in sys.modules):
            pygame_sdl2.import_as_pygame()
    except:
        print("Could not import pygame_sdl2. Please ensure that this program has been built", file=sys.stderr)
        print("and unpacked properly. Also, make sure that the directories containing", file=sys.stderr)
        print("this program do not contain : or ; in their names.", file=sys.stderr)
        raise

    # Ditto for the Ren'Py module.
    try:
        import _renpy; _renpy
    except:
        print("Could not import _renpy. Please ensure that this program has been built", file=sys.stderr)
        print("and unpacked properly.", file=sys.stderr)
        raise

    # Load up all of Ren'Py.
    import renpy
    renpy.import_all()
    import renpy.error
    renpy.loader.init_importer()

    _guarda_config(renpy)

    # O renpy.main.main() roda renpy.game.post_init depois do init do jogo e
    # antes do _start: e' onde _arruma_camadas refaz as camadas da Interface
    # (as do jogo que vai rodar; o config.start_callbacks nao serve porque o
    # init do common recria ele a cada jogo).
    renpy.game.post_init.append(_arruma_camadas)

    basedir = renpy_base
    jogo = PRIMEIRO

    try:
        while True:
            _limpa(renpy, jogo)

            # O pedido do jogo anterior ja' foi lido; o proximo jogo comeca
            # sem pedido nenhum.
            os.environ.pop("DDLCMODS_PROXIMO", None)

            try:
                _roda(renpy, renpy_base, basedir, args, jogo)
                break

            except renpy.game.QuitException:
                proximo = os.environ.get("DDLCMODS_PROXIMO", "")

                if proximo not in PASTAS:
                    break

                jogo = proximo
                continue

            except renpy.game.UtterRestartException:
                continue

            except KeyboardInterrupt:
                break

            except renpy.game.ParseErrorException:
                break

            except Exception as e:
                renpy.error.report_exception(e)
                break

        return 0

    finally:
        try:
            renpy.display.tts.tts(None)
        except Exception:
            pass

        try:
            renpy.display.im.cache.quit()
        except Exception:
            pass

        try:
            if renpy.display.draw:
                renpy.display.draw.quit()
        except Exception:
            pass

        try:
            renpy.audio.audio.quit()
        except Exception:
            pass


if __name__ == "__main__":
    sys.exit(main())

# Options da tela de escolha do app "DDLC Mods PT-BR".
#
# Este jogo (base/game) e' so' a tela de escolha. Cada mod roda inteiro do
# seu lado (base/game_fallenangel, base/game_salvation, base/game_blueskies),
# com o options.rpy dele; o main.py do app troca de um jogo para o outro.

define config.name = "DDLC Mods PT-BR"
define config.version = "1.0"

define config.save_directory = "DDLCModsPTBR"

# A tela de escolha e os tres mods usam 1280x720. A janela do Ren'Py e'
# aberta uma vez so', na tela de escolha, e continua a mesma nos mods: por
# isso a resolucao virtual e o adjust_view_size daqui sao os que valem para
# todos (o ajuste de iOS de cada mod tambem poe 1280x720).
define config.screen_width = 1280
define config.screen_height = 720
define config.adjust_view_size = None

define config.developer = False

# A tela de escolha nao toca nada.
define config.has_sound = False
define config.has_music = False
define config.has_voice = False

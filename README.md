# Doki Doki Fallen Angel — PT-BR para iOS

Tradução para **iOS (IPA)** do mod **Doki Doki Fallen Angel** de *Doki Doki Literature Club!*, usando a tradução em português brasileiro já feita pela comunidade.

## Créditos

- **Mod original:** *Doki Doki Fallen Angel*, criado por **Noa-AT**.
- **Tradução PT-BR (PC e Android):** feita por **BisDBr** (u/BisDBr), com permissão do criador, publicada em [r/DDLCMods](https://www.reddit.com/r/DDLCMods/comments/1vieogs/doki_doki_fallen_angel_tradu%C3%A7%C3%A3o_em_portugu%C3%AAs/).
  - PC: [DDAC-Fallen Angel.rar](https://drive.google.com/file/d/10Sw4CDYmHoWNRmnfCxYZPQJNH6YBvAnt/view?usp=sharing)
  - Android: [com.pedro.fallenangel-release.apk](https://www.mediafire.com/file/65ooj9sx0w07g63/com.pedro.fallenangel-release.apk/file)
- **Porte base para iOS (DDLC):** [Paisseon/DDLC](https://github.com/Paisseon/DDLC).

## Como o IPA é montado

O pacote PT-BR não é um jogo completo: é um mod para ser copiado **por cima** de uma instalação do DDLC (`tutorial.txt`, do Doki Doki Adaptation Club). Então o build faz o mesmo, dentro do app do iOS:

1. Baixa o RAR PT-BR e extrai `Fallen Angel/game/`.
2. Baixa o `DDLC.ipa` do Paisseon e abre o app; a pasta do jogo é `base/game/`.
3. Apaga os scripts soltos da base (`.rpyc`/`.rpy`/`.rpa`) — o `scripts.rpa` do mod já traz o conjunto completo, incluindo os `00action_file`/`00layout` que ele usa.
4. Copia o mod por cima (os dois `.rpa` e as imagens de gui).
5. Empacota os assets da base em `images.rpa`, `audio.rpa` e `fonts.rpa`, separados por extensão como o `options.rpy` do DDLC faz. Isso é obrigatório: o `splash.rpy` do mod aborta com *"DDLC archive files not found in /game folder"* se `audio`, `images`, `scripts` e `fonts` não estiverem em `config.archives`. Os nomes dentro dos `.rpa` são os caminhos relativos a `game/` (`images/bg/…`, `bgm/…`, `sfx/…`), que é como os scripts pedem os arquivos.
6. Renomeia o app para **Fallen Angel**, troca o bundle id para `com.ptbr.fallenangel`, remove a assinatura antiga e empacota o `.ipa` sem assinatura.

## O ajuste de tela do iOS

O mod foi desenhado em 1280×720 e posiciona o texto em coordenadas absolutas (`gui.text_xpos = 268`, `gui.text_width = 744`) numa janela de 182 px (`gui.textbox_height`), com a caixa (`textboxred.png`, 816×146) encostada no rodapé dessa janela (`screens.rpy`, `style window`).

No iPhone o Ren'Py liga o variant `small` (`renpy/main.py`, `choose_variants`), e o `gui.rpy` do mod tem um bloco para ele que troca `textbox_height` para 240, `text_xpos` para 90 e `text_width` para 1100. Com a janela de 240 px o texto sai 32 px acima do topo da caixa e 140 px à esquerda dela — era o "texto fora da caixa". O DDLC base para iOS desliga esse bloco (deixa um `if False:` no `gui.rpy` dele).

O build copia `tools/ios_fix.rpy` para o jogo, que:

1. tira o variant `small` de `config.variants` num `python early:` (roda no parse, antes do `init -2` do `gui.rpy` do mod), devolvendo os valores de PC;
2. volta a resolução virtual para 1280×720 (`config.adjust_view_size = None`);
3. fixa a janela do diálogo em 1280 px centrada.

O import do item 1 precisa ser `import renpy.config as ...`: no store, `renpy` é a fachada de funções que os arquivos comuns usam (`@renpy.pure`, `renpy.variant`…), e um `import renpy.config` simples rebindava esse nome — o init de `00action_data.rpy` quebrava com `'module' object has no attribute 'pure'` e o app saía na abertura.

O ajuste é conferido no CI pelo workflow [Variant probe](.github/workflows/variant.yml): ele roda o jogo montado com `RENPY_VARIANT="small phone touch ios"` e compara os valores de interface com e sem o fix. Com o fix: `gui.text_xpos 268`, `gui.text_width 744`, `gui.textbox_height 182`, `gui.text_size 24`.

## O que foi conferido

- O pacote é mesmo o Fallen Angel PT-BR: `00action_file.rpy` com os dias da semana em português, `tutorial.txt` em português, splash com "Tradução: Pedro", e os assets `Yuri Fallen Angel.png`, `YurixMC cg1`, `cryingyuri.png`, `yuribedroomsplash.png`.
- `scripts.rpa` tem 63 arquivos (16 capítulos + `ch_Act4` + os scripts da base); `mod_assets.rpa` tem 154 (125 png, 21 ogg, 6 mp3, 1 webm, 1 ttf).
- Os `.rpyc` do mod e da base usam o mesmo `script_version` (`5003000`) e o mesmo formato `RENPY RPC2`, então carregam no mesmo motor.
- Ren'Py da base iOS: **7.4.11** (`script_version.txt`).

Os relatórios brutos ficam em `probe/` e `probe2/`.

## O Doki Doki Salvation

O mesmo repositório também monta o **Doki Doki Salvation em português brasileiro** sobre a base iOS do DDLC. O jogo PT-BR vem do APK da comunidade *Doki Doki Salvation PTBR* (Internet Archive). O Ren'Py do Android guarda o jogo em `assets/x-game/` com `x-` na frente de cada pedaço do caminho (`x-gui/x-bar/x-bottom.png` = `gui/bar/bottom.png`), então o build:

1. baixa o APK e a base iOS do Paisseon;
2. decodifica `assets/x-game/` para um `game/` normal (1026 arquivos: 6 `.rpyc`, imagens, áudio, fontes, `tl/` e os `.chr`);
3. apaga os scripts soltos da base (para não duplicar label), copia o jogo PT-BR, leva os `.chr` para `base/characters/`, troca o bundle id para `com.ptbr.salvation` e empacota o `.ipa` sem assinatura;
4. publica em Releases (tag `salvation-N`) e roda o lint do Ren'Py 7.4.11.

Dois ajustes são necessários porque o APK é de Android e de um Ren'Py mais novo que o da base (7.4.11):

- `initextract.rpyc`: cria pastas em `/sdcard` no init — no iOS dá `Permission denied` e o jogo não abre; o build apaga esse arquivo;
- `HideInterface('window')` (no `screens.rpy` do jogo): no 7.4 o `HideInterface` não aceita argumento (`object() takes no parameters.`); o `tools/ios_fix_salvation.rpy` aceita e ignora o argumento.

O workflow é [salvation.yml](.github/workflows/salvation.yml); o lint do `.ipa` publicado é conferido por [salvation-check.yml](.github/workflows/salvation-check.yml). Os relatórios ficam em `probe6/` e `probe9/`.

## O Doki Doki Blue Skies

O repositório também monta o **Doki Doki Blue Skies 1.0.5 em português brasileiro** sobre a base iOS do DDLC, do mesmo jeito que o Salvation. O jogo PT-BR vem do pacote *Doki Doki Blue Skies 1.0.5 (Português)* do acervo *Doki Doki Android Mods PT-BR* no Internet Archive (um APK de Android, com o mesmo layout `assets/x-game/` com `x-` no começo de cada pedaço do caminho).

O workflow [blueskies.yml](.github/workflows/blueskies.yml) baixa o APK e a base do Paisseon, decodifica o jogo (1556 arquivos: 40 `.rpyc`, imagens, áudio, fontes, os `.chr`), apaga os scripts soltos da base, leva os `.chr` para `base/characters/`, tira o `initextract.rpyc` (o `/sdcard` do Android), renomeia o app para **Blue Skies** com o bundle id `com.blueskies.ptbr` e ícone próprio, e publica o `.ipa` sem assinatura (tag `blueskies-N`).

O `tools/ios_fix_blueskies.rpy` copiado para o jogo faz, além do que já é feito no Fallen Angel e no Salvation:

- tira o variant `small`, desliga o `config.adjust_view_size` e fixa a janela do diálogo na largura da tela do mod (1280) — o `gui.rpy` do Blue Skies tem um bloco para `small` que trocaria a caixa para 240 px;
- aceita e ignora o argumento de `HideInterface('window')`, que o 7.4.11 não aceita;
- volta `config.savedir` para a pasta **Documents** do app antes do `savelocation.init`: o `options.rpy` do mod (do APK) grava `config.savedir = "/sdcard/Android/data/com.blueskies.ddlc/DDLC_Blue_Skies"`, e no iOS essa pasta não existe — sem isso o jogo não salva nem guarda o persistent;
- mostra `open()` e `file()` para dentro da Documents quando o caminho começa com `/sdcard/`: no fim do dia 7 o `script.rpy` do mod grava `hxppy thxughts.png` em `/sdcard/...` num `open()` sem `try`, que derrubava o jogo.

O lint do Ren'Py 7.4.11 no `.ipa` publicado é conferido por [blueskies-check.yml](.github/workflows/blueskies-check.yml), que também descompila os scripts do mod com o unrpyc. O relatório do jogo montado dá 44 356 blocos de diálogo, 422 568 palavras e 2 374 836 caracteres, com os avisos normais de conteúdo do mod. Os relatórios ficam em `probe10/`.

## O teste de fumaça (rodar o jogo no CI)

O lint carrega o script e roda o init, mas não abre a tela nem passa pelo menu principal: um erro que só acontece em tempo de execução (no init depois do lint, ou na hora de mostrar o menu) passaria batido. O workflow [smoke.yml](.github/workflows/smoke.yml) pega o último `.ipa` publicado de cada mod (Fallen Angel e Salvation), monta a pasta do jogo e roda cada um sem tela por 30 segundos:

- `SDL_VIDEODRIVER=dummy` e `SDL_AUDIODRIVER=dummy` (sem janela e sem som);
- `RENPY_RENDERER=sw`, o renderizador de software do Ren'Py, com `PYGAME_SDL2_AVOID_GL=1` — o driver `dummy` do SDL não tem OpenGL, e sem esse hint o `pygame_sdl2` cai com *"OpenGL support is either not configured in SDL or not available in current SDL video driver (dummy)"*;
- `RENPY_SKIP_SPLASHSCREEN=1`, porque o splash espera clique e o jogo ficaria parado nele.

A sonda [tools/smoke.rpy](tools/smoke.rpy) (copiada para o jogo como `zz_smoke.rpy`, só no CI) anota no relatório se o init chegou ao fim, se o contexto do menu principal entrou e se a screen `main_menu` apareceu na tela — ela olha num `config.interact_callbacks` porque o Ren'Py desliga o overlay dentro dos menus. O relatório em `probe11/resumo.txt` dá uma linha de resultado por mod e, quando há traceback, aponta o trecho do erro. O último resultado, nas builds `ptbr-13` e `salvation-8`: os dois chegaram ao menu principal sem traceback e ficaram rodando até o timeout.

## O app DDLC Mods PT-BR (Fallen Angel, Salvation e Blue Skies juntos)

O workflow [mods-app.yml](.github/workflows/mods-app.yml) monta um app só, **DDLC Mods PT-BR** (`com.ddlcmods.ptbr`), com os três mods já prontos — cada um com o seu jogo, o seu ajuste de tela e o seu ícone — e publica o `.ipa` sem assinatura em Releases (tag `modsapp-N`).

O app abre numa **tela de escolha** (fundo `#121212`, título branco e três cartões: **Fallen Angel PT-BR**, **Salvation PT-BR** e **Blue Skies PT-BR**, cada um com o ícone do mod). Tocar num cartão abre o mod; dentro dele, o botão **Voltar** no canto superior esquerdo volta para a escolha. Cada mod guarda os saves e o persistent numa pasta própria (`Documents/ddlcmods/<mod>`), então um não mexe no outro.

- `tools/mods_app/escolha/` é o jogo da tela de escolha (`escolha.rpy`, `options.rpy`); vira `base/game` no lugar do jogo da base.
- `tools/mods_app/main.py` vira o `base/main.py` do app. Ele roda o laço do Ren'Py (`renpy.main.main()`) quantas vezes for preciso, trocando `renpy.config.gamedir` entre `base/game` (escolha), `base/game_fallenangel`, `base/game_salvation` e `base/game_blueskies` quando a escolha ou o **Voltar** gravam `DDLCMODS_PROXIMO` e chamam `renpy.quit()`. Como no iOS o Ren'Py não deixa recarregar (`renpy.reload_all()` levanta exceção em mobile), a troca limpa à mão o que ficou do jogo anterior (estilos diferidos, defaults, telas, fontes, áudio, camadas, cache do loader) e mantém a mesma interface/GL do processo.
- `tools/mods_app/voltar.rpy` vira `zz_ddlcmods.rpy` dentro dos três mods (só no app junto; os builds separados de cada mod não mudam).
- `tools/mods_app/teste.rpy` é a sonda do CI: com `DDLCMODS_TESTE="fallenangel,salvation,blueskies,sair"` a tela de escolha escolhe Fallen Angel sozinha, a sonda aperta o **Voltar**, a escolha escolhe Salvation, aperta o **Voltar**, escolhe Blue Skies, aperta o **Voltar** de novo e sai. O relatório está em `probe13/resumo.txt` (e o IPA e o app são os mesmos do build: a sonda só entra na cópia rodada no CI).

## Deixando o app leve (imagens WebP, áudio ~96 kbps, vídeo 720p)

O `.ipa` com os três mods inteiros tinha 1,88 GB (o limite de um arquivo em Releases do GitHub é 2 GB). Medindo o que pesava (`probe14/`): 827 MB de imagens PNG (quase todas em 1280×720 ou maiores), 408 MB de OGG com bitrate médio de 152 kbps, 198 MB de `.webm` em 1080p, 12 MB de PSD/SAI que o jogo não usa, e 219 MB de arquivos repetidos entre os mods (o mesmo `bgm/1.ogg`, por exemplo, em dois ou três deles).

O `tools/mods_app/enxugar.py` roda no build depois de copiar cada mod e, sem mudar nenhum nome de arquivo (dentro ou fora dos `.rpa`):

- converte cada imagem para **WebP** (qualidade 90) — o Ren'Py 7.4.11 desta base usa SDL_image com WebP (a sonda `mods-app-light-probe.yml` carregou um WebP com nome `.png` pelo `pgrender.load_image` e no SDK, e o binário iOS tem `_IMG_LoadWEBP_RW`), então o `images/bg/x.png` continua com o mesmo nome, só com bytes de WebP;
- reencoda o áudio `.ogg` para **Vorbis ~96 kbps** (`ffmpeg -q:a 2`);
- reencoda os `.webm` para **720p VP9** (crf 34, o binário tem VP9 e Vorbis);
- apaga `.psd`, `.sai` e `.rpyb`;
- abre cada `.rpa`, lê com `tools/inspect_rpa.py`, troca os arquivos por dentro e remonta com `tools/rpa_pack.py`.

Conversão de `.rpa` exigiu corrigir o `tools/rpa_pack.py`: o RPA-3.0 guarda o **deslocamento e o tamanho** com XOR da chave (o `RPAv3ArchiveHandler` do Ren'Py faz `offset ^ key` e `dlen ^ key`), e o `rpa_pack` antigo guardava o tamanho sem XOR. Por isso, depois de remontar, o `renpy.file('poemwords.txt')` lia do início até o fim do `.rpa` e trazia lixo após o último campo, quebrando o `float()` do `script-poemgame.rpy` no Fallen Angel (`UnicodeEncodeError: 'decimal' codec`). As imagens e fontes ainda abriam porque o decodificador ignora o que vem depois do fim dos dados.

O resultado sai no log do job ("Enxugar os três mods" e o `du -sh` antes/depois). A build 20, com o `rpa_pack` corrigido, fechou em **510 MB** (o `.ipa` de 1,88 GB) e passou o teste do app no CI: escolha → Fallen Angel → Voltar → escolha → Salvation → Voltar → escolha → Blue Skies → Voltar → escolha → saiu sozinho, sem traceback.

## Baixar o IPA pronto

Cada build publica o `.ipa` na página de **[Releases](https://github.com/lukaibrun-blip/FallenAngel-PTBR-iOS/releases)** do repositório. Baixe o `.ipa` da build mais recente e instale.

O arquivo é **sem assinatura**. Instale com TrollStore, SideStore, AltStore, KravaSign ou com a sua conta de desenvolvedor — nenhum `.ipa` fora da App Store instala sem assinatura.

## Como gerar o IPA

O build roda no GitHub Actions (não precisa de Mac):

1. Aba **Actions** → **Build Fallen Angel PT-BR IPA** → **Run workflow**.
2. Baixe o artifact `FallenAngel-PTBR-unsigned-ipa`.
3. Descompacte e instale o `.ipa` com KravaSign, AltStore, SideStore, TrollStore ou sua conta de desenvolvedor.

## Estado

- [x] Fonte da tradução localizada
- [x] Pacote PT-BR verificado (mod e idioma)
- [x] Scripts mesclados com a base iOS
- [x] Build do IPA no GitHub Actions
- [ ] Teste em aparelho real

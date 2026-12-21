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

O mesmo repositório também monta o **Doki Doki Salvation** (mod original 1.1, de 12gizguy6) sobre a mesma base iOS do DDLC. O pacote do mod já traz `audio.rpa`, `fonts.rpa`, `images.rpa`, `scripts.rpa` e `video.rpa`, e os `.chr` em `characters/`, então o build só precisa:

1. baixar o `Doki Doki Salvation 1.1.zip` do Internet Archive e a base iOS do Paisseon;
2. apagar da base os arquivos soltos com o mesmo nome dos que estão nos `.rpa` do mod (o arquivo solto venceria o `.rpa`);
3. copiar o `game/` do mod por cima, os `.chr` para `base/characters/`, trocar o bundle id para `com.ptbr.salvation` e empacotar o `.ipa` sem assinatura;
4. publicar em Releases (tag `salvation-N`) e rodar o lint do Ren'Py 7.4.11 no jogo montado.

O workflow é [salvation.yml](.github/workflows/salvation.yml). O relatório do pacote e o lint ficam em `probe6/`.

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

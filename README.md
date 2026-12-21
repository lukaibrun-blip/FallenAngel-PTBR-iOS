# Doki Doki Fallen Angel — PT-BR para iOS

Tradução para **iOS (IPA)** do mod **Doki Doki Fallen Angel** para *Doki Doki Literature Club!*, usando a tradução em português brasileiro já feita pela comunidade.

## Créditos

- **Mod original:** *Doki Doki Fallen Angel*, criado por **Noa_AT**.
- **Tradução PT-BR (PC e Android):** feita por **BisDBr** (u/BisDBr), publicada em [r/DDLCMods](https://www.reddit.com/r/DDLCMods/comments/1vieogs/doki_doki_fallen_angel_tradu%C3%A7%C3%A3o_em_portugu%C3%AAs/).
  - PC: [DDAC-Fallen Angel.rar](https://drive.google.com/file/d/10Sw4CDYmHoWNRmnfCxYZPQJNH6YBvAnt/view?usp=sharing)
  - Android: [com.pedro.fallenangel-release.apk](https://www.mediafire.com/file/65ooj9sx0w07g63/com.pedro.fallenangel-release.apk/file)
- **Porte base para iOS (DDLC):** [Paisseon/DDLC](https://github.com/Paisseon/DDLC).
- **Referência de build iOS de mods Ren'Py:** [claccers/Monika-After-iOS](https://github.com/claccers/Monika-After-iOS).

## O que este repositório faz

Monta o jogo para iOS a partir de:

1. O pacote de tradução PT-BR do Fallen Angel (Google Drive).
2. Os arquivos base do DDLC para iOS (Paisseon/DDLC).
3. Ren'Py 7.8.7 + `renios`, com o Xcode do GitHub Actions (macOS), gerando um **IPA sem assinatura**.

O IPA gerado é instalado com KravaSign, AltStore, SideStore, TrollStore ou com sua própria conta de desenvolvedor.

## Como gerar o IPA

O build roda no GitHub Actions (não é preciso ter um Mac):

1. Vá na aba **Actions**.
2. Escolha **Build Fallen Angel PT-BR IPA**.
3. Toque em **Run workflow**.
4. Ao terminar, baixe o artifact `FallenAngel-PTBR-unsigned-ipa`.
5. Descompacte e instale o `.ipa`.

## Estado

- [x] Fonte da tradução localizada
- [ ] Estrutura do pacote PT-BR mapeada
- [ ] Scripts mesclados com a base iOS
- [ ] Build do IPA no GitHub Actions

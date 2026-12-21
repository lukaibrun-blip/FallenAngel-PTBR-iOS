

label chapter11:

    stop music fadeout 2.0
    play music t106
    scene bg act3
    with dissolve_scene_half
    pause 7.0


    stop music fadeout 6.0
    scene bg splash2
    with dissolve_scene_half
    pause 2.0

    scene bg bedroom
    with fade
    play music t111

    "Eu não sei que dia é hoje."
    "Nem sei que horas são."
    "Desde que recebi a notícia sobre a Sayori, não saí do meu quarto."
    "As únicas vezes em que levanto da cama são para comer e ir ao banheiro."
    "Na verdade, só para o segundo, já que raramente sinto vontade de comer."
    "A dor do meu estômago vazio é a única coisa que sinto."
    "Não consigo aceitar que não pude salvar minha melhor amiga."
    "Eu era a única pessoa que podia ter feito algo, e não fiz nada."
    play sound knock
    "..."
    "Batidas suaves soam na porta do meu quarto."
    "Fico em silêncio."
    "A voz abafada da Yuri vem do outro lado."
    y "[player]."
    y "Por favor, saia daí."
    "É a mesma frase, todos os dias."
    "E todo dia me recuso a sair da cama."
    "Eu falhei com todos."
    "Não posso encarar ninguém, se não vou só trazer mais dor a eles."
    y "Por favor..."
    y "Você precisa entender que a culpa não foi sua."
    "Mentiras."
    "Tudo mentira."
    "Ela não estava lá quando a Sayori me entregou seu coração."
    "Ela não estava lá quando eu o esmaguei e joguei fora."
    y "Você não pode ficar trancado nesse quarto pelo resto da vida."
    y "Você precisa sair e conversar comigo."
    y "Por favor, me ouça."
    "Será que ela não entende que eu não quero ajuda?"
    "Ajuda é para quem merece."
    y "Tudo bem, então..."
    y "Não precisa falar comigo."
    y "Eu só queria te entregar isto."
    "Um pedaço de papel desliza por debaixo da porta."
    "Fico deitado na cama por algum tempo antes de finalmente me levantar."
    mc "*suspiro*"
    "Pego o pedaço de papel."
    call showpoem (poem_y4) from _call_showpoem_5
    stop music fadeout 2.0
    play music t111
    mc "Hã?"
    "Os poemas da Yuri costumam ser bem simbólicos e enigmáticos."
    "Mas não tenho dificuldade alguma em decifrar este."
    "Este poema só pode ser sobre mim e a Yuri."
    "Eu represento o pássaro que pode voar livremente."
    "E ela me observa com admiração e inveja."
    "Mesmo depois de tudo o que fiz, ela ainda me tem em consideração."
    "Mas por quê?"
    "Enxugo uma lágrima do meu rosto."
    "Por baixo da porta, ainda consigo ver uma sombra."
    "Giro a maçaneta devagar."
    show yuri 3bn zorder 2 at face
    with vpunch
    play sound fall
    "A Yuri perde o equilíbrio para dentro e tromba em mim."
    "Eu tropeço e, de algum jeito, acabamos ambos sentados na cama."
    "Ela me abraça com força e desaba a chorar no meu peito."
    y 3bo "[player]..."
    "Envolvo meus braços ao redor dela."
    "Ela dá leves batidinhas no meu peito."
    show yuri 2br zorder 2 at t11
    y "Nunca mais faça isso."
    y 2bt "Por mim."
    "Ela me encara com o olhar fixo."
    "E volta a esconder o rosto no meu peito."
    show yuri zorder 2 at s11
    y 2bw "Eu achei que tinha te perdido..."
    mc "Desculpa, Yuri."
    mc "Agora você vê que sou só um fracassado."
    y 3br "Não diga isso."
    y 3bt "Por favor, não diga uma coisa dessas."
    "Ela continua me encarando."
    "Olho de volta para ela."
    "Seus suaves olhos tom de lavanda, vermelhos de tanto chorar, cruzam com os meus."
    mc "Por que você está aqui?"
    y 3bv "Foi como você mesmo me disse..."
    y "Quando a gente ama alguém, a gente não desiste."
    y 3bs "Porque desistir dói demais."
    "Amor..."
    "Uma palavra tão confusa e dolorosa."
    "A palavra que causou toda essa desgraça."
    "Ainda assim, não consigo tirá-la da cabeça."
    mc "O poema que você escreveu..."
    mc "É exatamente isso o que você sente?"
    "A Yuri acena com a cabeça."
    "Ela já parou de chorar."
    y 3bt "Eu estava perdida no meu próprio mundo..."
    y "Afastava todos acreditando que seria melhor, mas só estava me trancando em mim mesma."
    y "Mas você..."
    y "Você é forte... Pode superar qualquer coisa."
    y 2bs "E me mostrou que eu também posso ser assim."
    mc "Eu não sou incrível assim, Yuri."
    mc "Você me colocou num pedestal tão alto que eu jamais vou alcançar."
    mc "Olha para mim... Olha a tragédia que eu causei."
    "A Yuri acolhe meu rosto com a mão."
    "Sua mão está quente e macia."
    y 2bt "Montanhas não se erguem sem grandes tremores."
    y "Não deixe que este momento defina quem você é."
    show yuri 1bs
    "Continuo encarando o fundo dos olhos dela."
    "Talvez ela esteja certa."
    "Eu estava me torturando pelo que aconteceu com a Sayori."
    "Acabei me tornando exatamente aquilo de que eu tentava salvar os outros."
    y 2bt "Você me ajudou."
    y "Agora é a minha vez de ajudar você."
    y "Você não precisa mais sofrer sozinho."
    show yuri 2bs
    "Ouvindo isso, eu finalmente desmorono."
    "Não tento mais segurar as lágrimas."
    "A Yuri e eu caímos num choro profundo."
    "Ficamos ali sentados em silêncio."
    "Abraçados."
    y 3bf "Ah... eu trouxe algo para você."
    mc "O quê?"
    show yuri zorder 1 at thide
    hide yuri
    "A Yuri dá um pulo para fora do quarto."
    show yuri 2ba zorder 2 at t11
    "E logo volta com algo nas mãos."
    "Ela tira uma sacola de trás das costas."
    mc "O que é isso?"
    y 1bj "É só uma lembrancinha."
    y "Um presente de agradecimento."
    y 1bt "Por tudo o que fez por mim."
    mc "Não precisava ter se incomodado..."
    y 2bi "Eu sei que não."
    "A Yuri me oferece um sorriso doce."
    "Coloco a mão dentro da sacola."
    "Sinto algo pesado e sólido. Parece uma peça de madeira."
    "Tiro o objeto para fora."
    "É um rádio portátil antigo."
    y 2bs "Encontrei em um antiquário no centro da cidade."
    y "Achei tão charmoso... e como sei o quanto você gosta de música..."
    "Toco o acabamento de madeira até encontrar os botões."
    "*clique*"
    r "Se você me ama, me deixe irrrr--!"
    "*clique*"
    r "Ei, Delilah, como é estar em--"
    "*clique*"
    r "Anjo caído, na escuridão, nunca pensei que você cairia tão--"
    "*clique*"
    r "Você é a minha Wonderwall--"
    "*clique*"
    "Olho de volta para a Yuri."
    mc "Obrigado, Yuri."
    y 2bt "Ainda tem mais uma coisa."
    mc "Mais?"
    "Meto a mão na sacola novamente."
    "Puxo o segundo objeto."
    "É um porta-retratos."
    "Com uma foto da Yuri."
    y 2bj "Ah... eu não sou muito boa em escolher presentes."
    y 2bs "É comum namoradas darem fotos de si mesmas para os namorados?"
    "Geralmente não desse jeito, mas..."
    mc "Não faz a menor diferença."
    mc "Eu adorei..."
    mc "E eu te amo."
    show yuri 3bu zorder 2 at d11
    "A Yuri se aconchega ao meu lado e encosta a cabeça no meu ombro."
    "Fico olhando para ela."
    "Amor..."
    "Ainda é uma palavra estranha para mim."
    "Toda vez que a digo, sinto um arrepio."
    "Mas continuarei dizendo isso para a Yuri."
    "Porque ela é a garota por quem me apaixonei."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0




    scene bg bedroom
    with dissolve_scene_half
    play music t112

    "5 de janeiro."
    "Um dia extremamente importante."
    "Hoje é o aniversário da Yuri."
    "E preparei algo muito especial para hoje."
    "Olho para o relógio."
    "6:00 da manhã."
    "Acordei bem mais cedo só para deixar tudo pronto."
    "Hoje o dia vai ser perfeito, e até o sol da manhã parece concordar."

    scene bg living_room
    with wipeleft_scene

    "Antes de tudo, preciso garantir que a surpresa esteja certa."
    "Pego o celular e ligo para um número."
    "???" "\"Alô?\""
    mc "Ei, Kenji, pode me fazer um favor?"
    "Kenji é um antigo colega de escola."
    k "O que foi?"
    "Explico para o Kenji o favor que preciso que ele me faça."
    k "Sei não, cara. O que eu ganho com essa história?"
    mc "Que tal a gente quitar aquela vez que te paguei uma pizza?"
    k "Eu falei que ia te pagar aquele dinheiro, mano."
    mc "Cara, dá para fazer ou não?"
    k "Tá, eu faço. A gente precisa se ajudar, afinal."
    mc "É... er, valeu."
    "Desligo."
    "Não menciono para quem é o favor, até porque tenho quase certeza de que o Kenji não é lá muito fã de mulheres por algum motivo."
    "Enfim, com isso resolvido, hora de passar para a próxima fase."

    scene bg kitchen
    with wipeleft_scene

    "Quando estou quase terminando de preparar o café, a Yuri desce as escadas."
    show yuri 2bf zorder 2 at t11
    y "[player], o que é isso?"
    mc "Waffles."
    y 2bb "O cheiro está maravilhoso."
    "Tiro os waffles da frigideira e sirvo nos pratos."
    mc "Yuri."
    mc "Prontinho. Servida!"
    y 1ba "Obrigada."
    "A Yuri estende a mão para pegar o prato, mas eu me coloco na frente."
    mc "Sabe... em alguns países é tradição dar um beijo no cozinheiro."
    y 1bg "E que país seria esse?"
    mc "..."
    mc "Itália?"
    "A Yuri me dá um olhar desconfiado antes de soltar um sorriso."
    y 2bb "Muito bem, então."
    show yuri 2bw at face with dissolve
    pause 0.2
    show yuri 2bu zorder 2 at t11
    "Ela me dá um selinho rápido e pega o prato dela."
    y "Você parece bem mais animado esta manhã."
    mc "Claro! Hoje é um dia especial."
    y 3bj "Não é tão especial assim."
    "Imito o tom de voz dela."
    mc "Não é tãO eSpeCiaL AssIm."
    mc "Claro que é especial!"
    mc "E a gente vai comemorar."
    mc "O que você gosta de fazer no seu aniversário?"
    y 3bh "Normalmente... eu costumo passar sozinha..."
    mc "..."
    mc "......"
    "Nossa, que clima chato."
    mc "De qualquer forma..."
    mc "Eu tenho vários planos para nós hoje."
    y 3bf "E quais seriam esses planos?"
    "Balanço o indicador em sinal de negação."
    mc "Nããão... É surpresa!"
    "Enquanto conversávamos, a Yuri e eu terminamos nosso café."
    mc "Deixa que eu levo para você."
    "Pego os pratos e coloco na pia."
    y 3bt "[player]... você não pode fingir que nada aconteceu nos últimos dias."
    mc "..."
    "De onde veio esse assunto de repente?"
    mc "Como assim?"
    y "Você está agindo de forma tão alegre e animada..."
    y 3bv "É uma mudança de 180 graus comparado a como você esteve na última semana."
    "Desfaço minha fachada animada."
    mc "Desculpa."
    mc "Mas acredite em mim... eu não estou mais afundado naquilo."
    mc "Eu quero seguir em frente."
    mc "Quem fica preso ao passado nunca consegue andar para a frente."
    y 3bt "..."
    mc "Então, que tal sairmos e aproveitarmos o nosso dia?"
    y 2bv "..."
    y 2bs "Tudo bem."

    stop music fadeout 2.0
    scene bg downtown
    with wipeleft_scene
    play music t6

    "A Yuri e eu estamos caminhando pelo centro da cidade."
    show yuri 1ca zorder 2 at t11
    mc "Vejamos o primeiro item da nossa lista..."
    "Tiro um pedaço de papel do bolso."
    y 1cf "Posso dar uma olhada?"
    mc "Nada disso. Já disse que é surpresa."
    mc "Agora vamos ver..."
    "Protejo o papel para que a Yuri não consiga ler."
    "Não tem nada escrito."
    "Nunca escrevi meus planos nele."
    mc "Er... beleza, então."
    "Amasso o papel e coloco de volta no bolso."
    mc "É por ali!"

    scene bg downtown
    with wipeleft_scene

    mc "Pronto, chegamos."
    show yuri zorder 2 at t11
    y 3cf "Que lugar é este?"
    mc "É um slam de poesia!"
    y 3ch "Espero que não esteja contando que eu declame algo na frente de todos..."
    mc "Fica tranquila, viemos só para assistir e aproveitar."

    stop music fadeout 2.0
    scene bg poetry_club
    with wipeleft_scene
    play music t100

    show yuri 1ce zorder 2 at t11
    "Está escuro aqui dentro, com exceção de alguns holofotes focados em uma área ao fundo da sala."
    show yuri zorder 2 at d11
    "A Yuri se senta em uma mesa vaga."
    mc "Vou buscar algo pra gente beber."
    "A Yuri acena concordando enquanto caminho até o balcão."
    show yuri zorder 1 at thide
    hide yuri
    show bg poetry_club:
        subpixel True
        linear 2.0 xalign 1.0

    "Apoio os braços no balcão e aceno para a atendente."
    ba "O que vai ser?"
    mc "Pode me ver o cardápio?"
    "Ela me entrega o cardápio e se afasta."
    "Dou uma lida rápida nele."
    "Que raios é isso?"
    "Só tem comida vegana esquisita e bebida de hipster."
    "Em que tipo de lugar esquecido por Deus eu fui me meter?"
    "Chamo a atenção da bartender."
    mc "Essas opções do cardápio são meio estranhas."
    ba "É, aqui nós só servimos comida totalmente orgânica."
    ba "Nós não acreditamos no consumo de animais mortos e devastados para nutrir nossos corpos."
    ba "E todas as nossas bebidas são preparadas apenas com ingredientes 100%% orgânicos e importados direto da América do Sul."
    "Espio por cima do ombro dela e vejo uma caixa de abacates vinda do México."
    ba "Só usamos ingredientes encontrados na natureza, intocados pelas mãos tirânicas do homem."
    mc "..."
    "Ah, tá bom então."
    mc "Nesse caso, me vê só duas águas."
    ba "Tanto faz."
    "A bartender revira os olhos e serve a água com a maior má vontade do mundo."
    mc "Obrigado."
    ba "Uhum."
    show bg poetry_club:
        subpixel True
        linear 2.5 xalign 0.0

    "Volto para a nossa mesa."
    show yuri 3cg zorder 2 at t22
    mc "Aqui está."
    "Coloco os copos sobre a mesa."
    "A Yuri nem me nota."
    "Ela está completamente hipnotizada pelo poeta no palco."
    "Eu não diria que este é o meu lugar favorito no mundo, mas se a Yuri está gostando, fico feliz por ela."
    "Presto atenção no poeta no palco."
    "É um cara alto de óculos de armação grossa, jeans rasgado e cabelo ondulado."
    g "Eu fico ali."
    g "Perdido! Nos meus pensamentos."
    g "Uma borboleta observa."
    g "Observa. A mim!"
    g "Eu emergo! Do meu... casulo."
    g "E me uno... à borboleta."
    g "E eu voo!"
    g "Eu..."
    g "Voo."
    "Ele faz uma reverência e a plateia explode em estalos de dedos."
    "Eu não entendo de poesia, mas pelo visto falar truncado assim é o padrão nesse tipo de apresentação."
    "De repente, outro homem sobe ao palco."
    "Ele se inclina até o microfone."
    g "Senhoras e senhores, faremos um breve intervalo."
    "Ele se retira e o ambiente aos poucos se enche com o murmúrio das conversas."
    "Me inclino para perto da Yuri."
    show yuri zorder 2 at t11
    mc "Até que é bem legal, né?"
    show yuri 1ce
    "A Yuri olha para mim."
    y 1cb "É um pouco... extravagante."
    y "Me faz lembrar de quando mostramos nossos poemas um para o outro pela primeira vez."
    mc "Fico feliz que esteja gostando."
    y 3cj "Lembro-me de como eu ficava terrivelmente nervosa perto de você."
    mc "Ahaha, é verdade."
    mc "Fico muito feliz em ver você se soltando mais."
    y 3cm "Eu jamais imaginaria que minha vida tomaria este rumo..."
    "A Yuri parece imersa em suas lembranças."
    mc "Se importa se eu te fizer uma pergunta?"
    y 3cb "Pode perguntar."
    mc "O que exatamente fez você começar a escrever?"
    y 3ce "Hmm..."
    y 3cf "Essa é uma excelente pergunta."
    y "Eu não diria que um único fator isolado me conduziu à escrita."
    y "Mas, se eu tivesse que apontar a principal influência, diria que foi a minha mãe."
    y 1cb "Minha mãe era uma grande apreciadora da literatura."
    y "Ela adorava os clássicos de Shakespeare, em especial."
    y 1cj "Quando eu era criança, ela sempre lia para mim."
    y "E, sempre que ela viajava a trabalho, eu lia por conta própria."
    y 3cv "Sempre que eu fazia isso, sentia como se ela ainda estivesse ali ao meu lado, lendo comigo."
    y 3cj "Por volta dos onze anos, comecei a escrever minhas próprias histórias para mostrar a ela."
    y "Sempre que ela voltava de viagem, eu corria ao seu encontro."
    y 3cd "'Mamãe! Mamãe, olha!' era o que eu dizia a ela."
    y 1cb "'Escrevi uma história para você!'"
    y 1cs "Então ela preparava uma xícara de chá para cada uma de nós, e nos sentávamos no sofá enquanto eu lia o conto que havia preparado."
    y 1cu "Olhando para trás... minhas histórias nem eram tão boas assim..."
    y 1cs "Mas ainda assim significam muito para mim."
    mc "..."
    mc "Uau..."
    mc "Isso é muito fofo."
    y 3cj "É bom reviver essas lembranças de vez em quando..."
    y 3cb "Obrigada, [player]."
    mc "Pelo quê?"
    y "Porque você é a primeira pessoa a me proporcionar aquela mesma sensação acolhedora que eu sentia ao lado da minha mãe."
    show yuri 3cu
    "A Yuri volta a olhar para o palco."
    "Meu coração se aquece ao perceber que ela me coloca em um lugar tão especial de sua vida."
    "E ouvir sobre essas lembranças me dá ainda mais vontade de protegê-la."
    "Volto a prestar atenção no palco."
    "Parece que estão preparando a entrada da próxima atração."
    "Espio perto da lateral do palco para ver quem vai se apresentar."
    "Vejo uma garota com olhos verde-esmeralda e um grande laço branco no cabelo."
    mc "Droga."
    mc "Er... Yuri?"
    y 3cf "Hum?"
    mc "Vamos sair daqui. A gente ainda tem outros lugares pra ir."
    y 1cf "Mas acabamos de chegar... E quanto à próxima apresentação?"
    mc "Não se preocupe com isso."
    "Seguro a mão dela e saímos apressados do clube."

    stop music fadeout 2.0
    scene bg downtown
    with wipeleft_scene

    mc "Certo. Vamos em frente."

    scene bg living_room
    with wipeleft_scene

    "Passamos algumas horas passeando pelo centro antes de voltar para minha casa."
    "A Yuri está se arrumando para o nosso próximo destino."
    "Vou levá-la para jantar num restaurante sofisticado."
    show yuri 1ca zorder 2 at t11
    "A Yuri desce as escadas."
    show yuri 3ca zorder 2 at t11
    mc "Uau..."
    mc "Você está maravilhosa."
    y 3cs "É a mesma roupa que eu estava usando antes."
    mc "Eu sei."
    mc "Você fica linda de qualquer jeito."
    show yuri 4ce
    "A Yuri desvia o olhar, tímida."
    mc "Bom..."
    mc "Vamos?"
    "Estendo a mão para a Yuri."
    y 3cs "Vamos."
    "Ela toca sua mão delicada na minha e saímos."

    stop music fadeout 2.0
    scene bg restaurant
    with wipeleft_scene
    play music t117

    show yuri 3ce zorder 2 at t11
    "Nós nos acomodamos na mesa."
    y 3cf "[player]."
    y "Que lugar lindo."
    "Olhando em volta para todas essas pessoas ricas e elegantes, me sinto totalmente fora de lugar."
    "Será que o Dr. Lankton janta aqui?"
    y 3co "Eu devo estar parecendo deslocada..."
    mc "Como assim?"
    y "Todos estão vestindo trajes tão finos, enquanto eu estou com roupas comuns."
    y 3cn "Estamos chamando atenção por minha causa, não é?"
    "Isso parece estar incomodando ela de verdade."
    "Digo, eu nem estou me importando com isso."
    mc "Yuri, escuta."
    mc "Não é nada disso."
    mc "Ninguém está te encarando."
    mc "E, se estiverem olhando, garanto que é por estarem impressionados com o quão bonita você é."
    y 1cs "Você só pode estar brincando..."
    mc "Pior que não, estou falando sério."
    y 1cb "Obrigada, [player]."
    show yuri 1ca
    "O garçom se aproxima e nos entrega os cardápios."
    q "Boa noite. Como estão?"
    mc "Tudo ótimo."
    q "Excelente! Gostariam de pedir algo para beber?"
    mc "Pra mim, só uma água mesmo."
    "Ele anota no bloco e se vira para a Yuri."
    q "E para a senhorita?"
    y 1cf "Poderia me trazer um Cabernet, por favor?"
    "Levo um susto e ergo as sobrancelhas."
    "O garçom hesita por um instante, mas logo anota o pedido."
    "A Yuri tem uma presença refinada e madura, parecendo mais velha do que é, mas ainda me impressiona ele não ter pedido a identidade dela."
    q "Desejam mais alguma coisa?"
    mc "É, por enquanto sim."
    "Ele se retira."
    mc "Vinho?"
    y 3cj "Só um pouco..."
    y 3cf "Se você não se importar, claro."
    mc "Olha, o mundo é todo seu, Yuri."
    mc "Eu só estou de passagem."
    y 1cc "Uhuhu."
    "Ver esse riso tímido dela faz cada centavo desta conta valer a pena."
    mc "Só não vai ficar altinha, viu?"
    mc "Ainda temos outros lugares para ir hoje."
    y 1cb "Não vou, prometo."
    show yuri 1ca
    "Abrimos os cardápios."
    "Quase tenho um ataque cardíaco."
    "Os preços são um absurdo."
    "Faço um esforço enorme para manter a cara de paisagem diante da Yuri."
    y 3ct "[player]... estes preços estão muito altos."
    y "Eu posso ajudar a pagar a conta..."
    mc "Não esquenta com isso, Yuri."
    mc "Hoje você não precisa se preocupar com nada disso."
    y 3cs "Obrigada."
    "O garçom retorna trazendo as bebidas."
    q "Já decidiram os pratos?"
    "Ele segura a caneta e dá breves toques no bloco."
    y 3cf "Poderia me trazer o salmão defumado, por favor?"
    show yuri 3ca
    q "Excelente escolha."
    "E bem cara."
    "Ele se vira para mim."
    q "E para o senhor?"
    "Caramba, tudo aqui é uma fortuna."
    mc "Eu vou querer o fettuccine alfredo."
    "Eu adoro massa, além de ser uma das opções menos dolorosas do cardápio."
    q "Deseja com frango ou prefere trocar por camarões por um pequeno adicional?"
    "Por quem ele me tomou, o Bill Gates?"
    mc "Não, obrigado. Pode ser assim mesmo."
    q "Com certeza."
    "Ele recolhe os cardápios e se retira."
    "Espero que a Yuri não perceba meu desespero interno para pagar essa conta."
    "Mas no fim das contas, a culpa é minha por ter escolhido este lugar."

    scene bg restaurant
    with wipeleft_scene

    show yuri 1ca zorder 2 at t11
    "O garçom retorna com os nossos pratos."
    q "Bom apetite."
    mc "Você--{nw}"
    "Engulo a seco para não mandar um \"você também\" enquanto ele se afasta."
    "Começo a comer."
    "A massa está espetacular."
    "A textura do macarrão é extremamente macia e combina perfeitamente com o molho."
    "A combinação resulta em um sabor incrivelmente marcante."
    "Dá para ver as marcas da grelha no frango sob o molho branco."
    "O ponto está perfeito, o que deixa a refeição ainda melhor."
    "Yuri começa a provar o prato dela também."
    "Pela expressão em seu rosto, a refeição dela está tão apetitosa quanto a minha."
    "Sinto o aroma apetitoso do salmão de onde estou sentado."
    "O cheiro do prato me faz sentir em um resort numa ilha privativa."
    y 1cb "Você também sente uma certa nostalgia neste ambiente?"
    show yuri 1ce
    "Olho ao redor, pensativo."
    "Quando eu era criança, meus pais não tinham muito dinheiro, então ir a lugares assim era raríssimo."
    mc "Para ser sincero, não."
    mc "Minha família e eu sempre comíamos em casa."
    mc "Raramente saíamos para jantar, muito menos num lugar sofisticado como este."
    y 1cj "Quando eu era pequena, minha mãe e eu costumávamos frequentar restaurantes como este."
    y 1cj "Ela apreciava muito um bom vinho."
    mc "Ah, então foi daí que você herdou esse gosto?"
    y 3cd "Ufufu, talvez..."
    "Um sorriso espontâneo surge no meu rosto."
    "O riso da Yuri é tão contagiante."
    y 3cu "Acho que até mesmo esta música traz lembranças à tona..."
    y 3ct "E estar aqui acompanhada de alguém tão especial para mim... torna tudo ainda melhor."
    "Sinto minhas bochechas esquentando, ficando da cor do salmão no prato da Yuri."
    y 1cf "Você não guarda nenhuma memória afetuosa com seus pais?"
    mc "Hmmm..."
    "Lembranças afetuosas..."
    "Sem perceber, me pego coçando o queixo."
    mc "Tem uma coisa de que me lembro."
    "Começo a rir sozinho ao me recordar da cena."
    y 1ce "Sério?"
    mc "Certa vez, quando minha mãe estava preparando algo na cozinha, cheia de ingredientes e temperos espalhados pelo balcão..."
    mc "Eu, com nove anos e uma curiosidade sem fim, só ficava no caminho atrapalhando."
    mc "Até que minha mãe perdeu a paciência e precisou inventar um jeito de me tirar dali."
    mc "Ela sempre foi uma mulher muito engenhosa."
    mc "Apontou para um frasco e pediu: {i}'Querido, pega aquilo ali para a mamãe?'{/i} "
    mc "Peguei o frasquinho marrom e, de repente, aquele aroma doce tomou conta do ar."
    mc "O cheiro lembrava o de uma padaria bem cedo num domingo de manhã."
    mc "Ela olhou para mim e perguntou se eu tinha gostado do cheiro."
    mc "Acenei a cabeça com o maior entusiasmo."
    mc "Com um sorrisinho sádico, ela me encarou e mandou: {i}'Por que não dá um gole?'{/i} "
    mc "Ingênuo como todo garoto de nove anos, encostrei o frasco nos lábios, virei a cabeça para trás e dei um golão do líquido."
    y 1cf "E o que aconteceu?"
    mc "O desfecho foi traumático."
    mc "Assim que aquilo tocou a minha língua, parecia que eu tinha tomado um gole de perfume puro."
    mc "Guspi tudo no chão no mesmo instante, quase vomitando."
    mc "Ou talvez eu tenha vomitado de fato, não me lembro bem."
    mc "Só sei que minha boca ficou com gosto de borracha queimada e meu hálito cheirando a essência."
    y 1cd "Uhuhu!"
    y 1cj "Perdoe-me... É que a situação foi terrivelmente engraçada."
    mc "Minha mãe achou a mesma coisa."
    mc "Descobri depois que o frasco era essência pura de baunilha."
    mc "E o motivo do gosto de perfume é que a essência contém quase 40%% de álcool."
    y 1cs "Deve ter sido uma experiência horrível..."
    mc "E foi..."
    mc "Mas, olhando para trás, até que é uma memória carinhosa de como a minha família era..."
    show yuri 1cu zorder 2 at d11
    "Yuri se aproxima e repousa suavemente a mão sobre a minha."
    "Sua pele continua quente e macia como sempre."
    "Fico imaginando que tipo de creme para as mãos ela costuma usar."
    y 1cb "Que tal um brinde?"
    mc "Hum, claro."
    "Yuri ergue a taça de vinho e eu acompanho com meu copo d'água."
    y 1cs "Àqueles que acolhemos em nossos braços."
    y "Àqueles que guardamos no coração."
    y "E àquele que escolhi para caminhar ao meu lado."
    y "Juntos... até que a morte nos separe."
    show yuri 1cc
    "Foi um brinde curiosamente poético, mas nem me atenho a isso enquanto vejo a taça de vinho da Yuri tocando a minha."
    play sound clink
    "As nossas taças se chocam suavemente."

    scene bg restaurant
    with wipeleft_scene

    show yuri 3ca zorder 2 at t11
    "Com o apetite satisfeito, afasto o prato e aceno para o garçom."
    "Ele me traz a conta."
    mc "Certo, vejamos..."
    "Passo os olhos pelo valor."
    "-!"
    "Se eu estivesse conectado a um eletrocardiograma, a linha teria disparado."
    y 3ct "Está tudo bem?"
    mc "Tudo ótimo."
    mc "O quê? Acha que uma continha de nada vai me assustar?"
    "Entregu meu cartão ao garçom."
    y "Tem certeza de que não quer que eu..."
    "Faço um gesto suave com a mão para que ela não se preocupe."
    mc "Tranquilo."
    mc "É só dinheiro."
    mc "Já o seu sorriso..."
    mc "Esse não tem preço."
    y 3cs "..."
    y "Você realmente sabe como tratar uma dama, [player]."
    mc "Apenas cumprindo meu papel de namorado."
    "O garçom me devolve o cartão."
    mc "Além do mais, você já sabe de onde vem o meu dinheiro."
    "O garçom me lança um olhar meio desconfiado."
    "Perfeito, agora ele deve achar que sou algum tipo de criminoso."
    q "Desejam algo mais?"
    mc "Não, estava tudo excelente."
    q "Tenham uma excelente noite."
    "Ele se retira."
    mc "Noite?"
    "Olho para o meu pulso."
    mc "..."
    mc "Esqueci que não estou usando relógio."
    "Pego o celular."
    "O sol já vai se pôr."
    mc "Certo."
    "Bato palmas duas vezes."
    mc "Próximo destino."
    "Deixo a gorjeta sobre a mesa e nos retiramos."

    stop music fadeout 2.0
    scene bg park
    with wipeleft_scene
    play music t109

    "Depois do almoço, decidimos dar uma volta pelo parque."
    "É uma tarde agradável, perfeita para a minha última surpresa."
    show yuri zorder 2 at t11
    y 3cf "[player], para onde nós estamos indo?"
    mc "De volta ao nosso lugar especial."
    "O rosto da Yuri se ilumina na hora."
    y 3cb "Eu gosto muito daquele lugar."
    mc "Eu sei."
    mc "Acho que vai ser um lugar perfeito para ver o pôr do sol."
    y "Isso seria maravilhoso."

    scene bg lake_afternoon
    with wipeleft_scene

    "E aqui estamos nós, de volta à clareira."
    "Espero que o Kenji tenha feito o favor que pedi a ele."
    y "Isso é de tirar o fôlego..."
    "Yuri está um pouco mais à frente, já encantada com a paisagem."
    "Aproveito e me esgueiro por trás de alguns arbustos."
    "Foi aqui que o Kenji deixou a surpresa."
    "Volto para perto da Yuri."
    show yuri 1ch zorder 2 at t11
    mc "Yuri?"
    y 1cf "Sim...?"
    "Ela se vira e paralisa."
    "A boca dela se abre, em choque."
    "Ela não consegue dizer uma só palavra."
    "Nas minhas mãos, seguro uma pequena muda de cerejeira."
    "Tive que mexer uns pausinhos para conseguir, mas ver a reação no rosto da Yuri me mostra que valeu cada segundo."
    mc "Não dá para comemorar um aniversário sem presente."
    "Abaixo a mudinha devagar até o chão."
    y 1cv "C-Como você..."
    y "Eu... Eu..."
    mc "Eu tenho meus contatos."
    "Ela não tira os olhos da pequena sakura."
    y 1ct "Eu nem sei o que dizer..."
    mc "Segura esse pensamento um instante."
    show yuri zorder 1 at thide
    hide yuri
    "Corro de volta para o meio dos arbustos."
    "Encontro duas pás caídas no chão."
    "Pego as duas e volto para perto da Yuri e da mudinha."
    show yuri 3cg zorder 2 at t11
    mc "Gostaria de plantá-la comigo?"
    y 3cf "..."
    "Yuri continua ali, boquiaberta, olhando chocada."
    mc "Ah, você provavelmente não vai querer sujar sua roupa..."
    show yuri 1ca zorder 2 at t11
    "Yuri pega uma das pás."
    "Por um segundo, ela me olha fundo nos olhos antes de puxar a pá da minha mão."
    y 1cb "Eu adoraria."

    scene bg lake_night
    with dissolve_scene_full

    "Acabamos perdendo o pôr do sol, mas nossa árvore está devidamente plantada."
    "Damos um passo para trás para admirar o resultado."
    "Quer dizer, eu fiz a maior parte do esforço pesado, mas é claro que não vou falar nada para a Yuri."
    show yuri 3cs zorder 2 at t43
    mc "Prontinho."
    y 3ct "Eu nem sei o que dizer, [player]."
    y "Você realmente se superou..."
    y "Este é, sem sombra de dúvidas, o dia mais feliz da minha vida."
    y 3cs "E é tudo graças a você."
    mc "Ah, que isso..."
    mc "Se eu pudesse, te daria o mundo inteiro."
    mc "Mas como não posso, acho que teremos que nos contentar com uma árvore."
    show yuri 3cc
    "Nós dois rimos baixinho."
    "Aquele tipo de risada que aquece o coração."
    show yuri 3ca
    "Yuri observa a cerejeira com carinho."
    mc "Será que devíamos dar um nome para ela?"
    y 3cf "Um nome?"
    mc "Bom, nós a plantamos juntos."
    mc "De certo modo, é como se ela fosse nossa filhinha."
    mc "Vamos cuidar dela e ver ela crescer."
    y 3cg "Hmmmm."
    y 3ch "Eu não sou muito boa em inventar nomes..."
    mc "Que tal..."
    jump name_tree

label name_tree:

    $ name = ''
    $ renpy.call_screen("name_input", "Por favor, digite um nome para a sua árvore.", ok_action=Jump("finish_tree_name"), output_var="name")


label finish_tree_name:
    $ renpy.hide_screen("name_input")

    if (not name):
        jump name_tree

    $ name = name.strip()

    jump after_name_tree


label after_name_tree:

    mc "Que tal... [name]?"
    y 1cs "Eu adorei esse nome."
    mc "Então está decidido, esse é o nome dela."
    "Ficamos ali parados por um tempo, simplesmente aproveitando a companhia e o silêncio um do outro."
    "Não é um silêncio desconfortável. Na verdade, é extremamente reconfortante."
    "Apenas eu e a Yuri, existindo juntos naquele momento."
    "Mesmo sob um céu tomado de estrelas, prefiro encarar o brilho dos olhos dela."
    "Uma brisa gelada sopra, lembrando o quão tarde já ficou."
    mc "Pronta para ir?"
    y 3ct "Para falar a verdade, não... Mas sei que é melhor voltarmos antes que fique ainda mais tarde."
    "Entrelaço meus dedos nos dela e começamos a caminhar de volta para casa."

    stop music fadeout 2.0
    scene bg bedroom_night
    with wipeleft_scene
    play music t103

    "Depois desse dia longo, tomo um banho e me deito na cama."
    "Me jogo no colchão."
    mc "Ahhh..."
    "Que dia inacreditável."
    "Escuto o barulho da água no banheiro de hóspedes cessar."
    "Repasso tudo o que aconteceu hoje na minha cabeça."
    "Não poderia ter sido mais perfeito."
    "É uma pena que as aulas voltem em questão de dias."
    "Pego meu calendário."
    "A próxima sexta-feira marca o Festival de Inverno."
    "A escola costuma dar as boas-vindas aos alunos depois do recesso com esse festival."
    "É uma maneira de suavizar a volta à rotina escolar."
    "Mas, mais importante do que isso, é a oportunidade perfeita para os clubes recrutarem novos membros para o próximo semestre."
    mc "Clubes..."
    "Me vem à mente o clube que deu início a tudo isso."
    "A Monika e o Clube de Literatura."
    "Antes que eu continue me perdendo em pensamentos, a porta do meu quarto se abre devagar."
    show yuri 1bb zorder 2 at t11
    y "Olá, [player]."
    "É a Yuri."
    y 2bs "Obrigada por hoje."
    show yuri 2bu
    mc "Não precisa agradecer."
    "Ainda estou deitado de costas, então acabo falando olhando para o teto."
    show yuri zorder 2 at s11
    "Yuri se senta na beirada da cama."
    y 3bj "Este dia foi verdadeiramente especial..."
    mc "Fico feliz."
    mc "Ah! Quase esqueci, tem mais uma coisa."
    y 3bf "Hm?"
    "Me levanto e abro a gaveta da cômoda."
    "Tiro uma folha de papel de lá de dentro."
    mc "Eu escrevi isso ontem à noite."
    mc "É, bem... um tipo de agradecimento."
    "Entrego o papel para a Yuri."
    "Logo em seguida, me deito novamente."
    "Ela me olha surpresa antes de voltar a atenção para o papel."
    call showpoem (poem_mc4) from _call_showpoem_6
    stop music fadeout 2.0
    play music t103
    show yuri 2bh
    "Acompanho o movimento dos olhos dela indo de um lado ao outro, devorando cada verso."
    "Ela finalmente para, mas continua com o olhar fixo na folha."
    y 2bv "Isso é..."
    y 2bt "É isso o que você realmente sente?"
    "Continuo encarando o teto enquanto falo."
    mc "Eu me dei conta de uma coisa, Yuri."
    mc "A minha vida inteira eu passei fugindo dos meus problemas."
    mc "Fingia que eles não existiam, engolindo tudo sozinho."
    mc "E isso estava me destruindo por dentro, aos poucos."
    mc "Eu estava completamente perdido, sem conseguir enxergar uma luz na escuridão onde me enfiei."
    mc "..."
    "Giro a cabeça e olho diretamente nos olhos tom de lavanda dela."
    mc "Mas você foi a minha luz."
    mc "Você foi a luz que me tirou dali."
    mc "Você trouxe cor de volta depois que o mundo tinha ficado todo cinza."
    mc "Eu não sei direito como explicar..."
    mc "Talvez seja amor..."
    mc "Sendo bem sincero, eu nem sei direito o que essa palavra significa."
    y "..."
    mc "Mas é exatamente assim que me sinto."
    mc "Eu quero estar com você, Yuri."
    mc "Quero passar cada segundo do tempo que me resta neste mundo ao seu lado."
    mc "Não consigo me imaginar com mais ninguém."
    mc "Não importa o quanto vá durar, seja muito ou pouco tempo."
    mc "Mesmo que eu morresse amanhã, morreria feliz só por ter conhecido você."
    mc "Porque você é, sem sombra de dúvidas, a melhor coisa que já me aconteceu."
    mc "Então... obrigado."
    mc "Obrigado por ser exatamente quem você é."
    y "..."
    mc "E... bom,"
    mc "É isso."
    y "..."
    "Ela me olha como se visse alguém extraordinário diante de si."
    "Seus olhos brilham na penumbra do meu quarto."
    "Ela continua me encarando, sem palavras."
    "Fica um silêncio meio embaraçoso, mas eu não ouso quebrá-lo."
    "Apenas sustento meu olhar no dela."
    "O tempo parece congelar."
    "É como se o meu quarto se tornasse uma cápsula isolada flutuando no espaço."
    "Apenas eu e a Yuri ali dentro, sem mais ninguém no mundo."
    "Yuri se debruça sobre mim."

    scene black
    with dissolve_scene_full

    show yuri zorder 1 at thide
    hide yuri
    show y_cg9-a at cgfade
    $ persistent.cg_viewed[5] = True

    "Espera... o que está acontecendo?"
    y "[player]."
    y "Você não faz ideia do quanto essas palavras significam para mim..."
    mc "Bom, é só... o que eu sinto de verdade."
    "Yuri paira sobre mim com um olhar intenso e sedutor."
    "Nossas respirações estão pesadas."
    "Olho para ela buscando entender o que está prestes a acontecer."
    y "Eu quero fazer isso."
    mc "{i}*engole em seco*{/i}"
    mc "Tudo bem."
    "Yuri se inclina e seus lábios se selam aos meus."
    mc "Eu nunca fiz isso antes..."
    "Aquele mesmo frio na barriga de quando conheci a Yuri renasce de uma vez."
    "Nós dois estamos nervosos, hesitantes sem saber direito o que fazer."
    "Sinto meu coração prestes a sair pelo peito."
    "Yuri sussurra suavemente."
    show y_cg9-b at cgfade
    $ persistent.cg_viewed[6] = True
    y "E-Eu também não..."


    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0






    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

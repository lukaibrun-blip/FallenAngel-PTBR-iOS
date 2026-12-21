

label chapter3:

    scene bg class_day
    with dissolve_scene_half
    play music t3

    "Bom, as aulas já acabaram."
    "Hora de ir pro Clube de Literatura."
    "Tinha uma tensão estranha no ar ontem."
    "Quero falar com a Yuri pra esclarecer as coisas."
    "Não me importa se a Monika mandou eu ficar longe dela."
    "É óbvio que tem algo incomodando ela, e eu vou descobrir o que é."

    scene bg corridor
    with wipeleft_scene

    "Chego em frente à porta."
    "Antes de abrir, consigo ouvir gritos abafados do outro lado."
    mc "Mas que..."
    "Abro a porta às pressas."

    stop music fadeout 2.0
    scene bg club_day
    with wipeleft_scene
    play music t104

    show monika 2h zorder 2 at t22
    show yuri 3n zorder 2 at f21
    y "Monika, me perdoe por ter desrespeitado você--"
    show yuri zorder 2 at t21
    show monika zorder 3 at f22
    m "Eu não quero as suas desculpas."
    m 2h "Desde que você entrou neste clube, só tem sido tóxica."
    m "Você senta na sua carteira com a cara num livro e não se dá ao trabalho de falar com ninguém."
    m "Você só se isola e ocupa espaço."
    m "Você sabe que existe um lugar chamado biblioteca, né, Yuri?"
    m "Então, se vem aqui só pra ler e ficar no seu canto, pode fazer isso lá."
    m "O que me diz disso, Yuri?"
    show monika zorder 2 at t22
    show yuri zorder 3 at f21
    y 2o "Eu..."
    y "E-Eu..."
    show yuri 2w
    "Yuri solta um suspiro tenso."
    y 2y4 "Eu acho que você é uma completa vadia!"
    show monika 1d
    y "Você não tem o direito de me tratar assim!"
    y 1y7 "Você acha que sabe de tudo, mas quer saber de uma coisa, Monika?"
    y "Você não passa de uma vadia burra!"
    y "Acha que só porque é popular pode passar por cima dos outros?"
    y "Pois pense de novo!"
    y 1y3 "Porque quando eu acabar com você, nem os seus pais vão reconhecer essa sua cara destruída--{nw}"
    show yuri zorder 2 at t21
    show monika zorder 3 at f22
    m "É, vai em frente, Yuri."
    m "Mostra pra todo mundo quem você é de verdade."
    m "Mostra pro {i}[player]{/i} quem você é de verdade."
    show yuri at h21
    show yuri 3y2
    "Yuri olha ao redor e percebe que eu estava na sala o tempo todo."
    show yuri zorder 3 at f21
    y 3p "[player], espera! Não é o que você está pensando!"
    y "Eu não sou assim de verdade!"
    y "Eu só... Eu--"
    "Os olhos da Yuri correm pela sala em desespero."
    show yuri zorder 2 at t21
    show monika zorder 3 at f22
    m 5b "Tenho uma sugestão pra você, Yuri."
    m "Por que você não se mata de uma vez?"
    stop music fadeout 2.0
    m 5a "Seria ótimo pra sua saúde mental."
    show monika zorder 2 at t22
    y 4f "..."
    show yuri at lhide
    hide yuri
    "Mais uma vez, a Yuri sai correndo da sala com os olhos cheios de lágrimas."
    show monika zorder 2 at t11
    mc "Monika, que diabo deu em você?!"
    m 5b "E você vai me culpar?"
    mc "Por que você disse uma coisa dessas?!"
    m "Agora você vê quem a Yuri é de verdade."
    "Eu não consigo nem acreditar nisso."
    "A Monika fez de tudo só para expor o pior lado de alguém."
    mc "Você é uma nojenta."
    "Eu me viro e vejo que a Sayori também está ali, mas está sentada numa cadeira, tapando os ouvidos com força."
    mc "Eu preciso achar a Yuri."
    m 1d "Eu não faria isso, [player]."
    m "Você pode não gostar do que vai encontrar."
    mc "Vá para o inferno, Monika!"
    "Saio correndo da sala sem dizer mais nada."

    scene bg corridor
    with wipeleft_scene
    stop music fadeout 2.0

    "Agora, preciso achar a Yuri."
    "Corro pelo corredor, olhando pelas salas de aula vazias pra tentar encontrá-la."

    scene bg staircase
    with wipeleft_scene

    "Vou até o fim do corredor, perto da escada."
    "Consigo ouvir soluços abafados vindo do andar de cima."
    mc "Só pode ser a Yuri."
    "Subo a escada correndo o mais rápido que posso."
    mc "Yuri--"

    show y_cg5 at cgfade
    show yuri_sitting
    with dissolve_scene_full
    show y_cg2_dust1
    show y_cg2_dust2
    show y_cg2_dust3
    show y_cg2_dust4
    play music t10
    $ persistent.cg_viewed[0] = True

    "Ma... Mas que diabos...?"
    y "--!"
    mc "Yuri..."
    "O que eu vejo embrulha o meu estômago."
    mc "Meu Deus..."
    y "[player]!"
    y "Você... você não devia me ver assim..."
    "Meu cérebro entra em parafuso tentando entender o que está diante de mim."
    "Minha mente se esvazia e meu corpo simplesmente age."
    "Começo a andar na direção dela."
    y "Não!"
    y "Fique longe de mim!"
    y "Eu sou uma aberração..."
    mc "Yuri, por favor..."
    mc "Deixa eu te ajudar."
    mc "Esses cortes parecem profundos, deixa eu ver se a enfermeira ainda tá aí."
    y "Não... por favor, não."
    y "Eu não mereço ajuda."
    "Dou mais um passo em direção à Yuri."
    mc "Yuri, eu só quero ter certeza de que você tá bem."
    y "Você me viu..."
    y "Você me viu agir de uma forma tão descontrolada..."
    "Lá no clube, a Yuri perdeu totalmente a cabeça."
    "Mas qualquer um perderia numa situação daquelas."
    y "Eu tenho tantas emoções reprimidas dentro de mim..."
    y "Eu estava conseguindo guardar tudo tão bem, mas... simplesmente transbordou."
    "Dou mais um passo na direção dela."
    hide yuri_sitting
    with dissolve
    show yuri_standing
    with dissolve
    $ persistent.cg_viewed[1] = True

    y "Eu disse pra ficar longe!"
    "Ela continua recuando para longe de mim."
    "Eu não sei o que fazer."
    "Ela tá se trancando numa jaula, e tudo o que eu quero é tirá-la de lá."
    mc "Por que, Yuri...?"
    "Lágrimas escorrem pelo rosto dela."
    "Rastros de sangue mancham o chão."
    y "Eu não consigo evitar..."
    y "Eu não consigo lutar contra esses impulsos..."
    y "Eu não consigo controlar a dor que sinto por dentro..."
    y "Eu não consigo deixar as pessoas me aceitarem pelo que sou..."
    y "Nem eu consigo me aceitar pelo que sou..."
    y "Porque o que eu sou..."
    y "...é um monstro."
    "Dou mais alguns passos e estendo a mão pra ela."
    y "Para com isso!"
    y "Você não entende que eu não quero ajuda?!"
    y "SÓ ME DEIXA EM PAZ!"
    hide yuri_standing
    with dissolve
    "Yuri se vira e foge de mim."
    mc "Espera!"

    scene corridor
    with wipeleft_scene

    "Eu vou atrás dela, mas não adianta."
    "Ela é rápida demais e eu a perco de vista."
    "Caio de joelhos e abaixo a cabeça, tomado pela culpa."
    "Isso esteve acontecendo esse tempo todo..."
    "Eu devia ter percebido..."
    "Eu tenho que encontrar ela."
    "Apoiando as mãos no chão, me levanto com esforço."
    "Volto a correr pelos corredores."
    "Ao dobrar o corredor, esbarro numa figurinha rosa perto das máquinas de vendas."
    with vpunch
    stop music fadeout 2.0
    mc "Oof."
    show natsuki 1v zorder 2 at t11
    play music t6
    n "Uuh."
    mc "Ah, Natsuki! Me desculpa, mesmo."
    n 4f "Olha por onde anda!"
    n "Se tivesse correndo um pouco mais rápido, teria me jogado no chão!"
    mc "Desculpa, eu..."
    "Reparo que ela tem algumas moedas na mão."
    mc "Natsuki, por que você tá com esse monte de--"
    n 1g "Cala a boca!"
    n 1h "Não é da sua conta!"
    mc "Tá legal, desculpa. Não precisa ficar na defensiva assim, caramba."
    n 1s "*suspiro*"
    n 1m "Tá, desculpa."
    n "É que meu pai não tá muito bem de grana, então qualquer dinheirinho, por menor que seja, já ajuda."
    mc "Ah..."
    "Nossa, agora me sinto mal."
    mc "Eu... Eu fico--"
    n 4w "Ugh, esquece o que eu disse."
    n 4c "Por que você tá aqui? Não era pra estar no clube?"
    mc "É, eu tava... mas é uma longa história."
    mc "De qualquer forma, preciso achar a Yuri."
    n 2t "Por quê? Tá perseguindo ela, é?"
    "Será que eu dou tanto assim a impressão de ser um perseguidor?"
    mc "Natsuki, é sério. Preciso saber onde ela tá."
    n 1n "Bom..."
    n "Acho que posso ajudar."
    mc "Sério?! Como?"
    n "Ela mora na mesma rua que eu."
    mc "Você pode me levar lá?"
    n 5y "Até parece que vou te ajudar a perseguir a menina."
    "Bato a mão na testa."
    mc "Natsuki, é sério mesmo. Preciso achar ela pra segurança dela."
    n 1q "Ah..."
    n "Tá bom. Já que você tá falando assim, eu ajudo."
    n 1h "Mas se eu souber que você fez alguma coisa com ela--"
    mc "Tá, tá. A gente pode ir agora?"
    show natsuki zorder 1 at thide
    hide natsuki
    "A Natsuki me guia para fora da escola."
    "O que foi aquilo que ela falou sobre a situação da casa dela?"
    "É difícil de acreditar que o pai dela passa por tanta necessidade a ponto de ela ter que catar moedas nas máquinas de venda."
    "O jeito que ela tentou desconversar me faz pensar que tem algo a mais aí."
    "Não posso me distrair com isso agora. A Yuri precisa da minha ajuda."

    stop music fadeout 2.0
    scene bg yuri_house
    with wipeleft_scene
    play music t6

    show natsuki zorder 2 at t11
    show natsuki 1h
    "Natsuki para e aponta para uma casa."
    n "É ali."
    mc "Valeu, Natsuki."
    n 4q "Tanto faz... só não comenta nada com ninguém sobre hoje, tá?"
    show natsuki zorder 1 at thide
    hide natsuki
    "Ela se vira e logo desaparece de vista."
    "Sigo em direção à porta da frente."
    mc "Lá vou eu..."
    "Aperto a campainha."
    play sound doorbell
    "....."
    "Sem resposta."
    "Bato forte na porta."
    mc "Yuri?! Sou eu, o [player]."
    mc "Eu só quero conversar com você."
    "Olho para cima, na direção de uma das janelas do segundo andar."
    "Lá dentro, vejo o rastro do cabelo roxo espiando por trás das cortinas. No mesmo instante, ela puxa o pano pra fechar."
    mc "Bom, com certeza é a casa certa..."
    "Como posso convencer a Yuri a me deixar entrar?"
    mc "Já sei!"
    "Bato na porta mais uma vez."
    mc "Yuri, eu trouxe o nosso livro!"
    mc "Já que saímos mais cedo do clube hoje, pensei que a gente podia ler em outro lugar."
    "Em menos de trinta segundos, ouço o som da fechadura girando."
    mc "Nem acredito que isso funcionou."
    "Yuri abre a porta devagar, só o suficiente para falar pela fresta, mas sem me deixar ver lá dentro."
    y "[player]?"
    y "V-Você não deveria ter vindo aqui..."
    mc "Eu sei, mas fiquei preocupado demais pra não vir."
    mc "Yuri, posso entrar, por favor?"
    y "N... Não."
    y "Você deveria ir embora..."
    "Yuri começa a fechar a porta, mas enfio a mão na fresta."
    mc "Desculpa, Yuri, mas eu vou entrar, quer você queira ou não."
    "A essa altura, isso com certeza é invasão de domicílio, mas nem me importo."
    "Se a Yuri se machucar e eu não fizer nada, nunca vou me perdoar."
    "Consigo sentir a Yuri recuando pra longe da porta."
    mc "Obrigado..."

    stop music fadeout 2.0
    scene bg yuri_house_interior
    with wipeleft_scene
    play music t9
    show yuri 4g zorder 2 at t11

    "Assim que entro na casa, a Yuri fica de pé na minha frente."
    "Se eu não soubesse de nada, acharia que ela ficou trancada aqui há semanas."
    "Estando tão perto, agora vejo os braços dela com clareza."
    "Ou melhor, o que sobrou dos braços dela."
    "Dá pra ver que alguns desses cortes são recentes, feitos há pouco tempo."
    "Se eu não tivesse vindo, sei lá o que teria acontecido."
    mc "Yuri..."
    y "Me perdoe... por ter que me ver assim."
    y "Eu não me sinto muito confortável em mostrar este meu lado."
    mc "Então não vou te obrigar a nada."
    "Tiro o livro da minha mochila."
    "{i}Isolamento Infinito.{/i}"
    mc "Que tal a gente só sentar e ler?"
    "Nos dois únicos dias que passei com a Yuri, a gente já leu mais ou menos um terço do livro."
    y 3x "Tudo bem..."
    "Pela primeira vez, a Yuri tira os olhos do chão e olha pra mim."
    mc "Tem problema se a gente sentar no sofá?"
    y "S-Sim, tudo bem."
    y "...[player], você se importa se eu for me limpar rapidinho?"
    mc "Claro, Yuri, sem pressa."
    y 4g "O-Obrigada."
    show yuri zorder 1 at thide
    hide yuri
    "Dizendo isso, ela se vira e sobe a escada correndo."
    mc "Em que furada eu fui me meter...?"
    "Sento no sofá e fico esperando."

    stop music fadeout 2.0
    scene bg yuri_house_interior
    with wipeleft_scene

    "*bzzzt*"
    play music t113
    "Enquanto olho ao redor da sala, meu celular vibra no bolso."
    mc "Hã?"
    "???" "{i}Você não pode fugir de mim para sempre.{/i}"
    mc "Quem diabos...?"
    "Digito uma resposta."
    mc "{i}Quem é você?{/i}"
    "..."
    "*bzzt*"
    "???" "{i}Ela não te merece.{/i}"
    "Que porra tá acontecendo?"
    "Quem é essa pessoa e como conseguiu meu número?"
    stop music fadeout 1.0
    y "[player]..."
    "Dou um pulo do sofá ao ouvir a voz da Yuri de surpresa."
    show yuri zorder 2 at t11
    show yuri 1bt
    "A Yuri agora tá em pé do outro lado do sofá."
    "Ainda bem que ela não é nenhuma assassina, porque teria conseguido chegar de fininho por trás de mim e quebrado meu pescoço sem o menor esforço."
    y "Está tudo bem?"
    mc "S-Sim... Eu só tava esperando, só isso."
    "Agora ela tá usando um casaco de algodão pra cobrir os braços."
    y 3bn "V-Você não esperou muito, esperou?"
    mc "Imagina, de jeito nenhum."
    mc "Vem sentar."
    "Faço um gesto pra Yuri sentar do meu lado no sofá."
    y 3bo "Tem... Tem certeza?"
    mc "Bom, de que outro jeito a gente iria ler juntos, bobinha?"
    show yuri 2bl
    "A Yuri dá uma respiração funda pra se acalmar."
    "Em seguida, olha de volta pra mim."
    y 2bs "Acho que você tem razão..."
    show yuri zorder 2 at s11
    "Com isso, a Yuri se aproxima devagar e se senta na outra ponta do sofá, toda travada."
    play music t105
    show yuri 2bv
    "A Yuri pega o livro da minha mão e abre na página onde tínhamos parado."
    "Conforme avançamos na leitura, acompanhamos a protagonista, agora forçada a passar o resto da vida numa cela minúscula, sem qualquer contato humano."
    "Ela é constantemente atormentada por visões do marido falecido, que foi brutalmente enforcado na frente dela."
    "Além disso, é perseguida por alucinações dos guardas rindo e debochando da cara dela."
    "Aos poucos, ela vai afundando numa espiral rumo ao abismo sombrio da loucura."

    $ fixedsay = True
    window hide
    with Pause(1)
    window show
    with Pause(1)
    $ nvl_enable = True
    mcnvl "Acordo no chão, coberta de suor frio."
    mcnvl "Tento me levantar, mas caio de novo."
    mcnvl "\"Uuhhaaaaaggh!\""
    mcnvl "Tudo dói."
    nvl clear
    mcnvl "Não sei quanto tempo se passou desde que o Keanu foi enforcado."
    mcnvl "Parei de contar as noites depois de mais ou menos uma semana."
    mcnvl "Parecia inútil."
    mcnvl "Eu também não consegui dormir nada."
    nvl clear
    mcnvl "Como posso dormir se toda vez que fecho os olhos vejo o corpo dele balançando debaixo daquela árvore?"
    mcnvl "Malditos... Desgraçados..."
    mcnvl "Vou até a pia minúscula do quarto e abro a água fria."
    mcnvl "\"Sua inútil...\""
    nvl clear
    mcnvl "Hã?"
    mcnvl "Escuto uma voz sinistra me chamando."
    mcnvl "Olho no espelho e meu reflexo me encara de volta."
    mcnvl "De repente, ele abre a boca."
    mcnvl "\"Você não conseguiu salvá-lo\", ele sussurra pra mim."
    mcnvl "\"Sabe o quanto você era importante pra ele?\""
    mcnvl "\"E você o deixou morrer sozinho...\""
    nvl clear
    mcnvl "\"Não...\", eu digo."
    mcnvl "Grito de volta pro meu reflexo."
    mcnvl "\"Para com isso! Você não é real!\""
    mcnvl "\"Ah, eu sou tão real quanto você\", ele responde."
    mcnvl "\"Afinal, eu sou só o seu reflexo.\""
    mcnvl "Ela — ou eu — diz isso como se fosse a coisa mais óbvia do mundo."
    nvl clear
    mcnvl "Meu reflexo continua me atormentando."
    mcnvl "\"Você não pode se esconder de mim.\""
    mcnvl "\"Eu. Sou. Você.\""
    mcnvl "Grito com toda a força do meu peito."
    mcnvl "\"Sai da minha cabeça!\""
    mcnvl "Dou um soco no espelho e ele se estilhaça."
    nvl clear
    mcnvl "Os cacos caem no chão."
    mcnvl "Encaro os pedaços quebrados e eles me encaram de volta."
    mcnvl "Isso me dá um pavor..."
    mcnvl "O vazio nos meus próprios olhos."
    mcnvl "Com as mãos trêmulas, pego um caco comprido de vidro."
    mcnvl "Aperto ele com força na mão direita."
    mcnvl "Então, me viro para o meu braço esquerdo..."
    nvl clear
    mcnvl "É como escrever um livro."
    mcnvl "Meu braço é a página."
    mcnvl "O vidro, a minha caneta."
    mcnvl "Fechando os olhos com força, afundo o vidro contra a minha pele."
    mcnvl "Está frio."
    mcnvl "Começo a mover meu braço--"
    nvl clear
    window hide
    $ nvl_enable = False
    with Pause(0.5)
    window auto
    $ fixedsay = False

    stop music fadeout 1.0
    show yuri 3bv zorder 2 at t11
    "Em pânico, dou um salto pra trás e tiro os olhos do livro."
    "Olho pra Yuri, que desvia o olhar."
    "Me lembro do primeiro dia em que li com ela, quando disse que a protagonista me lembrava ela."
    "Sinto meu estômago embrulhar."
    "As lágrimas começam a brotar nos olhos da Yuri."
    play music t101
    y 4ba "Sabe por que eu compartilhei este livro com você, [player]?"
    mc "Ah..."
    y "Porque... eu não sei como me comunicar direito com as pessoas."
    y "Eu não sei como expressar o que eu realmente sinto."
    y "Eu não sei como mostrar pros outros quem eu sou de verdade."
    y "A única coisa que eu entendo são os livros."
    y "Eu esperava que, compartilhando este livro com você, eu pudesse te mostrar um vislumbre da minha mente..."
    y "Mas... mas agora eu percebo que isso foi um erro terrível."
    y 4bc "Porque agora você vê quem eu sou de verdade por dentro..."
    mc "Yuri..."
    "Estendo a mão pra segurar a dela, mas ela puxa o braço com força."
    y 3br "Me diga por que você está aqui de verdade, [player]."
    mc "O-O quê?"
    y "Você não veio porque queria ler..."
    mc "..."
    y 3bw "Você veio porque ficou com pena de mim."
    y "Achou que eu fosse me machucar... o-ou até..."
    "Ela trava."
    "Eu me pergunto..."
    "Por que eu vim aqui?"
    "Não é como se alguém tivesse me obrigado."
    "Eu conheci a Yuri faz só dois dias."
    "Então por que sinto essa necessidade tão grande de ajudar?"
    mc "Você tem razão, Yuri."
    y 3bt "Hã?"
    "Ela ergue os olhos pra mim."
    "Olho fundo naqueles olhos cor de lavanda."
    "E ela retribui o olhar, cheia de intensidade."
    mc "Eu não vim aqui só pra ler com você."
    mc "Eu vim porque..."
    mc "Porque eu tava preocupado com você."
    mc "Porque eu quero te ajudar, Yuri."
    mc "O que você tá fazendo é perigoso, e eu quero te ajudar a parar."
    y 2bv "Mas, [player]..."
    y "Eu não consigo..."
    y "Acha que eu não tentei?"
    y "Eu sei o quão perigoso é, mas não consigo parar, por mais que eu queira..."
    y 2bt "Por que agora seria diferente?"
    "Mais uma vez, estendo a mão pra Yuri, mas dessa vez ela não se afasta."
    "Seguro a mão dela, envolvendo-a com cuidado na minha."
    mc "Porque dessa vez, Yuri, você não tá sozinha. Eu vou te ajudar, e a gente vai passar por isso."
    mc "Juntos."
    y 2bo "P-Por que me ajudar...?"
    y "Tudo o que eu fiz foi te arrastar pra este meu mundo de dor."
    y "E toda vez que você demonstra algum carinho, eu te afasto e mando ir embora... Mas mesmo assim..."
    y 2bn "Por algum motivo... você continua aqui."
    mc "Porque, Yuri... Eu a--{nw}"
    mc "E-Err, quer dizer... é isso que os amigos fazem."
    mc "Eles ficam do lado do outro, não importa o quão difícil a vida fique."
    "Eu quase disse pra Yuri que amo ela."
    "Será que eu amo ela?"
    "Eu nem sei o que é 'amor'."
    y 3bw "Eu não tenho amigos, [player]..."
    mc "Isso não é verdade."
    mc "Porque agora você tem a mim, e eu não vou deixar nada nem ninguém te machucar daqui pra frente."
    y "..."
    "De repente, me lembro de uma coisa."
    mc "Ah, quase me esqueci!"
    y 3bt "Hã?"
    mc "Eu tenho uma coisa pra você."
    "Pego minha mochila."
    mc "Você não foi pro clube hoje, então a gente não pôde trocar os poemas."
    "Tiro uma folha de papel de dentro da bolsa."
    mc "Eu escrevi isso..."
    mc "Pra você."
    y "Para mim...?"
    mc "Eu sei que não faz muito o seu estilo, mas expressa o que eu sinto."
    mc "Escrevi ontem à noite."
    mc "Fiquei com uma sensação estranha e senti necessidade de colocar no papel."
    y 4bc "E-Eu não escrevi nada..."
    mc "Sem problemas."
    mc "Quer ler?"
    y 4ba "..."
    "Ela concorda com a cabeça, em silêncio."
    "Com as mãos trêmulas, ela pega o meu poema."
    call showpoem (poem_mc3) from _call_showpoem_7
    stop music fadeout 1.0
    play music t101
    y 3bv "I-Isso... i-isso é..."
    "As lágrimas começam a escorrer pelas bochechas dela."
    mc "Eu só quero te ajudar, Yuri."
    y "E-Eu... Eu..."
    "A Yuri olha pra própria manga."
    "Consigo ver manchas num tom vermelho-escuro se espalhando pelo pano."
    "Ela não limpou os cortes..."
    "Estendo a mão na direção da manga dela."
    "Com a outra mão, ela agarra meu braço num pulo."
    y 3bo "[player]!"
    mc "Por favor... confia em mim."
    show yuri 3bw
    "Ela solta um suspiro pesado e, hesitante, vai afrouxando a mão no meu braço."
    "Com cuidado, vou dobrando a manga dela."
    show yuri zorder 1 at thide
    hide yuri
    "De perto assim, vejo a real dimensão do estrago."
    "Essa garota destruiu o próprio braço."
    "Linhas e mais linhas de cortes, um do lado do outro."
    "Alguns recentes, outros mais antigos."
    "Alguns superficiais, outros perigosamente profundos."
    mc "Você tem um kit de primeiros socorros?"
    "A Yuri concorda com a cabeça e se levanta."
    "Eu me levanto e sigo a Yuri até o banheiro."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0


    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

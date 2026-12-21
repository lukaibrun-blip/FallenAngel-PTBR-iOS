


label chapter6:

    stop music fadeout 2.0
    scene bg splash2
    with dissolve_scene_half
    pause 3.0

    scene bg bedroom
    with fade
    play music t112

    "Hoje acordo na minha própria cama."
    "A Yuri e eu não lemos juntos ontem à noite, então ela continua na casa dela."
    "Aliás, a gente nem tem se falado muito nesta última semana, desde que eu disse que a levaria ao médico."
    "A Yuri se vê como uma espécie de 'esquisita', e tenho certeza de que levá-la a um psiquiatra não ajuda nem um pouco a mudar essa visão."
    "Ainda assim, isso é necessário."
    "Mando uma mensagem para a Yuri lembrando que, depois da aula, nós vamos ao psiquiatra."
    "Olho pela janela."
    "Está um pouco enevoado, mas isso não vai me parar."
    "Sigo com a minha rotina matinal sem graça: banho, escovar os dentes e me vestir."

    scene bg kitchen
    with wipeleft_scene

    mc "O que comer... o que comer?"
    "Abro e fecho vários armários seguidamente, abaixando meus padrões a cada tentativa."
    mc "Vai ser cereal mesmo."
    "Pego uma tigela e coloco um pouco de cereal."
    "Depois, abro a geladeira."
    mc "Não, não, não, não..."
    "Acabou o leite."
    "Este com certeza é o pior dia da minha vida."
    mc "..."
    mc "Talvez eu encontre algum substituto."
    "Dou uma olhada pelas prateleiras da geladeira."
    "Pego uma jarra de suco de laranja."
    "Olho de relance para a tigela de cereal seco."
    "Depois, para o suco de laranja."
    "E volto a encarar a tigela."
    mc "..."
    mc "Senhor, perdoe-me, pois estou prestes a pecar."

    stop music fadeout 2.0
    scene bg class_day
    with wipeleft_scene
    play music t3

    "Última aula do dia, e já está quase terminando."
    "Fico encarando o relógio, assistindo aos segundos passarem."
    "O professor está falando algo sobre a Segunda Guerra Mundial."
    "Não preciso aprender História."
    "Já tenho meu futuro todinho planejado."
    "Vou compor uma música e me tornar um músico famoso."
    "Já tenho até o primeiro verso pronto."
    "\"Gucci Gang.\""
    "Hmmmmm."
    "Acho que vou só repetir essa frase mais umas doze vezes e chamar de música."
    "..."
    play sound schoolbell
    "O sinal toca."
    "Parece que as aulas finalmente acabaram."
    "Combinei com a Yuri de me encontrar com ela em frente à escola."

    scene bg courtyard
    with wipeleft_scene

    "Pego um atalho pelo pátio para me encontrar com a Yuri."
    "Minha cabeça está a mil por hora."
    "Não faço ideia do que vai acontecer quando eu levar a Yuri a esse médico."
    "???" "\"[player]!\""
    "Paro ao ouvir meu nome chamado por uma voz bastante familiar."
    show bg courtyard:
        subpixel True
        linear 1.0 xalign 1.0
    "Me viro para ver quem é."
    mc "Ah, não..."
    show monika zorder 2 at t11
    m 2b "Oi, [player]!"
    mc "E-Ahm... o-oi, Monika."
    mc "Aonde você está indo?"
    m 1b "Para casa."
    mc "Ah... ahm, eu também."
    m "Bom, se você não tiver outros planos..."
    m 5a "Você não se importaria de me acompanhar até em casa, né?"
    mc "..."
    "Fico parado ali, totalmente confuso."
    "Por que a Monika de repente iria querer ir para casa comigo se nem nos falamos há um mês?"
    "Sem contar que não nos despedimos exatamente em bons termos."
    mc "E-Eu, na verdade, estou indo para outro lugar."
    m 5b "Mas você disse que estava indo para casa."
    m "Você não mentiria para mim, mentiria, [player]?"
    mc "N-Não, é só que..."
    show monika zorder 1 at thide
    hide monika
    show bg courtyard:
        xalign 1.0
        subpixel True
        linear 0.5 xalign 0.0
    "Olho ao redor procurando uma rota de fuga."
    "Ao longe, avisto uma figura alta de cabelos roxos perto dos portões da escola."
    show bg courtyard:
        subpixel True
        linear 0.5 xalign 1.0
    "Volto a olhar para a Monika."
    show monika zorder 2 at t11
    show monika 1i
    "Os olhos dela seguem o meu olhar, e ela também nota a figura roxa."
    m "Entendi."
    mc "Monika, eu não quis mentir para você."
    m "Imagino que não, [player]."
    m "Vou deixar você ir 'para casa'."
    m "Tchau."
    show monika zorder 1 at thide
    hide monika
    "Monika se vira e se afasta."
    "Sem pensar duas vezes, corro direto para o portão."

    scene bg schoolgate
    with wipeleft_scene

    mc "Cheguei."
    show yuri zorder 2 at t11
    y 1f "Até que enfim... Já estava ficando preocupada."
    mc "Desculpe por fazer você esperar. Tentei pegar um atalho e acabei me enrolando."
    mc "Acho que acabou virando um caminho bem mais longo..."
    y 2g "..."
    "Solto uma risada sem graça, mas a Yuri continua com uma expressão tensa."
    "Talvez 'caminho longo' não tenha sido a melhor escolha de palavras."
    "Pego a mão dela, segurando-a suavemente."
    mc "Yuri, olhe para mim."
    y 2t "..."
    mc "Vai dar tudo certo. Eu prometo."
    "Yuri balança a cabeça afirmativamente, bem devagar."

    stop music fadeout 2.0
    scene bg waiting_room
    with wipeleft_scene
    play music t108

    mc "Certo, é aqui."
    "Olho para o relógio acima da porta."
    mc "Chegamos bem na hora."
    mc "O médico deve sair a qualquer segundo..."
    play sound closet_open
    "No instante em que termino de pensar, um homem sai da sala."
    "É um senhor de meia-idade, de cabelos pretos já meio grisalhos."
    "Ele veste o tipo de roupa que se vê em revistas sofisticadas."
    "Sapatos sociais elegantes, terno impecável de três peças com gravata e até um relógio de ouro."
    d "Dr. Peter Lankton, psiquiatra."
    d "É um prazer conhecê-los."
    "Ele me cumprimenta com um aperto de mão."
    d "Você deve ser o [player], correto?"
    mc "Sim, senhor. E esta é a Yuri."
    show yuri zorder 2 at t33
    show yuri 4a
    "Ele estende a mão para a Yuri."
    y 4c "..."
    "Nossa, que situação constrangedora."
    "Após alguns segundos, o Dr. Lankton recolhe a mão."
    d "Ah, sem problemas. Sei que é normal sentir certo nervosismo diante de um médico."
    d "Mas quero que saiba que não há nada a temer."
    d "Este é um ambiente seguro."
    show yuri 4a
    "Ele gesticula como quem apresenta o consultório."
    d "Então, que tal entrarmos para começar a sessão?"
    mc "Claro, vamos lá."
    d "Oh, perdoe-me, rapaz, mas no momento prefiro conversar a sós com a jovem."
    mc "O quê? Sério?"
    d "Apenas por hoje. Nas próximas sessões você poderá acompanhar, mas na primeira conversa é melhor que seja a sós."
    "Prefiro não discutir."
    mc "Tudo bem... eu espero aqui."
    d "Agradeço a compreensão."
    "Ele se vira para a Yuri, que não deu uma palavra desde a nossa chegada."
    d "Vamos entrar?"
    y 4d "..."
    "..."
    d "..."
    mc "..."
    mc "Doutor, se importa se eu falar a sós com ela um segundo?"
    d "De forma alguma. Fiquem à vontade. Estarei na sala aguardando quando estiverem prontos."
    "Ele retorna ao consultório e fecha a porta."
    show yuri zorder 2 at t11
    mc "No que você está pensando agora?"
    y 3o "E-Eu... E-Eu não consigo fazer isso..."
    mc "Não diga isso."
    show yuri 4a
    "Coloco as mãos nos ombros dela."
    mc "Escuta..."
    mc "Você é uma garota forte. Vai conseguir passar por isso."
    mc "E eu vou continuar bem aqui, te esperando o tempo todo."
    mc "O Dr. Lankton só quer ajudar você."
    mc "Mas preciso que você coopere... Se não por ele ou por você, faça isso por mim."
    "Yuri me encara, inexpressiva."
    y 3w "Tudo bem..."
    y 3s "Eu vou dar o meu melhor."
    mc "É só o que eu te peço."
    show yuri a thide zorder 1
    hide yuri
    "Dou um abraço nela, e ela entra no consultório."
    "..."
    mc "Acho que vou me sentar aqui, então."

    scene bg waiting_room
    with wipeleft_scene

    "Sento-me e olho em volta."
    "A sala de espera está cheia de pôsteres motivacionais, quadros e outras bobagens."
    "Olho para a parede ao meu lado."
    mc "Este certificado vai para o Dr. Peter Lankton... blá, blá, blá... Universidade de Stanford... blá, blá, blá."
    "Parece que esse cara realmente entende do assunto."
    "Isso é perfeito."
    "Pela primeira vez em um mês, sinto que finalmente posso relaxar."
    "Finalmente estou conseguindo para a Yuri a ajuda que ela precisa--"
    stop music fadeout 1.0
    "{i}*bzzt*{/i}"
    mc "Mas que..."
    "Pego o celular e vejo que recebi uma mensagem de um número desconhecido."
    play music t113
    "???" "{i}Você não pode protegê-la para sempre.{/i}"
    mc "Que diabos...?"
    "É a mesma pessoa de algumas semanas atrás."
    "O que essa pessoa quer afinal?"
    "???" "{i}Não se preocupe. Quando ela se for, não teremos mais que nos preocupar com ela.{/i}"
    "???" "{i}Até parece que alguém se importaria.{/i}"
    "Isso já passou de todos os limites."
    "Digito uma resposta, cheio de raiva."
    mc "{i}Escuta aqui, eu não sei quem você é, mas se não parar de mandar mensagem para este número, vai ter sérios problemas.{/i}"
    "???" "{i}Você não deveria ameaçar alguém quando sabe que não pode bancar o que diz, [player].{/i}"
    "Essa pessoa sabe o meu nome?"
    "Minhas mãos estão tremendo sem parar."
    mc "{i}Quem é você?{/i}"
    "???" "{i}Você vai saber em breve.{/i}"
    "Bloqueio a tela do celular para evitar mais mensagens."
    mc "Quem é essa pessoa?"
    "A única pessoa em quem consigo pensar que tem meu número é a Sayo--{nw}"
    stop music fadeout 1.0
    play sound closet_open
    "O Dr. Lankton e a Yuri saem do consultório."
    "Deixando meus pensamentos de lado, me levanto para falar com ele."
    mc "Manda a real, Doutor."
    d "Sua amiga está com a saúde ótima."
    "Olho para ele, confuso."
    mc "Sério?"
    d "Sim. É apenas um quadro comum de Ansiedade Social."
    d "É bastante frequente, nada com que se preocupar em excesso."
    d "Talvez possamos agendar uma próxima consulta para eu compreender melhor o caso."
    mc "E o que nós fazemos agora?"
    d "Há casos em que, com o passar dos anos, a ansiedade acaba diminuindo."
    d "Também existem terapias e profissionais da medicina como eu, dispostos a ajudar."
    mc "Simples assim?"
    d "Simples assim."
    "Ele me dá um sorriso tranquilizador."
    mc "Obrigado, Doutor."
    mc "E quanto... àquilo, sabe?"
    d "Saber o quê?"
    show yuri zorder 2 at t44
    show yuri 4b
    "Olho para a Yuri, que está parada constrangida junto à porta."
    "Ela não contou nada sobre os cortes."
    show yuri zorder 1 at thide
    hide yuri
    mc "Doutor, sobre o que exatamente vocês conversaram?"
    d "Sinto muito, mas essa é uma informação confidencial e não tenho permissão para revelá-la."
    mc "Sigilo médico-paciente..."
    "Há um tom de irritação na minha voz quando recito esse termo."
    d "É claro que, se ela optar por compartilhar essa informação com você, a escolha é inteiramente dela."
    mc "Obrigado, Doutor."
    d "Por nada."
    "Aperto a mão dele uma última vez e me retiro do prédio com a Yuri."

    scene bg residential_day
    with wipeleft_scene

    "O caminho de volta para casa é silencioso."
    "Nenhum de nós diz uma palavra."
    "Não acredito que fiz todo esse esforço para ajudar a Yuri, e ela faz uma coisa dessas."
    "Ela sequer consegue contar a alguém o que há de errado com ela!"
    "..."
    "Preciso me acalmar."
    "A culpa não é dela. Eu deveria saber que isso aconteceria."
    "Eu não deveria tê-la forçado a ir a um psiquiatra."

    scene bg living_room
    with wipeleft_scene

    show yuri zorder 2 at t11
    show yuri 4b
    "Entramos em casa e a Yuri se senta no sofá."
    "Fico em pé, sem jeito, antes de me sentar ao lado dela."
    "Preciso me desculpar."
    mc "Yuri, eu--"
    y 3p "Me desculpe..."
    "Ela esconde o rosto nas mãos e começa a chorar."
    y 3o "Eu decepcionei você... assim como faço com todo mundo."
    "Coloco meu braço ao redor dela."
    mc "Não, Yuri... fui eu quem te decepcionou."
    mc "Eu deveria saber que não devia ter te forçado a isso."
    show yuri 3t
    "Ela ergue a cabeça e me encara."
    "Seus olhos tom de lavanda estão marejados e inchados."
    y "Não... v-você estava certo em m-me ajudar."
    y "E-Eu... eu quero voltar lá."
    y "Você pode m-marcar outra consulta?"
    "Fico surpreso."
    mc "Sério?"
    y 2v "Eu sei que é o melhor para mim... e se você estiver ao meu lado..."
    y 2s "Acho que consigo superar isso."
    mc "Eu sempre estarei ao seu lado, Yuri."
    "Pego a mão dela e a entrelaço na minha."
    y 3v "Pode me fazer um favor, [player]?"
    mc "Claro."
    y 3t "Eu não sei como explicar tudo isso para o médico."
    mc "Bom..."
    mc "Sou todo ouvidos, se quiser desabafar."
    y 3w "Obrigada."
    play music t101
    "A Yuri leva um momento para organizar os pensamentos, algo que costumo vê-la fazer com frequência."
    y 3t "Sabe por que eu faço isso?"
    mc "Imagino que seja para sentir algum tipo de controle sobre as suas emoções."
    y 3v "Você não está muito distante da verdade."
    y "..."
    y 3t "[player], a minha vida inteira eu permiti que as pessoas fossem a cola, os pontos e os curativos que me mantinham inteira."
    y "E, sem exceção, todas as vezes eles acabavam cedendo."
    y 2w "..."
    y 2t "Eu era muito pequena quando presenciei pela primeira vez o quão impiedoso este mundo pode ser."
    y "Meu pai e minha mãe brigavam o tempo todo. Eu tinha pavor de que um dia eles acabassem se machucando."
    y 3v "Eu usava os livros como um mecanismo de fuga."
    y "Eu esperava conseguir abafar a minha própria realidade para me refugiar em uma nova."
    y 3t "Com o tempo, meu pai nos abandonou, e minha mãe teve que arrumar um segundo emprego para nos sustentar."
    y "Mesmo diante de tudo isso, continuei reprimindo meus sentimentos e me afundando nos meus livros."
    y 3w "Foi assim que levei a minha vida até..."
    "Ela faz outra pausa para recuperar o fôlego e organizar as ideias."
    y 2v "O ensino médio tem sido a pior fase da minha vida."
    y "As pessoas são tão cruéis e egoístas..."
    show yuri 2t
    "Ela me encara fixamente nos olhos."
    y 2s "Ou era o que eu pensava, até conhecer você..."
    y 2v "Mas, ainda assim, o pessoal da escola vivia me insultando ou espalhando boatos a meu respeito."
    y 3n "Os garotos viviam implicando comigo, me encaravam fixamente quando eu passava, ou me dirigiam palavras obscenas..."
    "Ela está começando a entrar em pânico."
    "Consigo ver o pavor crescendo em seus olhos a cada palavra."
    mc "Yuri, acho melhor pararmos por aqui por enquanto--"
    y 2p "Não!"
    y 2o "Eu preciso colocar isso para fora..."
    y 2t "...Por favor."
    "As lágrimas continuam escorrendo por suas bochechas."
    "Aceno a cabeça devagar e a deixo continuar."
    y 3v "Eu não conhecia outra forma de me libertar da dor que sentia aqui dentro."
    y 3t "Não existe uma cura para a dor."
    y "Eu precisava encontrar um meio de extravasá-la de alguma maneira."
    "Tento absorver o que ela está dizendo."
    mc "Então eu estava certo? É um mecanismo de defesa?"
    y 2v "No início, sim."
    "No início?"
    y "No começo, eu estava pavorosamente assustada."
    y "Mas no instante em que fiz isso pela primeira vez..."
    y 2y6 "A sensação da lâmina cortando a minha pele..."
    y "O aço frio deslizando pelo meu braço..."
    y "A beleza das linhas carmesim escorrendo pela minha pele..."
    y "Foi... revigorante."
    "O quê?"
    y 2w "Deixou de ser apenas uma forma de lidar com a dor."
    y 2v "Eu fui completamente seduzida por aquilo."
    y "Quase parecia... bom me cortar."
    y 3o "Eu sabia que era errado, mas não conseguia me conter."
    y "Minha mente já estava perdida. Eu não tinha forças suficientes para conter os impulsos."
    y 3t "Inundava meu corpo com uma sensação incompreensível, clamando para que eu me libertasse de tudo o que estava sentindo."
    y "Quando faço isso, sinto como se estivesse em um mundo só meu."
    y "É a mesma sensação de quando estou imersa em um livro."
    y 3v "Com a diferença de que as palavras são escritas em vermelho."
    y "E a lâmina é a minha caneta."
    y 3w "Mas um livro tem fim. Meu braço cicatrizava, e eu podia continuar revivendo aquele instante de verdadeira liberdade indefinidamente..."
    "Isso é muito pior do que eu imaginava."
    "Sempre pensei que fosse apenas uma forma de ela lidar com a vida, mas agora percebo que se aproxima de um vício químico."
    "Ela desenvolveu um vício nisso."
    mc "Yuri..."
    mc "Isso é muita coisa para assimilar, mas... só quero que saiba de uma coisa..."
    mc "Eu não culpo você."
    y 2t "O-O quê?"
    mc "Nada do que aconteceu é culpa sua."
    "Aperto a mão dela na minha."
    mc "Nós não controlamos o que acontece em nossas vidas, e às vezes tampouco controlamos o que sentimos."
    mc "Às vezes parece existir uma força superior, nos puxando e nos tentando a fazer coisas horríveis."
    mc "...Como fantoches presos a cordas."
    y 2v "..."
    mc "Eu talvez nunca entenda tudo o que se passa pela sua cabeça..."
    mc "E não há problema nenhum nisso."
    mc "Porque eu continuo mantendo a minha promessa de nunca te abandonar."
    mc "Juntos, nós vamos superar isso."
    "..."
    "Outro pensamento me vem à mente."
    mc "Yuri, onde você guarda as suas facas?"
    y 3t "Se está se referindo ao que utilizo para me cortar... eu-eu tenho..."
    y 4c "Uma coleção de facas..."
    "Uma coleção de facas?"
    y "Eu as escondia sempre que você vinha aqui em casa, pois temia que ficasse zangado e achasse aquilo detestável."
    "Em qualquer outra situação, eu acharia uma coleção de facas fascinante."
    "Mas, pelo bem da Yuri, ter isso por perto é perigoso."
    mc "Yuri, me desculpe, mas... você vai ter que se desfazer das suas facas."
    y 3n "M-Mas..."
    y 3o "..."
    "Ela reflete sobre isso por um instante."
    y 2v "Você tem razão..."
    y "Eu sei que isso apenas alimenta a tentação... mas é tão difícil."
    mc "Eu sei que é, mas confie em mim. Se você realmente quer melhorar, a melhor atitude é se livrar de qualquer tentação."
    mc "Me prometa que vai se desfazer da sua coleção de facas."
    show yuri 3w
    "As lágrimas continuam caindo. Ela já chorou tanto que eu imaginava que suas glândulas lacrimais estivessem secas a esta altura."
    show yuri at face with dissolve
    "Ela esconde a cabeça no meu peito e continua a chorar."
    "Envolvo meus braços ao redor dela."
    mc "Está tudo bem, Yuri. Eu prometo nunca mais deixar ninguém machucar você."
    y 3v "[player]... você ouviu a minha história."
    y "Agora percebe que não passo de um monstro."
    y 3o "Sou fraca e incapaz de governar minhas emoções. Pego todos os meus sentimentos reprimidos e os descarrego na minha própria pele."
    y "Como alguém poderia considerar isso algo normal?"
    mc "Ninguém acha..."
    y 3t "Hã?"
    "Ela me olha, com seus olhos suaves cravados nos meus."
    mc "Porque não é normal..."
    mc "Mas tampouco é normal eu ficar de braços cruzados permitindo que você continue se ferindo."
    mc "É por isso que não vou descansar até você melhorar."
    y "Mas... por quê?"
    mc "Porque, Yuri..."
    "Tudo ao meu redor fica desfocado."
    "A única coisa que consigo enxergar é ela."
    stop music fadeout 4.0

    menu:
        mc "Porque..."
        "Eu te amo.":

            mc "Porque eu te amo, Yuri."

    play music t103
    "Falei."
    "Pronunciei a palavra que jamais pensei que diria."
    "Amor."
    "Uma palavra tão estranha para mim."
    "No entanto, é a única em que consigo pensar neste momento."
    "Sinto como se tudo o que aconteceu neste último mês finalmente ganhasse sentido."
    mc "Eu amo você mais do que qualquer outra coisa no mundo."
    mc "E, quando a gente ama alguém, a gente não desiste."
    y "[player]..."
    y 3v "E-Eu..."
    y 3s "Eu também te amo."
    "Yuri me abraça apertado, se aconchegando a mim."
    y "Obrigada..."
    mc "Você pode me agradecer depois que aquela coleção for parar no lixo."
    "Dou um leve sorriso para ela."
    show yuri 3w
    "Mas ela fecha os olhos e continua se aproximando."

    show yuri zorder 1 at thide
    hide yuri
    show y_cg7 at cgfade
    with dissolve_scene_full
    $ persistent.cg_viewed[2] = True

    "Sinto seus lábios se pressionarem contra os meus."
    "Todos os meus sentidos são instantaneamente sobrecarregados."
    "O suave sabor de baunilha nos lábios dela."
    "O aroma delicado de lavanda em seus cabelos."
    "A sensação de puro êxtase enquanto meu coração dispara no peito."
    "Seus braços me envolvendo, e os meus envolvendo o corpo dela."
    "Todo o resto do mundo parece ter desaparecido."
    "Cada pensamento agitado que tomava minha mente se acalma."
    "Somos apenas a Yuri e eu, neste exato instante."
    "Sinto uma sensação estranha no estômago."
    "Seriam borboletas?"
    "Não sei descrever, a não ser que é incrivelmente reconfortante."
    "Como se todas as minhas preocupações tivessem sido levadas embora."
    "Yuri se afasta devagar."

    scene bg living_room
    with dissolve_scene_half

    show yuri zorder 2 at t11
    show yuri 4e

    "O que pareceu uma eternidade durou apenas escassos segundos."
    "Mas a sensação permanece viva."
    mc "..."
    y "..."
    "Permanecemos em silêncio por um instante."
    mc "E-Eu... ahm, acho que é a minha vez de te agradecer."
    y 3c "Uhuhu."
    y 3a "Você poderá me agradecer depois que agendar minha próxima consulta com o Dr. Lankton."
    "Ela me oferece um sorriso suave e, por um instante, sinto que tudo vai ficar bem."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0





    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

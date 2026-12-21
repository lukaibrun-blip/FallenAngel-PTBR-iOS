

label chapter13:



    stop music fadeout 2.0
    scene bg class_day
    with dissolve_scene_half
    play music t3

    "Quase não me lembro de nada dos últimos dias."
    "Eles passaram voando conforme a volta às aulas se aproximava."
    "E agora estou aqui."
    "De volta ao tédio das aulas."
    "Ainda não vejo muito sentido na escola."
    "Dá pra simplesmente ir pra faculdade, me formar em artes..."
    "...e aí vai ter uma fila de empregos me esperando."
    "..."
    "Certo?"
    "..."
    "Mas acho que não é tão ruim assim."
    "É até agradável ver o pessoal da sala conversando animado sobre as férias."
    "Enquanto isso, a professora tenta em vão chamar a atenção da turma."
    "Ela nem tem chance, já que o sinal pro almoço tá quase tocando."
    "Esses últimos cinco minutos se arrastam de um jeito torturante."
    "Enfio a lição de casa na mochila."
    "Lição de casa logo no primeiro dia. Preferia estar preso."
    "Fico girando a caneta entre os dedos e acabo ouvindo a conversa ao lado."
    "Não é que eu seja fofoqueiro, elas é que estão falando alto demais."
    "Não sei por que garotas não conseguem conversar num tom normal em ambientes fechados."
    "Parece que uma garota está mostrando uma mensagem no celular pra outra."
    "Garota 1" "\"Acho que isso não pode ser verdade.\""
    "Garota 2" "\"Tá dizendo que acha que ela não faria algo assim?\""
    "Garota 2" "\"Faz todo o sentido.\""
    "Garota 1" "\"É muito bizarro... Mas até que faz sentido.\""
    "Garota 2" "\"E ela ainda se pergunta por que ninguém gosta dela.\""
    "Típico drama de garotas."
    "Sempre achei bizarro como garotas adoram falar mal umas das outras pelas costas."
    play sound schoolbell
    "..."
    "O som divino dos portões do paraíso se abrindo."
    "Me levanto da carteira e vou almoçar."

    scene bg courtyard2
    with wipeleft_scene

    "O dia está bonito, então decido comer do lado de fora."
    "Infelizmente, eu e a Yuri não temos o mesmo horário de almoço, então acabo tendo que comer sozinho."
    "Vou até a grande árvore do pátio e me sento debaixo dela."
    "Isso me faz lembrar da [name]."
    "Coloco meus fones para ouvir música."
    "Nos últimos dias, passei um tempo juntando minhas faixas favoritas para criar a playlist definitiva."
    "Uma coletânea impecável com tudo o que eu mais gosto."
    "Essa playlist é a obra-prima definitiva da música."
    "Dou o play."
    "..."
    "{i}*skip*{/i}"
    "{i}*skip*{/i}"
    "{i}*skip*{/i}"
    "Enquanto procuro alguma música, uma sombra cobre minha vista."
    stop music fadeout 2.0
    "Tiro os fones e olho para cima para ver quem é."
    play music t6
    show natsuki 4n zorder 2 at t11
    mc "..."
    n 4m "Ei."
    mc "Oi é pra cavalo."
    n 4f "Você tem que começar todas as nossas conversas assim?"
    "Faz um tempo que não converso com a Natsuki."
    "A última vez que a gente se viu foi no hospital."
    mc "Quer sentar aqui?"
    n 5h "Ugh... só se eu for obrigada."
    show natsuki 5s zorder 2 at s11
    "Eu nem disse que era obrigada, mas ela se senta no banco mesmo assim."
    "Ela tira um sanduíche da bolsa e começa a comer."
    "Começo a comer meu lanche também."
    "Eu devia puxar assunto."

label ch13_option:
    if op1_enable or op2_enable or op3_enable:

        menu:
            "Sobre o que a gente devia conversar?"


            "Perguntar onde ela está morando" if op1_enable:
                jump op1
            "Falar sobre a escola" if op2_enable:
                jump op2
            "Perguntar sobre a Sayori" if op3_enable:
                jump op3
    else:

        jump ch13script



label op1:

    "Olho para o sanduíche que ela está comendo."
    mc "Onde você arranjou isso?"
    n 3k "Em casa."
    n 3c "Quer dizer... na casa da Sayori."
    "Fica um silêncio meio constrangedor, o tempo perfeito para eu engrenar outra pergunta."
    mc "Então você tá cuidando da casa dela?"
    n 3m "É..."
    n 1m "Os pais dela não conseguem pegar um voo até o mês que vem."
    "De repente, minha comida fica com um gosto amargo."
    "Nem mesmo os pais da Sayori conseguem estar aqui por ela."
    "Quão difícil pode ser remarcar um voo para ver a própria filha?"
    mc "..."
    "Decido fazer uma pergunta mais pessoal."
    mc "E o seu pai?"
    n 2u "..."
    "Ela congela com a comida no meio do caminho até a boca."
    n 2q "O que tem ele?"
    mc "Ele tá bem?"
    show natsuki 2s
    "Ela fica encarando o sanduíche como se estivesse procurando a resposta ali."
    n 4q "Tá bem."
    "Acho que é só isso."
    n 5g "Continua sem um tostão."
    "A frieza e a franqueza com que ela solta isso me pegam de surpresa."
    n 5q "*suspiro*"
    n 5h "Tanto faz. Nem é como se eu me importasse com isso."
    "E de novo ela se põe na defensiva."
    "Essa é provavelmente toda a informação que vou conseguir arrancar dela sobre esse assunto."


$ op1_enable = False
jump ch13_option

label op2:

    mc "Como tá sendo voltar às aulas?"
    n 4k "Suportável."
    n 4c "Mas sinto uma falta absurda de dormir até tarde."
    mc "Haha."
    "Dou uma risadinha solta."
    n 3b "E você?"
    mc "Eu tô levando, valeu por perguntar."
    n 5w "Não me agradece."
    n 5q "Perguntei por educação. Nem é como se eu me importasse de verdade."
    "Nada educado da parte dela."
    "Decido continuar na onda da implicância da Natsuki."
    mc "Minha aula de matemática tá acabando comigo."
    "Assim que ouve a palavra matemática, Natsuki entra em modo desabafo total."
    n 5x "Nossa, nem me fale."
    "E mesmo assim desanda a falar."
    n 1b "Eu não entendo como esperam que a gente aprenda alguma coisa daquilo."
    n "É tipo tentar aprender uma língua do zero."
    n 1o "Desde quando matemática tem mais letra do que número?"
    n 2p "E que raios é trigonometria?!"
    n 2b "Não faz o menor sentido!"
    n "Achar o x uma ova."
    n 4r "Por que não ensinam alguma matéria que preste?"
    n "Depois da álgebra básica, todo o resto é inútil."
    n 4c "Ah, e os números imaginários!"
    n 4b "Eles nem existem!"
    n "Eles acham que tá tudo bem simplesmente inventar regras do nada."
    n "Eles criam leis super rígidas e, se algo não funciona, inventam mais uma regra por cima!"
    n 5w "Sério, pra que serve aula de matemática?"
    n "A gente tem calculadora pra isso!"
    n "Meus professores agem como se minha vida fosse depender de achar uma reta paralela com base num ponto e numa inclinação!"
    n 5s "*suspiro*"
    "Natsuki solta um suspiro frustrado."
    "É até engraçado ver ela tão possessa por causa de matemática."
    "Ela volta a morder o sanduíche."

$ op2_enable = False
jump ch13_option

label op3:

    mc "Teve alguma notícia do hospital?"
    n 1n "..."
    "Ela trava o movimento."
    "Em seguida, balança a cabeça devagar."
    n 1m "Não."
    n "Eu pedi pra me avisarem se acontecesse qualquer coisa."
    n 2s "E até agora não me ligaram nenhuma vez."
    "Sinto um aperto no peito."
    "Sei que não devia alimentar falsas esperanças, mas não consigo evitar torcer para a Sayori acordar."
    "Dá para notar claramente que minha pergunta deixou o clima pesado."
    "Acho melhor mudar de assunto."

$ op3_enable=False
jump ch13_option

label ch13script:

    scene bg courtyard2
    with wipeleft_scene

    show natsuki 1g zorder 2 at t11
    "Termino o resto do meu lanche."
    mc "*arroto*"
    mc "Com licença."
    show natsuki zorder 2 at h11
    n 1v "Qual é o seu problema?!"
    mc "Quê?"
    n 4q "Você é nojento."
    mc "Eu pedi licença."
    n "Nunca te ensinaram a não arrotar na frente de uma dama?"
    mc "Desde quando você é uma dama?"
    show natsuki zorder 2 at h11
    n 1o "Nn..."
    "Natsuki parece prestes a soltar os cachorros."
    "Mas logo ela solta um suspiro longo e dá um sorrisinho de canto."
    n 4y "Tá bom! Essa você ganhou."
    mc "Tudo pra você tem que ser uma disputa, né?"
    n 4z "É."
    n 1l "Ah, [player]... o que você e a Yuri pretendem fazer no festival?"
    mc "Sei lá, acho que só dar uma volta por lá."
    n 1k "Teria algum problema se eu... tipo..."
    "Natsuki se enrola toda com as palavras."
    n 2q "...andasse com você e a Yuri durante o festival?"
    "Ela solta as palavras atropeladas e bem baixinho."
    mc "Claro, por mim de boa."
    n 5w "Ugh! Tanto faz, nem é como se eu fosse ligar se você dissesse não!"
    mc "Tá certo, Natsuki."

    scene bg corridor
    with wipeleft_scene

    show natsuki 1a zorder 2 at t11
    "Decido acompanhar a Natsuki até a sala dela assim que o sinal do almoço toca."
    "Ela me chamou de perseguidor, mas fora isso não reclamou de eu ir junto."
    mc "Ei, tá vendo aquilo ali?"
    n 1k "O quê?"
    "Paro na frente da diretoria."
    "Aponto para uma caixinha retangular presa na parede."
    mc "É o termostato da escola."
    "Me aproximo do aparelho."
    mc "75 graus!"
    mc "Eles desligaram mesmo o ar-condicionado!"
    n 2b "A gente tá no inverno! Por que raios a escola ligaria o ar-condicionado?"
    mc "*suspiro*"
    mc "Ninguém entende..."

    stop music fadeout 2.0
    scene bg class_day
    with wipeleft_scene
    play music t3


    "Estou na aula seguinte."
    "Inglês."
    "Eu detesto aula de inglês do fundo do meu coração."
    "Eu já falo o idioma, pra que preciso de aula disso?"
    "O professor dá uma aula arrastada sobre o uso correto do ponto e vírgula."
    "Na carteira à minha frente, um pouco para o lado, um garoto mexe no celular escondido."
    "O texto está pequeno demais para eu ler, mas parece um textão enorme."
    "Ele deve ter arrumado briga com a namorada, só pode."
    "Ele abafa uma risadinha."
    "Hmm, talvez meu palpite estivesse errado."
    "Fico curioso pra saber o que tá escri--"
    stop music fadeout 4.0
    "Teacher" "\"[player]!\""
    "O professor dispara o meu nome."
    "Ferrou."
    "Teacher" "\"Sabe me dizer a resposta da pergunta?\""
    mc "Er..."
    "Eu nem faço ideia de qual questão ele tá falando."
    "É assim que eu morro, então."
    "O jeito é chutar..."
    mc "B."
    "Teacher" "\"...\""
    "A turma segura o riso."
    "Teacher" "\"O quê?\""
    "Teacher" "\"A questão é de preencher a lacuna.\""
    "Putz."
    "Beleza, [player], inventa algo rápido."
    mc "Foi mal, achei que era uma pegadinha."
    "O professor me encara com uma cara de tédio absoluta."
    "Já até imagino o que vai estar escrito na minha lápide."
    "\"{i}Morreu de vergonha{/i}.\""
    "Quando acho que ele vai me esculhambar, ele solta uma risada."
    "Teacher" "\"Ahaha. Muito bem, Stacy, você sabe a resposta?\""
    mc "Ufa."
    "Nem acredito que essa colou."
    "Volto a viajar nos meus pensamentos."
    "*bzzt*"
    "Olho de canto de olho e vejo o professor escrevendo no quadro."
    "Tiro o celular do bolso de fininho."
    play music t113
    "???" "{i}Bem-vindo de volta.{/i}"
    "Bem-vindo de volta a quê? À escola?"
    "Quem mandou isso é... algum aluno."
    "Olho ao redor. Ninguém parece suspeito."
    "???" "{i}Eu tentei te avisar no que isso ia dar.{/i}"
    "Dar no quê?"
    "Olho para a frente e vejo o professor de costas."
    "Aproveito a brecha para digitar uma resposta."
    mc "{i}Quem é você e do que você tá falando? {/I}"
    "???" "{i}Eu te dei a chance de parar, mas você não me ouviu.{/i}"
    "???" "{i}Você destruiu meu coração, agora vou destruir algo seu.{/i}"
    "Que exagero de drama..."
    "O que isso significa?"
    stop music fadeout 1.0
    play sound schoolbell
    "..."
    "O sinal da escola toca alto, me tirando dos pensamentos com um susto."
    "Guardo o celular de volta no bolso e tento ignorar o que acabou de acontecer."

    stop music fadeout 2.0
    scene bg living_room
    with wipeleft_scene

    "Foi um dia exaustivo, mas finalmente estou em casa."
    "Será que eu vi a Yuri em algum momento hoje?"
    "Eu devia mandar pelo menos uma mensagem para ela."
    "Pego o celular e digito."
    mc "{i}Desculpa não ter te visto hoje. Como foi a escola?{/i}"
    "..."
    "*bzzt*"
    y "{i}Foi bem, obrigada por perguntar.{/i}"
    mc "{i}Encontrei a Natsuki hoje.{/i}"
    y "{i}O que ela disse?{/i}"
    mc "{i}A gente bateu um papo e ela perguntou se podia ir com a gente no festival.{/i}"
    mc "{i}Eu respondi que sim.{/i}"
    y "{i}Tudo bem.{/i}"
    "Só 'Tudo bem'?"
    "Acho que a conversa acabou por aqui."
    "Deito na cama e fico encarando o teto."
    "Para um primeiro dia de aula, até que não foi tão ruim."
    "Quem sabe este semestre não acabe sendo tranquilo."





    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0








    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

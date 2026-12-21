

label chapter14:


    stop music fadeout 2.0
    scene bg splash2
    with dissolve_scene_half
    pause 2.0

    scene bg bedroom
    with fade
    play music t112

    "*bip* *bip* *bip*"
    mc "Ugh."
    "Deslizo o dedo na tela para desligar o alarme do celular."
    "A luz do sol entra pelas persianas, iluminando o quarto."
    "Junto até o último pingo de força de vontade para me arrastar para fora da cama."
    "Espera aí..."
    "Hoje é o festival!"
    "A lembrança me dá uma injeção instantânea de ânimo."
    "Hoje o dia vai ser incrível!"

    scene bg kitchen
    with wipeleft_scene

    "Com o uniforme limpo e os dentes escovados, começo a preparar o café da manhã."
    "Coloco dois Pop-Tarts na torradeira."
    "Fico imaginando todas as atrações legais que vão ter na escola hoje."
    "Só de pensar nas comidas diferentes que vão vender por lá, meu estômago já ronca."
    "*ding*"
    "Meus dois Pop-Tarts de s'mores ficam prontos."
    "Vou direto pegá-los."
    with vpunch
    mc "Ai, porra!"
    "Quase tenho queimaduras de primeiro grau tentando tirar os doces de lá."
    "Num reflexo rápido, pego os doces pelas pontinhas e solto tudo num prato."
    mc "Hora do banquete."

    scene bg kitchen
    with wipeleft_scene

    "Termino de comer e dou uma olhada no relógio."
    mc "Hora do festival."
    "Pego minhas coisas e saio de casa."

    stop music fadeout 2.0
    scene bg courtyard
    with wipeleft_scene

    "Chego ao pátio onde o festival já está rolando."
    "Parado ali, me dou conta de um detalhe."
    "Em dias de festival, ninguém é obrigado a usar uniforme."
    "Olho ao redor e vejo o pessoal de camiseta, jeans, moletom, legging..."
    "Olho para o meu blazer e me sinto o maior idiota do mundo."
    y "Olá, [player]."
    "Ouço uma voz me chamando."
    show bg courtyard:
        subpixel True
        linear 1.0 xalign 0.5

    "Giro nos calcanhares..."
    play music t6
    show natsuki 1ba zorder 2 at t21
    show yuri 1ca zorder 2 at t22

    "E dou de cara com a Yuri e a Natsuki."
    mc "Ah, me acharam."
    show yuri zorder 3 at f22
    y 1cb "Como foi sua manhã?"
    mc "Foi tranquila."
    mc "Você deve ter saído cedo, Natsuki. Não te vi na casa da Sayori."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 4bw "Ao contrário de certas pessoas, eu acordo cedo de verdade."
    mc "Ei, eu acordei cedo sim!"
    mc "Só me atrasei porque estava tomando café."
    n 4bt "E vestindo esse uniforme?"
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 3cc "Uhuhu."
    mc "É, esqueci que hoje era opcional."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 5by "Ainda é melhor do que te ver de quimono de novo!"
    n 5bz "Ahahaha!"
    mc "Nnn-!"
    "Sinto meu rosto arder de vergonha e olho para a Yuri."
    show yuri zorder 3 at f22
    show natsuki zorder 2 at t21
    y 3cq "E-Eu peço perdão... achei divertido."
    mc "*suspiro*"
    mc "Vocês nunca vão me deixar esquecer isso, né?"
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n "Nunca."
    show yuri 3cd
    "As duas caem na gargalhada às minhas custas."
    mc "Tá, já deu."
    mc "E aí, onde vamos primeiro?"
    n 1bk "Sei lá. Yuri, o que você quer fazer?"
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 3co "Uuuhm... sou péssima para tomar decisões."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 1be "Novidade."
    n 2bt "Bom, já que vocês dois são dois inúteis..."
    mc "Ei!"
    n "Eu decido pra onde a gente vai."
    n 2by "Vem comigo!"

    scene bg courtyard2
    with wipeleft_scene

    show yuri 1ca zorder 2 at t22
    show natsuki 1ba zorder 2 at t21
    "Do outro lado do pátio, montaram várias barracas de brincadeiras."
    "Natsuki aponta para uma barraca em especial."
    show natsuki f21 zorder 3
    n 2bk "Ali!"
    show bg courtyard2:
        subpixel True
        linear 0.5 xalign 1.0

    "Sigo o dedo dela."
    mc "Um tanque de mergulho?"
    "Aproximamo-nos da barraca."
    mc "Você quer entrar num tanque de mergulho?"
    show yuri 1cg
    n 4bp "Eu não, seu tonto!"
    n 4bh "Você!"
    mc "Ah, mas nem a pau."
    n 5by "Por quê? Tá com medinho de se molhar?"
    mc "Tá mais para prefiro continuar seco."
    n 5bi "Você é um sem graça."
    "Ouço uma voz alta às nossas costas."
    b "E aí, gatinha!"
    show yuri 3co
    show natsuki 1bc zorder 2 at t21
    "Me viro e vejo um grupinho de garotos encarando a gente."
    "O sujeito que gritou é o estereótipo perfeito de babaca."
    "Regata apertada pra exibir o bíceps, jeans caído e correntes douradas visivelmente falsas."
    b "Aí, garota Peituda! Por que você não entra no tanque!?"
    "Outro sujeito dá uma risadinha debochada para os amigos."
    "Boy 2" "\"Eu não me importaria nem um pouco de ver essa camisa molhada.\""
    "Não demora para eu cair na real de que estão falando da Yuri."
    "O grupo de babacas racha de rir."
    show natsuki zorder 3 at f21
    n 3br "Ugh, ridículos..."
    n 3bf "[player], você não vai fazer nada?!"
    n "Você não vai deixar esses idiotas falarem assim com a Yuri!"
    n 1bh "Né, Yuri?"
    n 1bc "Yuri..."
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 4cc "..."
    "Yuri está imóvel, paralisada pelo constrangimento."
    mc "Yuri, tudo bem?"
    y 4cb "Podemos ir embora, por favor?"
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 1bb "O quê?! E deixar esses babacas saírem impunes?"
    n "Olha só pra cara deles!"
    "Olho de novo para o bando que continua encarando a gente."
    b "E aí, vão dar um showzinho pra gente ou não!?"
    n 4bh "[player], faz alguma coisa!"
    show natsuki zorder 2 at t21
    "Olho para a Natsuki, possessa de raiva."
    "Depois para a Yuri, completamente pálida e acuada."
    "Depois para os babacas rachando o bico da nossa cara."
    "Vontade de esfregar a cara deles no chão não falta, mas talvez seja melhor ignorar."
    "Devo defender a Yuri?"
    "Será que ela gostaria que eu comprasse essa briga?"

    menu:
        "O que eu faço?"
        "Confrontar os garotos":



            show yuri zorder 1 at thide
            hide yuri
            show natsuki zorder 1 at thide
            hide natsuki
            show bg courtyard2:
                subpixel True
                linear 1.0 xalign 0.0
            "Vou direto na direção do bando."
            mc "Ei, seu otário!"
            y "[player], espere!"
            "O líder do grupo me encara."
            b "Que foi que você disse?"
            "Ficamos cara a cara, a poucos centímetros."
            "Só aí me dou conta de que o cara é quase um palmo mais alto que eu."
            mc "Acho bom você medir as palavras."
            mc "Sua mãe não te deu educação?"
            b "Escuta aqui, seu merdinha, eu acabo com você num segundo."
            b "Vou te quebrar no meio!"
            mc "Pior do que eu fiz com a sua mãe ontem à noite não vai ser."
            "Boy 2" "\"Caralho, mano, tomou de graça!\""
            b "Cala a boca você!"
            "Ele esbraveja para o amigo."
            b "Só vou falar uma vez."
            with vpunch
            "Ele me prensa pelo colarinho da camisa, me puxando para junto dele."
            b "Engole o que falou, ou eu quebro suas pernas..."
            "Sinto uma gota de suor frio escorrer."
            "Tento parecer durão, mas estou falhando miseravelmente."
            b "E aí... vai ser o q--"
            "Ele olha por cima do meu ombro."
            "Grosseiramente, ele me solta e dá dois passos rápidos para trás."
            "Olho para trás e vejo um professor encarando a cena de braços cruzados."
            "O otário me encara mais uma vez."
            b "Você deu sorte dessa vez."
            b "Fica esperto, seu merda."
            "O grupo dá meia-volta e cai fora."
            show yuri zorder 3 at f22
            show natsuki zorder 2 at t21
            y 3co "[player]! Você está bem?"
            show yuri zorder 2 at t22
            show natsuki zorder 3 at f21
            n 1bl "Mandou muito!"
            mc "Tô bem, valeu."
            mc "Eles não vão incomodar mais."
            n 1bd "Aquilo foi a coisa mais insana que você já fez!"
            show natsuki zorder 2 at t21
            show yuri zorder 3 at f22
            y 3cv "Eu não vi graça nenhuma..."
            y 3ct "Você podia ter se machucado gravemente."
            show yuri zorder 2 at t22
            show natsuki zorder 3 at t21
            n 4bc "Relaxa, Yuri, ele tá inteiro."
            "Só estou aliviado de não ter levado uma bolacha na cara."
            "Aí sim meu dia estaria arruinado."
            "Tomara que a gente consiga aproveitar o resto do dia agora."
            mc "Não se preocupe, Yuri. Eles não vão encher o saco tão cedo."
        "Ignorar os garotos":



            "Prefiro não tomar uma surra hoje."
            show yuri zorder 3 at f22
            y 3co "[player]... eu realmente acho que confronto não é uma boa ideia."
            show yuri zorder 2 at t22
            show natsuki zorder 3 at f21
            n 4bb "Yuri, para de medo! Você tem que se defender."
            n "Como sua amiga, não vou ficar parada vendo esses idiotas mexerem com você!"
            mc "A Yuri tem razão, Natsuki."
            n 1bk "Hã?"
            mc "Dar atenção é tudo o que eles querem."
            mc "Se a gente ignorar, eles vão embora."
            mc "Não entra no jogo deles, senão eles ganham."
            n 5bg "Uuuuh..."
            n "Tá..."
            n 5bq "Você tem razão."
            mc "Eu sei."
            "Dou um sorriso tranquilo para as duas."
            show yuri zorder 3 at f22
            show natsuki zorder 2 at t21
            y 1cs "Obrigada, [player]."
            y "É muito sensato da sua parte."
            b "Qual é, gatinha! Não vai mostrar o que tem por baixo desse casaco!?"
            show yuri zorder 2 at h22
            y 3co "..."
            show natsuki zorder 3 at f21
            n 4bb "Ah, agora eu vou lá!"
            mc "Não, você não vai."
            n "Mas--!"
            mc "Não."
            n 4bi "..."
            n 5bq "Tá bom!"
            n 5bb "Bom, se a gente não vai dar uma surra neles, por que ainda estamos parados aqui?"
            "Ela tem toda razão."
            "É melhor dar o fora daqui. Ainda tem muito festival para aproveitar."


    scene bg courtyard2
    with wipeleft_scene

    "Ainda bem que aquilo se resolveu."
    "Ouço a barriga da Natsuki roncar alto."
    mc "Fome?"
    show natsuki zorder 3 at f21
    n 1bk "Eu tô sempre com fome."
    mc "E você, Yuri?"
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 1cf "Acho que aceitaria beliscar algo."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 1bz "Que bom que você continua a mesma, Yuri."
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 1ch "O que você quer dizer com isso?"
    show natsuki zorder 3 at f21
    show yuri zorder 2 at t22
    n "Ehehe!"
    n 2bd "De qualquer forma--"
    mc "De qualquer forma."
    n 2bk "Hã?"
    mc "Você falou 'de qualquer formas' no plural. O certo é no singular."
    mc "É uma expressão adverbial, não flexiona..."
    n 4bw "Cala a boca, seu nerd!"
    n "Não vim aqui pra assistir aula!"
    n 4bt "Tô com fome, vamos achar algo pra comer logo."
    "É, essa tentativa de pagar de intelectual falhou feio."
    mc "Tá bom..."

    scene bg courtyard
    with wipeleft_scene

    "Voltamos para a área central do pátio."
    mc "Tanta opção..."
    "Corro os olhos pelas barraquinhas."
    "Tem de tudo: macarrão, pizza, doces, até lula frita."
    mc "O que vocês acham?"
    show natsuki 1bk zorder 2 at t21
    show yuri 3ce zorder 2 at t22
    "Viro o rosto e vejo as duas completamente vidradas numa barraca."
    "Elas parecem em transe, de boca aberta."
    "Sigo a direção dos olhos delas e descubro a fonte do transe."
    mc "Chocolate?"
    show natsuki zorder 3 at f21
    n 1bc "É ali mesmo."
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 3cf "Concordo. Gostaria muito de conferir as opções daquela barraca."
    mc "Beleza, vamos lá."
    show natsuki zorder 1 at thide
    hide natsuki
    show yuri zorder 1 at thide
    hide yuri
    show bg courtyard:
        subpixel True
        linear 1.0 xalign 1.0

    "Caminhamos até a barraca."
    "Uma garota de tranças ruivas e óculos de armação grossa toma conta do balcão."
    show natsuki zorder 2 at t11
    n 4bh "Oi, Amy."
    "Pelo visto, o nome dela é Amy."
    "O tom seco da Natsuki faz parecer que as duas são inimigas mortais."
    o "Oi, Natsuki! Que bom te ver de novo!"
    "O tom da Amy é o oposto exato."
    "A animação dela faz parecer que são melhores amigas."
    n 4bf "E o que você tem feito da vida?"
    o "Ah, tenho feito bastante trabalho voluntário no abrigo de animais ultimamente!"
    "Poxa, que garota legal."
    "Natsuki se aproxima do meu ouvido."
    n 5bq "{i}Eu detesto essa garota com todas as minhas forças.{/i}"
    mc "Ué, por quê?"
    o "Gostaram de alguma coisa?"
    "Natsuki ignora minha pergunta."
    "Yuri e Natsuki cercam a mesa de doces como leões encarando a presa."
    "Elas começam a apontar para tudo o que querem."
    "Eu bem que preferia uma comida de verdade."
    mc "Ei, se importam se eu deixar vocês aqui um segundo para ir buscar uma fatia de pizza?"
    n 4bc "Tanto faz, vai lá."
    "Beleza então."
    "Dou no pé."

    scene bg courtyard
    with wipeleft_scene

    mc "Duas fatias, por favor."
    "Pego minhas fatias de pizza de pepperoni."
    "Quase babo no prato, vendo a gordurinha brilhando."
    "Hora de comer."
    "Agora é hora de voltar para onde as garotas ficaram."
    "No caminho de volta, acabo me esbarrando com uma figura bem conhecida."
    show monika 1b zorder 2 at t11
    m "Oiê, [player]."
    "E eu jurando que teria um dia tranquilo."
    mc "O que você quer?"
    m 2d "Faz semanas que a gente não se vê e é assim que você me recebe?"
    "Em vez de responder, dou uma mordida na minha pizza, deixando um silêncio incômodo no ar."
    m 2n "Nós não nos despedimos da melhor forma..."
    mc "Uhum."
    m 1g "[player], por favor... podemos deixar o passado de lado só por um instante?"
    mc "*suspiro*"
    mc "Tá bom."
    m "Eu queria saber como está a Sayori... o que aconteceu com ela."
    "Sayori?"
    "Suponho que, apesar de tudo o que rolou, a Monika e a Sayori ainda fossem amigas."
    "Ela provavelmente está tão preocupada com ela quanto eu."
    "Mesmo não engolindo muito a Monika, me sentiria péssimo se não contasse a verdade sobre a Sayori."
    mc "Ela está no hospital."
    mc "Em coma..."
    show monika 1o
    "Minha voz falha um pouco ao dizer as palavras."
    "O semblante da Monika desmorona, mas ela permanece em silêncio."
    "Talvez ela realmente se importe com as amigas afinal de contas."
    m 1r "Sinto muito..."
    mc "Tudo bem."
    mc "Não dá para mudar o que aconteceu."
    "Monika se recompõe, voltando àquela postura centrada de costume."
    m 2f "Obrigada por me avisar, [player]."
    m "Eu preciso ir."
    mc "Ir pra onde?"
    m 2d "Recrutar novos membros para o clube."
    mc "Novos membros?"
    m "A coordenação disse que este festival é minha última oportunidade. Se eu não conseguir membros hoje, o Clube de Literatura será fechado."
    "Eu devia me sentir mal por ela, mas não sinto nada."
    "Será que fiquei completamente insensível?"
    "Afinal, a culpa de o clube ter acabado antes foi da própria Monika."
    "Ainda assim, ouvir aquilo me faz ponderar se fui eu quem desencadeou tudo ao entrar lá."
    "Sem mais nada a dizer, a Monika se vira e se afasta."
    show monika zorder 1 at thide
    hide monika
    "Que encontro bizarro."
    "Com a escola inteira aqui, fui esbarrar logo com a Monika."
    show bg courtyard:
        subpixel True
        linear 1.0 xalign 1.0

    "Caminho de volta até onde deixei as garotas, segurando minha pizza já morna."
    show natsuki zorder 3 at f21
    show yuri 3ce zorder 2 at t22
    n 4bc "Até que enfim!"
    n "Já estava achando que você tinha largado a gente aqui!"
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 3ch "Natsuki, o [player] jamais faria algo assim."
    mc "A fila da pizza estava gigantesca."
    "Olho para as mãos delas."
    "Ambas carregam sacolinhas cheias de chocolates."
    mc "Caramba, é muito chocolate."
    "A barraca vai ficando cada vez mais movimentada à medida que os alunos se juntam."
    o "Sejam bem-vindos, pessoal!"
    o "Toda a renda arrecadada hoje será doada para ONGs de resgate e tratamento de animais doentes!"
    "Nossa, que garota legal."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 5bq "Urgh, olha só pra cara dela..."
    n 5br "Que nojo."
    "Ainda não sei de onde vem todo esse rancor da Natsuki com a Amy, mas prefiro não arriscar perguntar."

    scene bg courtyard2
    with wipeleft_scene

    show yuri 1ca zorder 2 at t22
    show natsuki 1ba zorder 2 at t21
    "Atravessamos o pátio mais uma vez procurando uma mesa livre."
    "No trajeto até aqui, acabei devorando minha fatia triangular de pizza."
    "Encontramos uma mesa bem debaixo da imensa cerejeira."
    show natsuki zorder 2 at s21
    show yuri zorder 2 at s22
    "Mais uma vez, essa árvore me faz pensar na [name]."
    "Será que a nossa vai crescer tanto assim um dia?"
    "Natsuki e Yuri começam a abrir os pacotes de chocolate."
    mc "Vocês sabem que exagerar no açúcar só vai dar uma queda violenta de energia depois, né?"
    show yuri zorder 3 at f22
    y 1cf "Ah, não se preocupe, [player]... eu pretendo comer apenas um pouco."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 4bt "Aham, tá, esse chocolate nem vai fazer cócegas."
    n 4bd "Açúcar nem dá queda de energia de verdade."
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 1ch "E quais seriam as suas fontes científicas para afirmar algo assim?"
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 1bk "Apenas confie em mim."
    "Decido ignorar a teoria sem pé nem cabeça da Natsuki."
    "Reparo num pedaço de papel sobressaindo da bolsa da Natsuki."
    mc "O que é aquilo ali?"
    n 1bu "Er..."
    n 1bm "Um poema."
    mc "Posso ler?"
    n 4bh "Não!"
    mc "Por que não?"
    n 4bq "Você... nem vai gostar."
    mc "Você disse exatamente a mesma coisa da última vez."
    n 5bn "..."
    n 5bq "Urgh, tá bom!"
    "Ela faz um gesto desdenhoso com a mão."
    "Puxo a folha da bolsa dela e desdobro o papel."
    show natsuki zorder 2 at t21
    show yuri 3ce zorder 3 at f22
    "Yuri se inclina para perto do meu ombro para acompanhar a leitura."
    call showpoem (poem_n69) from _call_showpoem
    stop music fadeout 2.0
    play music t6
    "Pelo visto, a escrita da Natsuki continua com a mesma essência."
    "Simples, mas surpreendentemente marcante."
    "Este poema parece falar sobre o futuro."
    mc "Vocês duas têm planos para quando a escola acabar?"
    y 4cb "..."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 4bq "Er..."
    n 4bh "Mais ou menos."
    mc "Entendi. Eu também não faço a menor ideia."
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 3co "Pensar no futuro é algo aterrorizante... e mesmo assim, todos insistam em nos pressionar sobre isso o tempo todo."
    y "Dizem para não nos preocuparmos, mas se não pensarmos nisso, como estaremos preparados?"
    y 3cp "O tempo avança impiedosamente, o futuro se aproxima sem trégua e..."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 3be "Yuri, respira!"
    n 1bc "Eu provavelmente vou tentar uma faculdade como qualquer pessoa normal."
    mc "Já sabe em qual área?"
    n 2bz "Gastronomia, óbvio."
    n 2bl "Sou boa nisso e é o que eu amo fazer."
    n "Se eu puder ganhar a vida fazendo o que amo, vai ser perfeito."
    "Que inveja da Natsuki por já ter um rumo definido."
    "Eu continuo totalmente perdido."
    mc "E você, Yuri?"
    mc "O que pretende fazer?"
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y 3cv "Quem dera eu pudesse viver de algo que realmente amo..."
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 1bk "Ué, e do que você gosta?"
    show natsuki zorder 2 at t21
    show yuri zorder 3 at f22
    y "..."
    y 3ct "De ler..."
    "Yuri sussurra, quase acanhada por admitir um hábito tão simples."
    mc "Por que você não escreve um livro?"
    mc "Vira escritora."
    y 3cf "Uma escritora?"
    show yuri zorder 2 at t22
    show natsuki zorder 3 at f21
    n 1bd "Isso seria demais, Yuri!"
    n "Você podia até ficar famosa!"
    show natsuki 1ba zorder 2 at t21
    show yuri zorder 3 at f22
    y 3co "Famosa?"
    y "E-Eu não acho que lidaria bem com isso..."
    mc "E se você usasse um pseudônimo?"
    mc "Publicar sob um nome artístico, sem expor sua identidade."
    mc "Você escreve incrivelmente bem, Yuri. De longe a melhor escritora que eu conheço."
    mc "Seria um desperdício enorme ignorar um talento desses."
    mc "E hoje em dia, com a internet, publicar trabalhos independentes é muito acessível."
    y 1ch "S-Suponho que... você tenha razão."
    mc "Claro que tenho."
    "Me recosto na cadeira, mais relaxado."
    "Falar sobre o futuro nem sempre é confortável, mas é inevitável."
    "O que será de nós depois da formatura?"
    "Para onde a vida vai nos levar?"
    "Será que a Yuri e eu continuaremos juntos?"
    "Não faço ideia do que vem pela frente."
    "Mas enquanto ela fizer parte do meu futuro, sei que ficarei bem."

    scene bg courtyard2
    with wipeleft_scene

    show natsuki 1ba zorder 2 at t21
    show yuri 1ce zorder 2 at t22
    "Os tons alaranjados do fim de tarde tomam o céu enquanto elas conversam sobre assuntos aleatórios."
    "Eventualmente, Natsuki se levanta."
    show natsuki zorder 3 at f21
    n 1bm "Eu preciso ir andando pra casa."
    n "Foi..."
    n 5bq "Foi... legal passar o dia com vocês."
    mc "A gente também adorou passar o dia com você, Natsuki."
    n 4by "Urgh, que melação!"
    show yuri zorder 3 at f22
    y 1cd "Uhuhuhu."
    "Nós rimos juntos."
    "Aquele tipo de risada franca que só surge quando estamos cercados de bons amigos."
    "Um daqueles instantes preciosos que ficam gravados na memória para sempre."
    "Uma lembrança que a gente deseja congelar por mais alguns minutos."
    "Mas nós nos despedimos e logo a Natsuki se perde no meio da multidão."
    show natsuki zorder 1 at thide
    hide natsuki
    show yuri 1ca zorder 2 at t11
    "Agora resta apenas nós dois sob a copa da grande cerejeira."
    y 1cb "Eu me diverti imensamente hoje, [player]."
    mc "Eu também."
    "A luz quente do entardecer bate suavemente no meu rosto."
    "O movimento no pátio diminuiu bastante, restando apenas pequenos grupos espalhados."
    mc "Vamos caminhando para casa?"
    "Yuri me presenteia com um sorriso radiante."
    y 1cc "Vamos."

    stop music fadeout 2.0
    scene bg yuri_house_afternoon
    with wipeleft_scene
    play music t107

    show yuri 1ca zorder 2 at t11
    mc "Acho que nos despedimos por aqui."
    y 1cb "Sim... uma noite tranquila de sono será maravilhosa depois de um dia agitado."
    mc "Com certeza. Eu só quero cair na cama."
    mc "Te vejo amanhã."
    y 1cf "Minha consulta de acompanhamento é amanhã, correto?"
    mc "Isso. O Dr. Lankton só quer avaliar sua adaptação com a medicação."
    y 3cv "Compreendo..."
    "Yuri sempre transparece um leve nervosismo ao falar do Dr. Lankton."
    "Mas o progresso dela tem sido excelente. Ela nem apresentou efeitos colaterais visíveis."
    y 3cs "Boa noite, [player]."
    show yuri zorder 1 at thide
    hide yuri
    "Ela me concede um selinho carinhoso nos lábios antes de se recolher para dentro de casa."
    mc "Boa noite..."

    scene bg residential_night
    with wipeleft

    "Os últimos raios de sol desaparecem por completo."
    "Caminho em silêncio pela calçada sob a luz fraca dos postes."
    "Observo os grãos de poeira dançando nos feixes amarelados de luz."
    "Meus passos travam involuntariamente diante da casa da Sayori."
    "Um aperto conhecido me toma o peito."
    "A luz da janela do quarto da Sayori está acesa."
    "Uma fração ingênua de mim deseja que seja ela."
    "Quem sabe ela não despertou e voltou para casa em segurança?"
    mc "*suspiro*"
    "Meu hálito quente se transforma numa névoa densa ao ar livre."

    scene bg residential_night2

    "A última luz acesa na casa da Sayori se apaga repentinamente."
    "Fico ali, imóvel na penumbra, sob o brilho solitário do poste."
    mc "*suspiro*"
    "Solto mais um suspiro."
    mc "É melhor eu entrar antes que pegue um resfriado."
    "Apresso o passo rumo à minha casa para finalmente descansar."



    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0








    scene bg bedroom
    with dissolve_scene_half
    play music t112

    "Uma luz suave invade a janela, me despertando."
    "Sinto minhas pálpebras pesadas antes de conseguir abri-las por completo."
    "Estico a mão para alcançar o celular no criado-mudo."
    "Sábado, 9:42."
    mc "Ugh..."
    "Espio através da janela."
    "Nuvens escuras e densas vão cobrindo o céu."
    "Parece que uma tempestade vem vindo por aí."
    "Saio da cama e dou início ao dia."

    scene bg living_room
    with wipeleft_scene

    "Me jogo no sofá da sala."
    "Fico algum tempo apreciando o silêncio da casa vazia."
    "Sempre tão vazia..."
    "*Bzzt*"
    mc "Hã?"
    "Pego o celular para checar a notificação."
    "É uma mensagem da Yuri."
    y "{i}Teria algum problema se eu já fosse para a sua casa?{/i} "
    "Digito uma resposta rápida."
    mc "{i}Sem problemas, pode vir.{/i} "
    "Largo o celular de lado e permaneço ali, prostrado no sofá."
    "Um tédio absoluto."
    "Torço para que a Yuri chegue logo e traga alguma vida para este ambiente."

    scene bg living_room
    with wipeleft_scene

    "Pelos vinte minutos seguintes, continuo encarando o teto."
    play sound doorbell
    "O som da campainha quebra o silêncio."
    "Deve ser a Yuri."
    "Levanto-me com preguiça e vou até a entrada."

    scene bg entrance
    with wipeleft_scene

    "Abro a porta."
    show yuri 1ca zorder 2 at t11
    "Yuri me aguarda no hal."
    mc "E aí, tudo certo?"
    y 1cb "Boa tarde, [player]."
    y "Pronto para ir?"
    mc "Deixa eu só checar se estou com a carteira."
    show yuri 1ce
    "Dou um tapa no bolso traseiro da calça."
    mc "Tudo certo. Vamos nessa."
    "Yuri e eu saímos juntos rumo ao consultório do psiquiatra."

    stop music fadeout 2.0
    scene bg waiting_room
    with wipeleft_scene
    play music t108

    d "Olá, vocês dois!"
    show yuri 1ca zorder 2 at t22
    d "Sejam bem-vindos de volta!"
    "Ele nos recebe com seu entusiasmo costumeiro."
    "Não é o tipo de postura solene que se espera de um psiquiatra."
    "Cumprimento-o com um aperto de mão firme."
    "Em seguida, ele estende a mão para a Yuri e os dois se cumprimentam."
    d "Bom, vamos entrando?"
    "Ele abre a porta do consultório e faz um gesto gentil para entrarmos."

    scene bg office
    with wipeleft_scene

    show yuri 1ce zorder 2 at t22
    "Caminhamos até o sofá e nos acomodamos."
    show yuri zorder 2 at d22
    "Como de costume, o Dr. Lankton se senta na poltrona à nossa frente."
    d "Bom, como vocês sabem, esta é apenas uma consulta de acompanhamento."
    d "Só quero me certificar de que a medicação está surtindo efeito, que está tudo bem, e assim por diante."
    y 3ch "Tudo bem."
    "Yuri se ajeita no assento, demonstrando inquietação."
    "Que estranho. Depois de tanto tempo, imaginei que ela já estivesse completamente à vontade com o Dr. Lankton."
    d "Acredito que devamos começar pela pergunta mais fundamental:"
    d "Você tem tido episódios de automutilação, Yuri?"
    show yuri 3ct
    "Ela nega com a cabeça."
    y "N-Não..."
    d "Excelente."
    "Ele faz uma anotação em seu bloco."
    d "E creio que o ano letivo já tenha sido retomado, correto?"
    "Yuri concorda com um leve aceno de cabeça."
    y "Sim."
    d "E como foi este retorno na primeira semana?"
    y 3cv "Foi normal."
    "Ele continua observando a Yuri fixamente."
    d "Apenas... {i}\"normal\"{/i}?"
    y 3co "Sim..."
    "Tem algo errado aqui."
    "Mesmo levando em conta que a Yuri é reservada, essas respostas mono-silábicas soam antinaturais."
    "Parece que cada palavra está sendo arrancada à força."
    "O Dr. Lankton se inclina para a frente, analisando a postura da Yuri."
    "Após um instante, ele se reencosta na poltrona."
    "Ele passa os olhos pelo bloco, ajusta os óculos no rosto e volta a olhar para ela."
    d "Os alunos na escola têm tratado você bem, Yuri?"
    y 3cn "O... o que o senhor quer dizer?"
    d "Apenas perguntando sobre o comportamento do pessoal ao seu redor."
    d "Eles são amigáveis? Você tem feito amigos?"
    d "Esse tipo de coisa."
    y 3ch "Eles são... gentis..."
    "O Dr. Lankton sustenta o olhar por mais alguns segundos antes de voltar a anotar no bloco."
    "Será que a Yuri não vai mencionar o incidente com aqueles garotos?"
    "Talvez ela ache que não é importante."
    "Ou talvez seja crucial."
    "Yuri está agindo de forma estranha, até mesmo para o histórico dela."
    "Mas será que cabe a mim intervir?"
    "Afinal, sou apenas um acompanhante nas consultas deles."
    "Mas sinto que o médico tem o direito de saber toda a verdade."

    menu:
        "Preciso falar."
        "Falar sobre o grupo de garotos.":


            "Espero que a Yuri não se zangue comigo por trazer isso à tona."


    mc "Bom... teve uma situação chata ontem."
    show yuri 3cp
    d "Como assim?"
    "Ele se inclina na ponta da poltrona."
    "Yuri vira o rosto bruscamente em minha direção."
    "Vejo uma fagulha de pânico em seu olhar."
    "Talvez eu não devesse ter tocado no assunto."
    "Mas agora que soltei, não há como voltar atrás."
    mc "Não foi nada de outro mundo, na verdade."
    mc "Apenas um grupo de garotos imaturos falando bobagens."
    "O Dr. Lankton apoia a caneta nos lábios, pensativo."
    "Após um breve silêncio, ele finalmente se pronuncia."
    d "E de que maneira essa situação fez você se sentir, Yuri?"
    y 3cn "Ahhh..."
    "Vejo de relance as mãos dela tremerem."
    show yuri 1co
    "Ela as pressiona contra o colo numa tentativa inútil de disfarçar."
    d "Você pode ser honesta comigo. Não vou julgá-la nem mudar meu conceito sobre você."
    y 1cv "Eu fiquei... me senti..."
    y 1ct "Com raiva."
    y "Envergonhada..."
    y 1cv "Triste..."
    y "Havia uma profusão de sentimentos conflitantes."
    y "Foi como se um abalo devastador tivesse atingido e sacudido os alicerces do meu ser."
    y "E pequenos tremores secundários continuassem a me desestabilizar em seguida."
    y 3cw "..."
    "Yuri respira fundo na tentativa de ordenar a mente."
    d "..."
    "O médico permanece em silêncio absoluto."
    y 1cu "Mas então... o [player] interveio."
    y "Ele nos tirou daquela situação angustiante."
    y 1cs "E sou imensamente grata por isso."
    "Ela envolve minha mão e me oferece um sorriso singelo."
    d "Compreendo..."
    "O Dr. Lankton passa os olhos pelas páginas anotadas."
    d "É importante saber disso."
    d "Entendo que o ambiente escolar possa ser desafiador, e sei como os jovens conseguem ser cruéis às vezes, mas..."
    d "Acredito que, contanto que vocês permaneçam unidos, não há obstáculo capaz de deter vocês."
    d "Ele abre um sorriso largo e contagiante para nós dois."
    d "Pois bem, mudando de assunto."
    d "Como está o andamento da sua medicação?"
    d "Se a memória não me falha, a sua receita precisa de renovação em breve, correto?"
    "Ele folheia os prontuários sobre a mesa para confirmar."
    y 1ch "Sim... correto."
    d "Ótimo. Já enviei a autorização para a farmácia, então você pode retirar os remédios quando for conveniente."
    "Com um movimento deliberado, ele consulta o relógio de parede."
    d "Pois bem..."
    "Ele junta as palmas das mãos."
    d "Acredito que cobrimos tudo por hoje! Ficou alguma dúvida?"
    show yuri 1cf
    "Yuri e eu nos entreolhamos."
    mc "Não, acho que está tudo esclarecido."
    d "Excelente!"
    d "Fiquem à vontade para entrar em contato quando quiserem agendar o próximo retorno."
    "Com isso, ele nos acompanha cordialmente até a saída."

    stop music fadeout 2.0
    scene bg yuri_house_interior
    with wipeleft_scene
    play music t105

    "Chegamos à casa da Yuri."
    mc "Bom, eu diria que até que correu bem."
    mc "O que você achou, Yuri?"
    show yuri 4cb zorder 2 at t11
    y "..."
    mc "Yuri... tá tudo bem?"
    "Ela tem agido de um jeito meio estranho ultimamente."
    "Ou melhor, mais estranho que o habitual."
    y 3cv "Eu estou bem."
    "Bem?"
    "Quando uma garota diz que está 'bem', geralmente as coisas estão no exato oposto disso."
    "Inconscientemente, dou um passo na direção dela."
    show yuri 4cc
    "Mas Yuri recua como um animal acuado numa gaiola."
    "Contudo, o espaço acaba, e fico a poucos centímetros de distância dela."
    "Yuri é apenas um pouco mais baixa que eu, o que facilita encararmos um ao outro."
    "Ainda assim, ela se nega a sustentar o meu olhar."
    "Ela hesita e abre os lábios devagar."
    show yuri 4cd
    y "Eu..."
    y "E-Eu..."
    mc "Respire, Yuri."
    mc "Tome um momento para organizar os pensamentos."
    y 3cw "*inspira fundo*"
    "Um gesto que vi ela repetir inúmeras vezes."
    "Finalmente ela reúne coragem para se pronunciar."
    stop music fadeout 5.0
    y 3ct "Eu vou trancar a matrícula na escola."
    mc "..."
    "..."
    "O quê?"
    "Trancar a escola?"
    "Ela só pode estar de brincadeira."
    mc "Pára tudo. Volta a fita."
    mc "Você vai fazer o quê?"
    "Um tom nítido de irritação escapa na minha voz."
    y 3cv "É exatamente por isso que eu não queria lhe contar."
    y "Eu sabia que você ficaria chateado."
    mc "Espera... há quanto tempo você está escondendo isso de mim?"
    y "Já faz algum tempo..."
    "Sinto uma mistura amarga de decepção e fúria me dominar."
    "A ideia de a Yuri ter escondido algo tão sério de mim me fere profundamente."
    mc "Por que só está me contando isso agora?"
    y 3ct "Eu não queria preocupar você..."
    mc "Yuri, a minha vida gira em torno de me preocupar com você!"
    play music t104
    show yuri 3cn
    "O rosto dela se contorce em mágoa, como se eu tivesse acabado de agredi-la."
    y 3co "Eu não sabia que eu era um fardo tão pesado para você..."
    y 3cr "Alguém de quem você é obrigado a cuidar o tempo todo..."
    mc "Não foi isso o que eu quis dizer!"
    y 3cg "Eu detestaria ser um peso na sua vida, [player]."
    mc "Eu não disse nada disso!"
    y 3ct "Acho que eu simplesmente sou incapaz de cuidar de mim mesma."
    y 3co "Afinal, sou apenas a garota cheia de cicatrizes nos braços."
    y "A garota sem amigos, que só tem palavras rabiscadas no papel."
    y 1cn "Eu sou inútil..."
    mc "Não, Yuri! Você não é inútil!"
    y 1cr "Então me explica por que você sente a necessidade de controlar cada passo da minha vida, todo segundo em que estou acordada!"
    mc "Não desconta em mim os segredos que você escondeu!"
    mc "Olha... estamos perdendo o controle da conversa."
    mc "Voltando ao ponto principal: você não pode trancar a escola."
    y "E por que não?"
    mc "Você... você simplesmente não pode fazer isso!"
    y "Esta decisão não cabe a você tomar."
    mc "Mesmo assim, continua sendo uma péssima ideia!"
    y 1co "Você simplesmente não compreende..."
    mc "Esse é o problema! Você nunca me conta nada!"
    mc "Tá, me responde uma coisa então."
    mc "Por que você quer trancar a escola?"
    mc "Suas notas são excelentes!"
    y 3cn "Isso não tem nada a ver com as minhas notas!"
    mc "..."
    mc "É por causa daqueles garotos de ontem?"
    mc "Eu falei para você não ligar para eles!"
    "A irritação transborda na minha voz a cada palavra."
    y 3cv "Não é só por causa disso..."
    y "É que..."
    mc "O que é, Yuri?"
    y 3co "Eu não posso contar."
    mc "Chega! Chega de esconder segredos um do outro!"
    mc "Me conta logo o que está acontecendo!"
    y 4cb "E-Eu não quero falar sobre isso!"
    "..."
    "Não..."
    "Lutei tanto para me aproximar dela e, mais uma vez, ela ergue seus muros para me afastar."
    show yuri 4cc
    with vpunch
    mc "Droga, Yuri!"
    "Minha cabeça está fervendo."
    "Não sei mais o que fazer."
    "Se eu permitir que ela se isole agora, talvez nunca mais consiga sair desse abismo."
    mc "Apenas me diga o que está te atormentando!"
    y "Eu... eu... eu não posso!"
    "Sinto meu sangue ferver."
    mc "Por favor, para de rejeitar a minha ajuda!"
    y 3cn "Por favor... não faça isso..."
    mc "Fazer o quê?!"
    mc "Ajudar você?!"
    mc "Ouvir você?!"
    mc "Buscar ajuda médica de verdade para lidar com você e todos os seus problemas?!"
    y 3co "..."
    mc "Tudo o que eu faço, Yuri..."
    mc "...é unicamente por você."
    y "..."
    "Yuri nega com a cabeça enquanto tenta em vão conter as lágrimas."
    y 3cn "Eu nunca pedi por isso!"
    mc "Não pediu por isso?"
    mc "Claro, Yuri..."
    mc "Como fui esquecer?"
    mc "Eu sou só o cara que veio atrás de você, invadiu a sua casa e se meteu na sua vida sem ser convidado."
    y 3cp "Não é assim!"
    mc "Então é como, afinal?!"
    y 3co "Eu..."
    y "Eu não sei..."
    mc "Por favor, para de dizer isso!"
    mc "Você tem que saber alguma coisa!"
    "Esta discussão está nos destruindo sem chegar a lugar nenhum."
    "Minhas mãos tremem descontroladamente de adrenalina."
    "Sinto a raiva pulsar em minhas têmporas."
    "Eu preciso continuar pressionando."
    "Foi exatamente isso o que aconteceu quando a surpreendi se cortando pela primeira vez."
    "Ela tentou me repelir com todas as forças."
    "Não posso deixá-la arruinar a própria vida."
    "Vejo de relance meu reflexo no vidro da janela."
    "Uma imagem tomada pela fúria me encara de volta."
    "O que vejo em mim me causa náuseas."
    "Aqui estou eu, descarregando gritos sobre a garota que eu jurava amar."
    stop music fadeout 5.0
    y 3cn "[player]...?"
    "A voz franzina da Yuri me traz bruscamente de volta à realidade."
    "Ela já não está mais alterada."
    "Na verdade, seu tom é um sussurro quase inaudível."
    y "Eu não quero ver a gente destruindo tudo assim..."
    y "Eu..."
    y "Eu amo você..."
    play music t101
    "Amor."
    "Ouvi essa palavra tantas vezes nos últimos meses."
    "Ouvi sair dos lábios da Yuri..."
    "Da minha própria boca..."
    "E da minha melhor amiga..."
    "Sinto que a repetição esvaziou qualquer significado que ela pudesse ter."
    mc "Se você me amasse de verdade, me diria o que há de errado."
    y 3ct "Se você confiasse em mim... me daria tempo."
    mc "...Eu já nem sei mais em quem confiar."
    "Sinto o gosto amargo do veneno escorrendo dos meus lábios."
    "É doloroso, mas cruelmente libertador despejá-lo."
    "Uma lágrima pesada escorre pela bochecha da Yuri."
    y "Todas as memórias que construímos..."
    y "As histórias que confidenciamos..."
    y "O tempo que dedicamos..."
    y "Acho que até mesmo a paixão mais intensa termina em ruínas frias."
    "Encaro-a fixamente nos olhos."
    "As janelas da alma, como ela costumava chamar."
    mc "No fim das contas... foram só memórias agridoces."
    "Sinto-me um completo fracasso."
    mc "Depois de tudo o que fiz por você... você continua sem confiar em mim."
    show yuri 4cb
    "Ver a postura destruída da Yuri só dilacera ainda mais meu peito."
    "É uma tortura vê-la assim."
    "Então por que não consigo simplesmente parar?"
    "Agora é a minha voz que sai num fio quase inaudível."
    mc "Por que você se recusa a se abrir com as pessoas?"
    y 4ca "Você não viu as mensagens..."
    mc "..."
    mc "Que mensagens?"
    y 4cb "..."
    mc "Que mensagens, Yuri?!"
    y "As... as que todos na escola viram..."
    mc "..."
    "Tento juntar as peças na minha cabeça."
    "Dias atrás..."
    "O garoto na sala de aula abafando a risada ao ler um texto longo no celular."
    "As duas garotas cochichando alto no fundo..."
    "Elas comentavam indignadas sobre alguém exposto numa mensagem."
    "Mas o que diabos diziam essas mensagens?"
    "Eu preciso descobrir."
    "Volto o olhar para a Yuri."
    "Seu olhar está completamente opaco, sem vida."
    "E eu preciso tomar uma decisão agora."
    stop music fadeout 2.0

    menu:
        "Pressionar o assunto":

            mc "Yuri, você precisa me dizer o que estava escrito nessas mensagens."
            y 3co "Eu não posso..."
            mc "Droga, Yuri! Você não facilita em nada!"
            "A cada tentativa de me reaproximar, ela ergue uma barreira maior."
            mc "Isso é uma loucura!"
            mc "Como posso ajudar se você se recusa a dizer o que há de errado?!"
            "O que poderia estar gravado naquelas mensagens para fazê-la querer abandonar a escola?"
            y 3cv "Você se arrepende de ter se apaixonado por mim, [player]?"
            mc "..."
            "A pergunta me atinge como um golpe desferido do nada."
            "Ainda assim, as palavras amargas brotam da minha garganta."
            mc "Não..."
            y 3ct "..."
            mc "Só me arrependo de ter acreditado que você me amava de verdade."
        "Deixar o assunto pra lá":


            "Não consigo mais continuar com isso."
            "Ela se nega veementemente a me deixar entrar em seu mundo."
            "Ergueu muralhas tão altas ao redor de si que não tenho forças para derrubar."
            "Pela segunda vez em questão de meses, sou tomado por uma impotência devastadora."
            "Se ao menos existisse uma palavra capaz de traduzir o abismo no meu peito..."
            mc "Eu não aguento mais isso."
            y 3ct "O que você quer dizer com isso...?"
            mc "Nossa relação virou cacos de vidro, Yuri."
            mc "Às vezes é menos doloroso deixar os cacos no chão do que se retalhar tentando juntá-los."



    "Yuri fica completamente estarrecida com o que acabei de dizer."
    "Seus olhos transbordam instantaneamente."
    "As lágrimas não apenas escorrem..."
    "Elas desabam em torrentes."
    y 4cc "Vá embora..."
    "..."
    mc "O quê?"
    y "Vá embora, [player]."
    "O tom permanece trêmulo e frágil, mas carrega uma ordem irredutível."
    mc "Então é assim que termina...?"
    y "Por favor... apenas vá."
    "Não pronuncio mais uma única palavra."
    "Não sobrou absolutamente nada a ser dito."
    "Apenas a encaro por mais alguns segundos congelados."
    "Guardo a imagem dos seus longos cabelos roxos, da sua silhueta e dos seus olhos lilases."
    "Olhos tom de lavanda que, mesmo encharcados e avermelhados pelo choro, ainda atravessam a minha alma."
    show yuri zorder 1 at thide
    hide yuri
    "Giro sobre os calcanhares e deixo a casa dela para trás."



    scene black
    with dissolve_scene_full
    pause 2.0









    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

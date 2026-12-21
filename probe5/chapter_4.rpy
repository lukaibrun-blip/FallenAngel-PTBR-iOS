

label chapter4:


    stop music fadeout 2.0
    scene bg bedroom
    with dissolve_scene_half
    play music t112

    "Acordo e olho as horas."
    "10:40"
    "É sábado, então normalmente eu ia poder relaxar depois de uma semana tão estressante."
    "Infelizmente, não é bem o caso, considerando tudo o que aconteceu ontem."
    "Com a situação da Natsuki em casa e a Sayori me evitando... Sem contar aquelas mensagens misteriosas que recebi."
    "E, claro, a Yuri..."
    "Depois que ajudei a cuidar dos cortes dela, já estava tarde. Achei melhor ir pra casa, com medo de que a Yuri acabasse implodindo de ansiedade."
    "Mas antes de ir, perguntei se ela não queria sair hoje."
    "Falei de uma cafeteria novinha que abriu no centro, e ela aceitou."
    "É melhor eu começar a me arrumar, então..."
    "Sento na cama e olho pela janela."
    "O tempo tá meio nublado agora, mas parece que vai abrir mais tarde."

    scene bg kitchen
    with wipeleft_scene

    "Depois de fazer minha rotina matinal e tomar café, olho pro relógio."
    mc "Acho melhor eu ir saindo."
    "Pego meu celular e mando uma mensagem pra Yuri. Sorte que lembrei de pegar o número dela antes de ir embora."
    mc "{i}Tô indo pra sua casa agora, você já tá quase pronta?{/i}"
    "Espero que hoje seja um dia tranquilo e leve."
    "Acho que a Yuri merece ter um dia \"normal\" ao menos uma vez."
    "Não espero que ela toque no assunto dos cortes, e nem planejo tocar no assunto."
    "Vou ajudar ela, mas preciso esperar o tempo dela pra se abrir."
    "*Bzzzt*"
    y "{i}Sim, estou pronta.{/i}"
    "Perfeito. Pego minha carteira, minhas chaves e saio de casa."

    stop music fadeout 2.0
    scene bg yuri_house
    with wipeleft_scene
    play music t6

    "Chego na casa da Yuri e toco a campainha."
    play sound doorbell
    "A porta se abre imediatamente e a Yuri aparece."
    show yuri zorder 2 at t11
    show yuri 1ca
    y "Olá, [player]."
    mc "Ué... você ficou me esperando atrás da porta esse tempo todo?"
    y 4ca "Uuu... bem, você disse que já estava a caminho e..."
    mc "Eu sei, mas dá uns 10 minutos a pé da minha casa até a sua."
    mc "Se você já estava pronta há tanto tempo, podia ter me mandado uma mensagem. Eu teria vindo mais rápido."
    y 3cq "Ahhh... deve ter me escapado a mente..."
    mc "..."
    mc "Enfim... Vamos?"
    y 3cd "Sim! Vamos."
    "Yuri abre um sorriso radiante pra mim."
    "Uma visão maravilhosa de se ter depois de dias tão difíceis."

    scene bg downtown
    with wipeleft_scene

    "Caminhamos até chegar ao centro da cidade."
    "É aquela parte cheia de todo tipo de restaurante, loja e ponto de encontro. Tudo o que você imaginar tem por aqui."
    "Artistas de rua e moradores de rua também enchem a calçada de vez em quando."
    "Passamos por um cara arranhando um violão."
    "Cara" "\"E agora, com vocês, Wonderwall.\""
    "Eu e a Yuri apertamos o passo."
    mc "Acho que a cafeteria fica bem no fim do quarteirão."
    "Dito e feito, finalmente chegamos ao café e entramos."

    stop music fadeout 2.0
    scene bg cafe
    with wipeleft_scene
    play music t100

    show yuri zorder 2 at t11
    show yuri 3ca
    "Ficamos na fila, olhando o cardápio no alto."
    mc "Bom, Yuri, você é a especialista em chá. O que você recomenda?"
    y 3cn "Uhm, há tantas variedades... Não gostaria de recomendar algo que não seja do seu agrado."
    mc "Relaxa, Yuri, eu não sou nada fresco com isso."
    y 3cq "Ahh."
    mc "Talvez eu peça um chá verde."
    y 3cc "É uma excelente escolha, [player]."
    y 3cb "Acho que vou pedir o chá de ginseng deles."
    "Não faço a menor ideia do que seja isso, mas se é a Yuri quem vai pedir, deve ser bom."
    show yuri 3cl
    "Me viro pra Yuri e vejo que ela tá... falando sozinha?"
    mc "Você tá bem?"
    y 1ce "Sim, estou bem... Apenas ensaiando o meu pedido."
    mc "???"
    mc "O quê?"
    y "Você não se prepara mentalmente para formular o seu pedido antes de ser atendido?"
    mc "Não posso dizer que eu faça isso..."
    y 3co "Ah... I-Isso é..."
    y 4cc "Extremamente constrangedor..."
    "Agora eu estraguei tudo."
    "Eu preciso urgentemente aprender a conversar com garotas."
    mc "Ei, não se preocupa, tenho certeza de que muita gente ensaia antes de pedir."
    mc "Além disso, acho meio fofo."
    show yuri zorder 2 at h11
    y 3cp "O-O que você acabou de-- {nw}"
    c "Próximo!"
    "Chegou a nossa vez."
    show yuri 3co
    c "Como posso ajudar hoje?"
    mc "Me vê um chá verde, por favor?"
    c "Um chá verde."
    "O atendente anota o meu pedido e se vira pra Yuri."
    c "E você, moça, o que vai querer?"
    y "Uhm..."
    "Acho que não deixei a Yuri terminar o ensaio..."
    y 3cn "V-Vou querer... o... c-chá..."
    "O atendente encarando a Yuri com cara de nada."
    c "Moça... a gente tem vários tipos de chá."
    "Ele aponta pro cardápio atrás dele."
    y 3cq "Ahh, claro... Peço perdão."
    "O atendente, visivelmente impaciente, olha pra mim."
    "Alguém grita do fundo da fila."
    "???" "\"Dá pra andar logo aí? Tem gente com hora marcada!\""
    "Olho pra trás e vejo que tem uma fila enorme acumulando."
    show yuri 4cd
    "Olho pra Yuri e ela tá pálida feito um fantasma."

    menu:
        "O que eu faço..."
        "Pedir pela Yuri":


            call order_for_yuri from _call_order_for_yuri
        "Deixar a Yuri pedir sozinha":
            call let_yuri_order from _call_let_yuri_order


    "O garçom passa pela nossa mesa e entrega os chás."
    mc "Enfim... vamos aproveitar-- {nw}"
    y 1cr "[player], você poderia, por favor, parar de falar isso?!"
    mc "Falar o quê?"
    y "'Enfim'."
    y 3cl "O termo correto é 'enfim'."
    y "'Enfim' é um advérbio, logo, não tem plural."
    y "E embora 'enfim' possa tecnicamente ser uma palavra, é frequentemente usada na linguagem coloquial e é muito informal."
    mc "Uêêêr..."
    mc "Eu... desculpa, eu acho."
    y 3cp "Uuuuh."
    y "Eu não tive a intenção de soar indelicada!"
    y "É só que--"
    y 3co "Eu... acabei de alterar o meu tom de voz novamente?"
    y 3cn "Peço mil desculpas-- {nw}"
    show yuri at h11
    mc "Yuri!"
    mc "Tudo bem! Agradeço a aula de português pra eu não soar tão informal."
    y 3cv "Ah... D-De nada."
    mc "Agora vamos tomar o nosso chá antes que esfrie."
    y 3cs "Boa ideia."
    "Começamos a tomar o chá em silêncio."
    "..."
    "...."
    "....."
    "Eu devia puxar algum assunto pra quebrar esse clima estranho."
    mc "Então, Yuri... o que fez você entrar pro Clube de Literatura? Sabe, antes de tudo dar errado."
    y 3cf "Bom, para ser sincera, foi o desejo de conhecer pessoas com interesses semelhantes aos meus."
    y 3cb "Pensei que talvez pudesse encontrar pessoas com o mesmo fascínio pela arte de contar histórias."
    y "Também alimentava a esperança de que isso me ajudaria a não me sentir tão isolada do mundo exterior."
    y 3ca "Quem sabe pudesse ser um primeiro passo para me sentir mais à vontade com o contato humano."
    y 3cw "Suponho que não tenha funcionado exatamente assim, no entanto..."
    mc "Bom, eu não diria que foi um fracasso total."
    mc "Quer dizer, você me conheceu, não foi?"
    show yuri 3cf
    mc "E acho que você e a Natsuki, apesar das diferenças, se aproximaram um pouco."
    y 3cj "Acredito que você tenha razão."
    mc "Pensa pelo lado bom, Yuri..."
    mc "Por mais que me custe admitir: se não fosse pela Monika e pelo clube, a gente não estaria aqui agora, tomando uma xícara de chá juntos."
    y 3cb "Mais uma vez, você tem toda razão."
    mc "Mas é claro."
    "Me recosto na cadeira e cruzo as mãos atrás da cabeça."
    mc "Eu nunca erro."
    y 3cd "Uhuhu."
    "A Yuri e eu damos uma risada abafada."
    y 3ca "Acho que, no fim das contas, alcancei meu objetivo e fiz amigos."
    "Enquanto tomamos o chá, me vem uma ideia na cabeça."
    mc "Já sei..."
    y 1cf "--?"
    mc "Yuri, o que acha de ir visitar a Sayori?"
    y "A Sayori?"
    mc "É. Ontem ela parecia bem pra baixo porque você não tava lá."
    y 1cg "Bom... eu jamais gostaria de ver ela triste."
    y 1cb "Eu adoraria fazer uma visita a ela."
    mc "Ótimo! Ela vai adorar ver nós dois."
    "Terminamos o chá e vamos direto pra casa da Sayori."

    stop music fadeout 2.0
    scene bg residential_day
    with wipeleft_scene
    play music t2

    "Chegamos na frente da casa da Sayori."
    show yuri zorder 2 at t11
    y 3cf "[player], você e a Sayori são vizinhos?"
    mc "É. A minha casa é aquela ali do lado."
    "Aponto pra casa do lado."
    mc "ENFIM..."
    mc "Vamos entrar."
    y 3cn "V-Você vai simplesmente entrando?"
    mc "Relaxa, mandei mensagem pra ela avisando que vinha."
    mc "Além do mais, a Sayori e eu somos amigos há tanto tempo que já é normal a gente entrar na casa um do outro."

    stop music fadeout 2.0
    scene black
    with wipeleft_scene

    mc "Sayori?"
    "É bem estranho a Sayori não vir correndo me receber."
    "Subo em direção ao quarto dela, com a Yuri me seguindo hesitante."
    "Bato na porta."
    mc "Sayori!? Posso entrar?"
    "..."
    "Nenhuma resposta."
    y "Talvez ela não esteja..."
    mc "A Sayori tá sempre em casa."
    "Bato na porta mais uma vez."
    mc "É melhor você estar vestida, porque eu tô entrando!"
    "Abro a porta devagar."
    play sound closet_open
    mc "Sayo-- {nw}"

    play music t8
    scene sayori_bedroom
    show sayori zorder 3 at f32
    show sayori 4bn
    show yuri zorder 2 at t31
    show yuri 3ci


    s "[player]?"
    s 4bm "Yuri!?"
    s 1bg "O que vocês tão fazendo aqui?"
    mc "É que eu e a Yuri estávamos tomando chá e achei que seria legal dar um pulo aqui pra te ver."
    s 1bf "Entendi..."
    "Tem algo errado."
    "Trazer a Yuri devia ter deixado a Sayori feliz... mas parece que consegui o oposto."
    show yuri zorder 3 at f31
    show sayori zorder 2 at t32
    y 3cb "Sua casa é encantadora, Sayori."
    show sayroi zorder 3 at f32
    show yuri zorder 2 at t31
    s 2bd "Obrigada, Yuri."
    show yuri zorder 3 at f31
    show sayori zorder 2 at t32
    y 3ce "Há mais alguém com você?"
    show sayori zorder 3 at f32
    show yuri zorder 2 at t31
    s 2bq "É... Meus pais vivem viajando a trabalho, então fica só eu e o Sr. Vaca."
    "Sayori aponta pra uma vaca de pelúcia no pé da cama."
    show yuri zorder 3 at f31
    show sayori zorder 2 at t32
    y "Uhm, Sayori..."
    show sayori zorder 3 at f32
    show yuri zorder 2 at t31
    s "Sim?"
    show yuri zorder 3 at f31
    show sayori zorder 2 at t32
    y 3ct "Isso... na verdade é uma fêmea."
    show sayori zorder 3 at f32
    show yuri zorder 2 at t31
    s 4bm "Uwhaaa?"
    show yuri zorder 3 at f31
    show sayori zorder 2 at t32
    y "Machos não possuem tetas."
    show sayroi zorder 3 at f32
    show yuri zorder 2 at t31
    s 4bl "É mesmo? Ehehe..."
    show sayori zorder 2 at t32
    mc "Bom... isso tá bem divertido, né?"
    mc "Nós três juntos-- {nw}"
    play sound phone_ring
    "Minha fala é cortada pelo toque de um celular."
    "Coloco a mão no bolso, mas não é o meu."
    "Me viro pra Yuri."
    show sayori 1bg
    show yuri zorder 3 at f31
    y 3cv "Me deem um licença, preciso atender isso."
    show yuri at lhide
    hide yuri
    show sayori zorder 2 at t11
    "Yuri sai do quarto pra atender."
    "Agora ficou só eu, a Sayori e o Sr. Vaca."
    "Srta. Vaca?"
    "..."
    "Ficamos num silêncio constrangedor por alguns segundos."
    s 2by "Então... você e a Yuri, é?"
    mc "C-Calma lá, Sayori."
    mc "Não sei o que tá se passando nessa sua cabeça, mas juro que não tem nada a ver."
    s 2bd "Não adianta esconder o que sente, [player]."
    s "Dá pra ver desde o primeiro dia que você e a Yuri tão caídos um pelo outro."
    "Sinto meu rosto queimar na hora."
    "A Sayori só pode ter desligado o ar-condicionado."
    mc "E-Eu nem sei do que você tá falando--"
    s "É tão legal... ver você fazendo amigos."
    s 1bt "E-Eu fico muito... feliz por você."
    "Agora sim eu tenho certeza de que tem algo muito errado."
    "Tem algo consumindo ela por dentro."
    mc "Sayori, o que foi?"
    "Me aproximo dela."
    mc "Eu sei quando tem algo errado com você, Sayori. Você não consegue esconder isso de mim."
    s 1bl "Ehehehe..."
    "Sayori solta uma risadinha vazia."
    s 1bx "É aí que você se engana, [player]..."
    s "Eu sempre fui assim. Você só tá percebendo agora."
    mc "O que você quer dizer?"
    stop music fadeout 2.0
    s 3bv "Isso não é nada bom... V-Você não devia me ver assim."
    "É como se um caminhão tivesse passado por cima de mim."
    "Lembranças de quando peguei a Yuri se cortando no corredor me vêm à mente num baque."
    "Tento afastar essa ideia imediatamente."
    mc "Sayori, seja lá o que for que você tá passando... deixa eu te ajudar."
    s 3bt "Você não entende, [player]... Eu não quero ajuda."
    s 3bu "Ajuda é pra quem merece."
    "Minha cabeça ainda não consegue processar o que ela tá dizendo."
    mc "Sayori... eu não tô entendendo. O que você quer dizer?"
    s "Você vai me fazer ter que desenhar pra entender, né?"
    s 1bv "[player]..."
    play music t10
    s "A vida inteira eu lutei contra uma depressão horrível..."
    s "Fico ouvindo vozes na minha cabeça dizendo que não mereço ser feliz."
    s 1bt "Por que você acha que eu me atraso pra escola todo santo dia?"
    s "Porque na maioria das vezes eu sinto que não vale a pena acordar pra nada."
    s 2bu "Pra que ir pra escola se eu não tenho futuro nenhum me esperando?"
    s "Pra que acordar se a dor só aumenta a cada dia?"
    s "Pra que acordar se, toda vez que tento ver o lado bom das coisas, o céu fica coberto por nuvens de chuva?"
    s "Me diz... por que eu devia acordar só pra vestir uma máscara e me esconder?"
    s 4bv "Pra que fazer amigos se as pessoas só te usam pra se sentirem melhor consigo mesmas?"
    s "Quando te olham só como a 'desastrada' ou a 'bobinha'..."
    s "Aquela que nunca consegue mostrar outra reação a não ser um sorriso forçado..."
    s "Pra que acordar..."
    s 1bu "Quando a única pessoa... o único motivo que me fazia aguentar toda essa dor... tá apaixonada por outra garota..."
    "Meu coração afunda."
    "É como se o meu mundo inteiro desabasse de uma vez só."
    "Toda a minha amizade com a Sayori..."
    "Eu estive cego este tempo todo."

    scene black
    with dissolve_scene_full

    s "O quê..."
    "Puxo a Sayori para os meus braços."
    "E a abraço bem forte."
    mc "Me desculpa."
    mc "Me desculpa por nunca ter percebido nada, Sayori."
    mc "Eu te prometo que, daqui pra frente, vou fazer de tudo pra deixar seus dias um pouco mais fáceis."
    s "[player]..."
    "A Sayori não tá me abraçando de volta."
    "Ela apoia as mãos no meu peito e me afasta suavemente."

    scene sayori_bedroom
    with dissolve_scene_half
    show sayori zorder 2 at t11
    show sayori 4bu

    s "Você não entende."
    s "Ninguém entende."
    s "Eu não quero que as pessoas fiquem se preocupando comigo."
    s 4bt "É agridoce, sabe?"
    "Essa palavra corta como uma faca no meu peito."
    s "Às vezes é bom... mas em outras, parece uma marreta esmagando a minha cabeça."
    s "Agora tudo faz sentido pra mim..."
    s "O motivo de você ter vindo aqui."
    s 1bt "É o mundo querendo me punir."
    s 1bu "Eu sei que mereço ser punida, mas... isso já é tortura demais."
    s 1bv "Ver você aqui..."
    s "Ver você com a Yuri..."
    s 2bv "É como se estivessem forçando minhas pálpebras abertas enquanto sou obrigada a ver uma lança atravessando o meu peito."
    s "E a pessoa que tá cravando ela em mim..."
    s "...é justamente a pessoa em quem eu mais confiava."
    s 1bv "Cada segundo acordada, cada batida do meu coração... é um grito de dor."
    mc "Sayori..."
    "Eu não faço a menor ideia do que fazer."
    show sayori at face with dissolve
    "Me aproximo da Sayori e seguro suavemente os ombros dela."
    mc "Eu sei que nunca vou conseguir entender direito o que se passa na sua cabeça."
    mc "E sei que não fui a melhor pessoa do mundo com você todos esses anos."
    mc "Mas eu ainda sei o que é melhor pra você."
    "Dou um sorriso triste pra Sayori."
    mc "E prometo que vou estar sempre ao seu lado."
    s "Mas, [player]..."
    "Lembro de quando a Yuri me disse uma vez que os olhos são as janelas da alma."
    "E enquanto olho através das janelas da Sayori, encarando o fundo da sua alma despedaçada..."
    "Só me resta uma coisa a dizer."
    mc "Sayori..."
    stop music fadeout 2.0
    menu:
        "Você sempre será minha melhor amiga.":

            mc "Você sempre será minha melhor amiga."


    show sayori zorder 2 at t11
    s 1bv "..."
    s "..."
    s "Vai embora."
    mc "O quê?"
    s 2bj "Sai da minha casa!"
    s "Some daqui!"
    with vpunch
    s 1bw "AGORA!!!"
    mc "M-Mas, Sayori..."
    with vpunch
    s "Eu disse pra dar o fora!!!"
    show sayori 4bp at h11
    "Ela pega um peso de papel de vidro na mesa e joga com tudo na parede, bem do meu lado."
    with vpunch
    play sound glassbreak
    "O vidro se estilhaça e voa pra todo lado."
    "Saio correndo desabalado do quarto dela e desço as escadas."

    scene bg residential_day
    with wipeleft_scene


    "Disparo pra fora da casa."
    "A Yuri vem logo atrás, já com o celular guardado."
    show yuri zorder 2 at t11
    y 3ct "[player], o que aconteceu?"
    mc "Depois a gente conversa sobre isso."
    "Olho pra trás."
    "A Sayori bate a porta da frente com toda a força."
    mc "A gente não devia ter vindo aqui, Yuri. Me desculpa."
    y 3cs "Está tudo bem, [player]."
    y "Como você mencionou, a Sayori tem agido de forma um pouco diferente ultimamente. Talvez ela não quisesse soar assim..."
    "Lembro do que ela acabou de falar."
    "Minha melhor amiga convivendo com a depressão a vida inteira..."
    "E eu estive cego esse tempo todo."
    "Eu zoava ela por dormir demais ou por ser toda desastrada..."
    "A culpa é toda minha."
    "Me viro pra Yuri e percebo que ela tá me encarando sem reação esse tempo todo."
    mc "Foi mal... acabei me perdendo nos meus pensamentos."
    y 3cq "Ahh... Sabe o que costuma me ajudar a espairecer?"
    y 3cb "Eu costumo ir até a livraria do bairro para ler."
    show yuri 3ca
    mc "Faz sentido."
    "Dou um sorriso pra Yuri."
    mc "Acho que ler um bom livro também iria me fazer bem pra clarear a cabeça."
    "Seguimos em direção à livraria."

    stop music fadeout 2.0
    scene bg library
    with wipeleft_scene
    play music t8

    show yuri zorder 2 at t11
    y 3cb "Você já viu um lugar mais bonito do que este, [player]?"
    show yuri 3ca
    mc "Não posso dizer que sim..."
    "Bem, para ser honesto, antes de conhecer a Yuri eu não pisaria numa livraria nem morto."
    "Mas, à medida que fomos nos aproximando, acabei pegando o gosto pela leitura."
    y 3cf "[player], você está vendo aquilo ali?"
    "Sigo a direção do dedo da Yuri para ver o que é."
    "É o cartaz de anúncio de um livro."
    mc "'O Guia da Sakura'."
    "Balanço a cabeça, confuso."
    mc "Do que se trata?"
    y "Dizem ser a continuação de 'Isolamento Infinito'."
    y 3cb "A trama gira em torno da fuga da protagonista, guiada e protegida pelo espírito do falecido marido."
    show yuri 3ca
    mc "E qual é a da Sakura na história?"
    y 3ch "O marido foi enforcado em uma árvore de Sakura."
    mc "..."
    y 3cr "Você não esteve prestando atenção no livro?"
    mc "No livro dizia 'cerejeira'."
    y 3ct "...São a mesma coisa, [player]."
    "Parece que agora foi a minha vez de passar vergonha."
    "Trato de mudar de assunto."
    mc "Bom, por que a gente não compra? Assim que terminarmos o atual, a gente começa esse."
    y 3cv "Eu adoraria, mas infelizmente ele ainda não foi publicado."
    y "Apenas divulgaram o título, o autor não forneceu mais nenhum detalhe a respeito."
    mc "Nossa. Não consigo pensar em nada mais irritante do que um autor soltar o anúncio de um projeto e nunca mais dar sinal de vida sobre ele."
    mc "{i}*cof*{/i}"
    mc "Enfim... quer continuar a leitura de onde paramos?"
    y 1cc "Eu adoraria."
    show yuri zorder 1 at thide
    hide yuri
    "Por sorte, a livraria tem um exemplar do nosso livro atual."
    show bg library:
        subpixel True
        linear 2.0 xalign 1.0
    "Pego o livro e nos sentamos em uma mesa vaga."
    "Nós lemos os capítulos seguintes em um silêncio agradável."

    scene bg library:
        xalign 1.0
    with wipeleft_scene

    mc "Já tá ficando tarde. Quer que eu te acompanhe até em casa?"
    show yuri zorder 2 at t11
    y 3cd "Nossa... que cavalheiro."
    "Sinto meu rosto esquentar."
    "Pelo visto a livraria também desligou o ar-condicionado."
    show yuri 3ca
    mc "Que nada..."
    "Quando estamos saindo, o atendente do caixa acena pra gente."
    c "Ei, Yuri!"
    show yuri at h11
    y 3cp "-!"
    "A Yuri vê o rapaz acenando e dispara pra fora da loja no mesmo instante."
    "Corro atrás dela."

    scene bg downtown
    with wipeleft_scene

    mc "Yuri, você tá bem?"
    show yuri zorder 1 at t11
    y 3co "Uuuh... você viu como todo mundo ficou olhando para mim?"
    mc "Como ele sabia o seu nome?"
    y 3cn "Eu venho aqui com frequência, e às vezes ele tenta puxar conversa..."
    y 3co "Eu costumo evitar vir quando sei que é o turno dele."
    y "Mesmo que esteja ansiosa por um livro, prefiro esperar até o expediente dele terminar..."
    mc "Ele te fez alguma coisa?"
    mc "Vou lá tirar satisfação e--"
    y 3cp "Não! Ele jamais fez nada de errado, só tenta jogar conversa fora..."
    mc "Então por que você evita o cara?"
    y 3cn "Para..."
    y 4cc "Evitar... ter que conversar..."
    mc "..."
    "Eu sabia que a Yuri era introvertida, mas preciso confessar que isso já beira o absurdo."
    "Ela se dá a um trabalho enorme só para evitar uma simples interação social."
    "Caminhamos em silêncio durante o resto do trajeto."

    scene bg yuri_house
    with wipeleft_scene

    show yuri zorder 2 at t11
    show yuri 3ca
    mc "Obrigado pela companhia hoje, Yuri."
    "Faço menção de ir embora."
    y 3cf "[player], espere."
    mc "O que foi?"
    y 3cn "Uhm..."
    y "Já... já está muito tarde."
    mc "Tranquilo, consigo ir a pé de boa. Mas obrigado."
    y 3co "Mas, [player]..."
    y 3cn "Você... por acaso gostaria de..."
    y 4ca "Se não for nenhum incômodo..."
    y "Você... poderia..."
    mc "Você tá me chamando pra dormir aqui?"
    y 4cc "..."
    "É sério isso?"
    "Jamais imaginei que a Yuri fosse me fazer uma proposta dessas."
    "Ou qualquer outra garota, pra ser bem sincero..."
    "Beleza, [player], age naturalmente."
    mc "Claro, por mim tudo bem."
    y 3ce "Sério?"
    mc "É. Quem sabe a gente não lê mais um pouco do livro?"
    mc "E talvez você possa me ensinar a preparar chá, ou... algo do tipo..."
    "Desvio o olhar pro chão de tanto nervosismo."
    show yuri 3ci
    "A Yuri então abre um sorriso tímido."
    y 3cj "E-Eu adoraria."
    "Entramos juntos na casa da Yuri."

    scene bg yuri_house_interior
    with wipeleft_scene

    show yuri zorder 1 at t11
    y 1cb "Vou colocar a água do chá no fogo."
    show yuri zorder 1 at thide
    hide yuri
    mc "Beleza, vou pegar o li--"
    "Pera, eu não tô com o livro."
    "Ficou na minha mochila."
    "A Yuri retorna."
    show yuri zorder 2 at t11
    y 1cf "Aconteceu alguma coisa?"
    mc "Uhm... eu tô sem o livro."
    y 3cc "Uhuhu."
    "Yuri dá uma risadinha discreta da minha cara."
    y 3cb "[player], você esqueceu onde nós estamos?"
    "Ela aponta para uma grande estante na sala de estar."
    show yuri 3ca
    mc "Ahh."
    "Vou até lá e, batata, lá está o exemplar de \"Isolamento Infinito\"."
    "Pego o livro e me acomodo no sofá."
    show yuri at t11
    show yuri 3ca
    "Yuri volta trazendo o chá e coloca as xícaras na mesa de centro."
    "Nos acomodamos na nossa posição habitual de leitura e continuamos lendo por um bom tempo."

    stop music fadeout 2.0
    scene bg yuri_house_interior_night
    with wipeleft_scene
    play music t103

    show yuri zorder 2 at t11
    y 3ck "{i}*bocejo*{/i}"
    mc "Já tá indo dormir?"
    "Yuri esfrega os olhos e concorda com a cabeça."
    mc "Tranquilo, paramos por aqui."
    "Fecho o livro e me levanto."
    mc "Vou ajeitar as coisas pra dormir por aqui mesmo."
    y 3cf "[player], você é meu convidado."
    y "Que tipo de anfitriã eu seria se permitisse que dormisse no sofá?"
    mc "Ué, e onde mais eu iria dormir?"
    y 4ca "Umm..."
    "Uma onda de nervosismo começa a subir pelo meu peito."
    "Ela vai me chamar pra dormir com ela?"
    "A Yuri?"
    "Tá me pedindo..."
    "A Yuri?!"
    "A Yuri tá me convidando pra..."
    "Dormir na cama dela?!"
    mc "Peraí... Yuri, você vai falar o que eu tô achando que você vai falar?"
    y 3co "Eu... me desculpe. Foi uma tolice minha."
    y "Jamais deveria ter sugerido algo assim."
    y 3cn "Talvez... seja melhor você ir para casa."
    y "Perdoe-me por tê-lo forçado a passar o dia comigo..."
    mc "Yuri, você tá pensando demais de novo."
    mc "Você não me forçou a nada."
    mc "Eu tô gostando muito de estar aqui."
    mc "E, bom... se você não se importar..."
    show yuri 3ct
    "Ela ergue o olhar pra mim."
    y 3cs "Minha cama é espaçosa... não vamos precisar ficar desconfortavelmente próximos."
    "Yuri abre um sorriso tímido."
    "Rimos baixo juntos e subimos em direção ao quarto."


    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0



    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

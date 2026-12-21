label chapter0:





    stop music fadeout 2.0
    scene black
    with dissolve_scene_full
    play music t2

    s "...[player]."
    s "[player]??"
    s "[player], acorda!"
    "Dou um chacoalhão na cabeça para espantar o sono."

    scene bg class_day


    mc "Hã..."
    "Quando abro os olhos, dou de cara com a Sayori."
    show sayori 1b zorder 2 at t11
    mc "Sayori...?"
    "A Sayori deve ter entrado enquanto eu estava viajando no mundo da lua."
    "Olho ao redor e percebo que só sobrou eu na sala."
    s 1a "Eu ia te esperar na saída, mas vi você aí parado viajando na maionese, então resolvi entrar."
    s "Nossa, tem hora que você consegue ser mais avoado do que eu... Tô impressionada!"
    mc "Você não precisa me esperar se for se atrasar para o seu clube."
    "A Sayori é a vice-presidente do Clube de Literatura."
    "Não que eu soubesse que ela ligava para literatura."
    "Na verdade, tenho 99%% de certeza de que ela só entrou porque achou legal ajudar a fundar um clube do zero."
    "Como foi a primeira a apoiar a ideia, acabou herdando o cargo de \"Vice-Presidente\"."
    "Dito isso, meu interesse por literatura consegue ser menor ainda."
    s 1y "Bom, você prometeu hoje cedo que ia dar uma olhada nos clubes, então pensei que talvez..."
    mc "Aonde você quer chegar com isso, Sayori?"
    s 1a "Ué, que você podia ir lá no meu clube!"
    "Como eu disse, meu interesse por literatura é zero."
    mc "Sayori..."
    s 4r "É?"
    mc "...Sem chance de eu ir para o seu clube."
    show sayori at s11
    s 5d "Eeeehhhhh?! Que chato!"
    mc "Pois é. Tô indo para casa."
    show sayori zorder 2 at t11
    s 1g "Mas você prometeu!"
    mc "Por que você se importa tanto com isso, afinal?"
    s 5b "É que..."
    s "Eu meio que falei no clube ontem que ia trazer um membro novo..."
    s "E a Natsuki até fez cupcakes..."
    s "Ehehe..."
    mc "Não sai prometendo o que não pode cumprir!"
    s 1j "Tipo quando você me prometeu que ia ver os clubes?"
    mc "..."
    "Tomei uma invertida bonita agora..."
    "Solto um suspiro pesado."
    mc "Tá bom... Eu passo lá só para comer um cupcake, beleza?"
    show sayori at h11
    s 4r "Eba! Vamos nessa~!"
    "A Sayori agarra meu pulso e me arrasta da cadeira."

    stop music fadeout 2.0
    play music t106
    scene bg act1
    with dissolve_scene_half
    pause 8.0


    stop music fadeout 2.0
    scene bg corridor
    with dissolve_scene_full

    "E assim começa o dia em que vendi minha alma por um cupcake."
    "Sigo a Sayori desanimado pelo corredor e subimos as escadas — uma parte do prédio onde quase nunca venho, usada mais pelas turmas do terceiro ano."
    "Cheia de energia, a Sayori escancara a porta de uma das salas."
    mc "Precisava entrar arrombando a porta assim ou dava para abrir de boa?"

    stop music fadeout 2.0
    scene bg club_day1
    with wipeleft
    play music t3
    show sayori 4 at l41

    s "Pessoal! O mais novo membro chegou~!"
    mc "O que eu falei sobre me chamar de 'membro novo--'"
    show sayori at lhide
    hide sayori
    "Hã?"
    show bg club_day1:
        subpixel True
        linear 1.0 xalign 1.0
    "Passo os olhos pela sala."
    show yuri 1b zorder 2 at t11
    y "Seja bem-vindo ao Clube de Literatura. É um prazer conhecê-lo."
    y 1j "A Sayori vive falando muito bem de você."
    y "E agora você está aqui."
    y 1b "Eu estava ansiosa para finalmente conhecê-lo."
    y 3o "{i}(Espera, por que eu disse isso em voz alta?){/i}"
    y 4a "Aaah..."
    "Meu Deus."
    "Quem é... essa deusa?"
    "Ela é absolutamente perfeita."
    "Nunca a vi pela escola antes... eu com certeza me lembraria de alguém assim."
    "O jeito como os olhos tom de lavanda dela me encaram."
    "Os longos cabelos roxos emoldurando o rosto."
    "Uma presença elegante e madura que chama atenção na hora."
    "...Por que tá tão quente aqui do nada?"
    "Sinto meu rosto queimar e minhas mãos suarem."
    "Será que desligaram o ar-condicionado depois da aula?"
    show yuri zorder 2 at t22
    show natsuki 4c zorder 2 at t21
    n "Sério? Você trouxe um garoto?"
    n "Belo jeito de estragar o clima..."
    show yuri zorder 2 at t32
    show natsuki zorder 2 at t31
    show monika 1k zorder 2 at t33
    show natsuki 4g
    m "Ah, [player]! Que surpresa maravilhosa!"
    m "Seja bem-vindo ao clube!"
    show monika 1a
    mc "..."
    "Fico totalmente sem reação diante da cena."
    "Esse clube..."
    show monika zorder 1 at thide
    hide monika
    show natsuki zorder 1 at thide
    hide natsuki
    show yuri 1d at t32
    "...Tem garotas incrivelmente fofas!"
    show yuri zorder 2 at t32
    show natsuki zorder 2 at t33
    show yuri 1e
    n 2c "Perdeu alguma coisa aqui?"
    n "Se tem algo a dizer, fala de uma vez."
    mc "D-Desculpa..."
    y 2l "Natsuki..."
    $ n_name = 'Natsuki'
    show yuri zorder 2 at t32
    show natsuki zorder 3 at f33
    n 5s "Humpf."
    show natsuki zorder 2 at t33
    "Essa garota de gênio forte, que pelo visto se chama Natsuki, eu não reconheço."
    "Pelo tamanho, imagino que deva ser do primeiro ano."
    "Pelo que a Sayori disse, foi ela quem fez os cupcakes."
    "A Sayori se aproxima e susurra no meu ouvido."
    show sayori 2q zorder 3 at f31
    s "Dá para acreditar que ela é da nossa idade, [player]?"
    "Olho para a Sayori sem saber direito o que responder."
    s "Não deixa o tamanho dela te enganar. A Natsuki tem gênio forte!"
    s "A gente só ignora quando ela tá de mau humor~"
    "A Sayori dá um passo para trás e se volta para as garotas."
    s 1x "Enfim! Essa é a Natsuki, cheia de atitude."
    s "E essa é a Yuri, a cabeça do clube!"
    $ y_name = 'Yuri'
    show sayori zorder 2 at t31
    show yuri zorder 3 at f32
    y 4b "N-Não diga uma coisa dessas..."
    "A Yuri, visivelmente tímida e reservada, parece sofrer para acompanhar o ritmo agitado da Sayori e da Natsuki."
    show yuri zorder 2 at t32
    mc "Ah... Bom, é um prazer conhecer vocês."
    "Digo isso para as duas, mas mal consigo tirar os olhos da Yuri."
    show yuri zorder 1 at thide
    show natsuki zorder 1 at thide
    hide yuri
    hide natsuki
    show sayori zorder 3 at f31
    s 1a "E pelo visto você já conhece a Monika, né?"
    $ m_name = 'Monika'
    show sayori zorder 2 at t31
    show monika 2a zorder 3 at f32
    m "Com certeza."
    show monika 5a at hop
    "Monika abre um sorriso acolhedor."
    "Aquele sorriso marcante que chama atenção de longe."
    mc "É. A gente estudou na mesma turma ano passado, se não me engano."
    "Caímos na mesma turma de química no ano passado."
    "Eu até brincava com o pessoal dizendo que rolava a maior \"química\" entre a gente."
    "Na prática, a gente só conversou uma vez na vida."
    "Foi quando espirrei, ela disse 'saúde' e eu mandei um 'para você também' sem querer."
    m "Exatamente!"
    m "Muito bom te ver de novo, [player]."
    mc "P-Para você também, Monika."
    "Sensacional."
    show monika zorder 1 at thide
    show monika zorder 1 at thide
    hide monika
    show sayori zorder 3 at f31
    s 4x "Senta aqui, [player]! Arrumamos espaço para você na mesa, pode sentar do meu lado ou do lado da Monika."
    s "Vou buscar os cupcakes~"
    show sayori zorder 2 at t31
    show natsuki 1e zorder 3 at f32
    n "Ei! Fui eu que fiz, eu é que vou pegar!"
    show natsuki zorder 2 at t32
    show sayori zorder 3 at f31
    s 5a "Ah, desculpa! Me empolguei~"
    show sayori zorder 2 at t31
    show yuri 1a zorder 3 at f33
    y "Nesse caso, me permitem preparar um chá?"
    hide sayori
    hide natsuki
    hide yuri
    with wipeleft

    "As garotas juntaram algumas bancadas para improvisar uma mesa."
    "Como a Sayori disse, deixaram dois lugares vagos: um ao lado dela e outro ao lado da Monika."
    "Natsuki e Yuri vão até o canto do quarto, onde Natsuki pega uma bandeja coberta e Yuri abre o armário."
    "Ainda sem jeito, me sento ao lado da Sayori."
    "Natsuki volta animada para a mesa trazendo a bandeja."
    show natsuki 2z zorder 2 at t32
    n "Bom, vocês estão prontos--{nw}"
    stop music fadeout 2.0
    hide natsuki
    play sound fall
    n "Opa!"
    show sayori 4m zorder 2 at t21
    show monika 1o zorder 2 at t22
    "Natsuki tropeça e cai com tudo no chão, levando a bandeja junto."
    mc "Nossa! Você tá bem?"
    show sayori zorder 1 at thide
    hide sayori
    show monika zorder 1 at thide
    hide monika
    "Levanto num pulo para tentar ajudá-la."
    show natsuki 1v zorder 2 at t32
    n "Aaah..."
    n "Não me toca!"
    "Natsuki se levanta sozinha, dispensando meu braço."
    n 1u "..."
    "Ela sacode a saia tentando se recompor."
    show sayori 3w zorder 3 at f31
    s "Os cupcakes!"
    "A bandeja virou inteira."
    "No chão, vejo uma dúzia de cupcakes de chocolate com coberturas em tons de rosa e branco."
    "Todos confeitados como gatinhos, usando gotas de chocolate para o nariz e as orelhas."
    show natsuki zorder 3 at f32
    show sayori zorder 2 at t31
    n 12d "Desculpa..."
    "Natsuki fica visivelmente chateada por ter derrubado os doces."
    show natsuki zorder 2 at t32
    show sayori zorder 3 at f31
    s 1k "..."
    "Sayori também murcha na hora."
    mc "Ei, calma lá."
    mc "Olha, nem todos caíram no chão."
    show sayori zorder 2 at t31
    show natsuki 1n
    "Pego a bandeja do chão."
    "Embora vários tenham se perdido, ainda sobrou um bom bocado intacto."
    mc "A gente ainda pode comer estes aqui, não pode?"
    show natsuki zorder 3 at f32
    n 5q "É..."
    show natsuki zorder 2 at t32
    show sayori zorder 3 at f31
    s 1q "Eba! Ainda sobrou cupcake!"
    show monika zorder 3 at f33
    show sayori zorder 2 at t31
    m 3b "Natsuki, pode pegar a vassoura no armário para limparmos isso?"
    show monika zorder 2 at t33
    show natsuki zorder 3 at f32
    n "Tá bom."
    show natsuki zorder 1 at thide
    hide natsuki
    show sayori zorder 2 at t21
    show monika zorder 2 at t22
    play music t3
    "Natsuki vai até o armário enquanto voltamos ao que estávamos fazendo."
    "Sayori cochicha no meu ouvido."
    show sayori zorder 3 at f21
    s 1b "Ei, [player]?"
    mc "Oi?"
    s 1d "Mandou bem agora pouco."
    mc "Ué, todo mundo parecia chateado."
    s "Tinha que ser você!"
    mc "Como assim?"
    s 4q "Deixa para lá, bora comer esses cupcakes!"
    "Sayori ignora minha pergunta."
    "Ela pega um sem hesitar, seguida por Monika, e depois eu."
    "Natsuki retorna trazendo a vassoura."
    show natsuki 1u zorder 2 at t32
    show sayori zorder 3 at f31
    s 4q "Nossa, tá uma delícia!"
    "Sayori fala de boca cheia, já com o rosto todo lambuzado de glacê."
    "Giro o cupcake entre os dedos, procurando o melhor ângulo para abocanhar."
    show sayori zorder 1 at thide
    show monika zorder 1 at thide
    hide sayori
    hide monika
    show natsuki 1c zorder 2 at t32
    "Após varrer os farelos, Natsuki volta para perto do grupo."
    "Está mais quieta do que antes."
    "Percebo que ela me observa de canto de olho."
    "Será que está esperando minha reação ao provar?"
    show natsuki 1p
    "Mando o cupcake para dentro de uma vez só."
    "A massa é macia e o glacê tem a medida certa de doce — foi mesmo ela quem fez isso tudo?"
    mc "Ficou bom demais."
    show natsuki 1c
    mc "Obrigado, Natsuki."
    n 5h "P-Por que tá me agradecendo? Nem é como se eu...!"
    show natsuki at s32
    n 5s "...Tivesse feito nada disso para você!"
    mc "Ué? Pensei que você tivesse feito para o grupo. A Sayori disse--"
    show natsuki zorder 2 at t32
    n 12c "Bom, talvez! "
    n "Mas não para... você sabe, {i}você!{/i} Idiota..."
    mc "Tá bom, tá bom..."
    show natsuki zorder 1 at thide
    hide natsuki
    "Decido não discutir com a lógica da Natsuki e deixo quieto."
    "Yuri se aproxima trazendo um jogo de chá completo."
    "Ela serve uma xícara para cada um com delicadeza e apoia o bule no centro."
    show yuri 1a zorder 2 at t21
    mc "Você guarda um jogo de chá inteiro aqui na sala?"
    y "Não se preocupe, temos permissão dos professores."
    y "Afinal, nada acompanha melhor uma boa leitura do que uma xícara de chá quente, não concorda?"
    mc "Ah... É-É verdade..."
    show monika 4a zorder 2 at t22
    m "Ehehe, não se acanhe. A Yuri só está tentando causar uma boa impressão."
    show yuri at h21
    y 3n "O-O quê?! N-Não é nada disso..."
    "Sem jeito, Yuri desvia o olhar ruborizada."
    y 4b "Eu só quis dizer que..."
    mc "Tudo bem, eu entendi."
    mc "Ler pode não ser muito meu forte, mas eu com certeza aceito uma xícara de chá."
    y 2u "Fico aliviada..."
    "Yuri solta um discreto suspiro de alívio com um leve sorriso."
    "Monika ergue a sobrancelha e me lança um olhar divertido."
    show yuri zorder 1 at thide
    hide yuri
    show monika zorder 2 at t11
    m 1 "Mas me conta, [player], o que te fez se interessar pelo Clube de Literatura?"
    "Quase me engasgo com o chá."
    "Estava torcendo para ninguém perguntar isso."
    "Não posso admitir para a Monika que fui chantageado com doces e arrastado até aqui."
    mc "A Sayori me subornou com cupcakes e me arrastou até aqui."
    show monika zorder 2 at t22
    show sayori zorder 2 at t21
    show sayori 5b
    s "Ehehe..."
    "Monika dá uma olhada de canto para a Sayori antes de se voltar para mim."
    show sayori zorder 1 at thide
    hide sayori
    show monika zorder 2 at t11
    "Em seguida, me presenteia com um sorriso acolhedor."
    m 1j "Tudo bem! Não precisa se envergonhar."
    m 1b "Faremos o possível para você se sentir em casa."
    m "Como presidente, é meu papel garantir que este espaço seja agradável para todos!"
    show monika zorder 1 at thide
    hide monika
    show yuri zorder 1 at t11
    show yuri 2b
    y "Diga-me, [player]... que tipo de leitura costuma preferir?"
    show yuri 2a
    mc "Bem... É..."
    "Outra pergunta para a qual não tenho resposta pronta."
    "Já que quase não li nada nos últimos tempos, não tenho como parecer culto."
    "Yuri parece ser uma leitora apaixonada, então devia tentar impressionar..."
    "Pensa ligeiro, [player]!"
    mc "Ah... Mangá..."
    "Murmuro meio sem graça, sem pensar muito."
    show natsuki 1c zorder 2 at t41
    "A cabeça da Natsuki ergue de estalo."
    n "V-Você disse mangá?"
    mc "É, ué. Por quê?"
    n 4s "Ah, nada não."
    "Sei, finge que me engana."
    show natsuki zorder 1 at thide
    hide natsuki
    y 3u "N-Não deve gostar muito de ler, imagino..."
    mc "...Bom, isso pode mudar..."
    "O que é que eu tô falando?"
    "Falei sem pensar depois de ver o sorriso triste da Yuri."
    mc "Enfim, e você, Yuri?"
    y 1l "Bem, vejamos..."
    "A Yuri contorna a borda da xícara com o dedo."
    y 1a "Meus favoritos costumam ser romances com mundos de fantasia profundos e complexos."
    y "O nível de criatividade e dedicação por trás deles me impressiona bastante."
    y 2m "Mas, sabe, eu gosto de bastante coisa."
    y "Histórias com elementos psicológicos profundos também costumam me envolver bastante."
    y 2a "Não é incrível como um autor consegue se aproveitar deliberadamente da sua própria falta de imaginação para te deixar completamente sem rumo?"
    y "Enfim, tenho lido bastante terror psicológico ultimamente..."
    mc "Ah, eu li um livro de terror uma vez..."
    "Tecnicamente eu assisti a um filme baseado num livro, mas dá quase no mesmo."
    "Desse jeito, a Yuri bem que podia estar conversando com uma pedra."
    show monika 1h zorder 2 at f33
    m "({i}Querendo se mostrar muito, né{i})?"
    y 1f "O que foi isso, Monika?"
    show monika 1l zorder 2 at t33
    m "Ah!"
    m 1a "Eu só estava dizendo que é inesperado, Yuri, para alguém de índole tão dócil quanto a sua."
    show yuri zorder 3 at f32
    y 1a "Acho que dá pra dizer que sim."
    y "Mas se uma história me faz pensar, ou me leva para outro mundo, eu realmente não consigo largar."
    y "O terror surreal costuma ter muito sucesso em mudar a forma como enxergamos o mundo, mesmo que seja só por um breve momento."
    show yuri zorder 2 at t32
    show natsuki 5q zorder 3 at f31
    n "Nossa, eu detesto terror..."
    show natsuki zorder 2 at t31
    show yuri zorder 3 at f32
    y 1f "Ah? Por que isso?"
    show yuri zorder 2 at t32
    show natsuki zorder 3 at f31
    n 5c "Bom, eu só..."
    "A Natsuki dá uma olhada de canto na minha direção por uma fração de segundo."
    n 5q "Deixa pra lá."
    show natsuki zorder 2 at t31
    show monika zorder 3 at f33
    m 1a "É verdade, você costuma gostar de escrever sobre coisas fofas, né, Natsuki?"
    show monika zorder 2 at t33
    show natsuki 1o zorder 3 at f31
    n "O-O quê?"
    n "O que te dá essa ideia?"
    show natsuki zorder 2 at t31
    show monika zorder 3 at f33
    m 3b "Você esqueceu um rascunho aqui na última reunião do clube."
    m "Parecia que você estava trabalhando num poema chamado--"
    show monika zorder 2 at t33
    show natsuki 1p zorder 3 at f31
    n "Não fala isso em voz alta!!"
    n "E devolve isso aqui!"
    show natsuki zorder 2 at t31
    show monika zorder 3 at f33
    m 1j "Tá bom, tá bom~"
    show monika zorder 1 at thide
    show yuri zorder 1 at thide
    hide monika
    hide yuri
    show natsuki 1r zorder 2 at t42
    show sayori 4q behind natsuki at l41
    s "Ehehe, seus cupcakes, seus poemas..."
    s "Tudo o que você faz é tão fofo quanto você~"
    show sayori behind natsuki at t21
    "A Sayori chega de fininho por trás da Natsuki e põe as mãos nos ombros dela."
    show natsuki at h42
    n 1v "{i}Eu não sou fofa!!{/i}"
    show natsuki zorder 2 at t11
    show sayori zorder 1 at thide
    hide sayori
    mc "Natsuki, você escreve seus próprios poemas?"
    n 1c "Hã? Bom, acho que às vezes."
    n "Por que você se importa?"
    mc "Eu acho isso impressionante."
    mc "Por que você não mostra eles pra gente alguma vez?"
    n 5q "N-Não!"
    "A Natsuki desvia o olhar."
    n "Você não... ia gostar..."
    mc "Aposta quanto?"
    show yuri 2f zorder 2 at t31
    y "Eu entendo o que a Natsuki sente."
    y "Compartilhar esse nível de escrita exige muito mais do que simples confiança."
    y 2k "A forma mais verdadeira de escrita é escrever para si mesmo."
    y "Você precisa estar disposto a se abrir para os seus leitores, expondo suas vulnerabilidades e mostrando até os cantos mais profundos da sua mente."
    "Eu podia passar o dia inteiro ouvindo a Yuri falar sobre escrita..."
    show natsuki zorder 1 at thide
    hide natsuki
    show monika 2a zorder 2 at t33
    "Meus pensamentos são interrompidos pela Monika."
    m "Você também tem experiência com escrita, Yuri?"
    m "Talvez se você compartilhar um pouco do seu trabalho, possa dar o exemplo e ajudar a Natsuki a se sentir confortável o bastante para mostrar o dela."
    show yuri at s31
    y 3o "..."
    mc "Acho que vale o mesmo para a Yuri..."
    show sayori 2g zorder 2 at t32
    s "Poxa... Eu queria tanto ler os poemas de todo mundo..."
    show sayori zorder 1 at thide
    show yuri zorder 1 at thide
    show monika zorder 1 at thide
    hide sayori
    hide yuri
    hide monika
    "Ficamos todos em um silêncio constrangedor por um instante."
    show monika 5a zorder 3 at f32
    m "Certo, gente!"
    m "Eu tenho uma ideia."
    show yuri 3e zorder 2 at t31
    show natsuki 2k zorder 2 at t33
    ny "...?"
    "A Natsuki e a Yuri encaram a Monika com olhares de interrogação."
    m 2b "Vamos todos para casa escrever um poema nosso!"
    m "Aí, na próxima vez que a gente se encontrar, todo mundo compartilha com os outros."
    m "Desse jeito, fica todo mundo em igualdade!"
    show monika 2a zorder 2 at t32
    show natsuki zorder 3 at f33
    n 1q "O-O quê?"
    show natsuki zorder 2 at t33
    show yuri 3v zorder 3 at f31
    y "..."
    show natsuki zorder 2 at t44
    show monika zorder 2 at t43
    show yuri zorder 2 at t42
    show sayori 4r at l41
    s "Issooo! Vamos fazer isso!"
    show monika zorder 3 at f43
    m 1a "Além do mais, agora que temos um novo membro, acho que vai ajudar todo mundo a se enturmar mais e fortalecer os laços do clube."
    m "Não é mesmo, [player]?"
    show monika zorder 2 at t43
    "O que é isso, um interrogatório?"
    "Por que essas garotas continuam me fazendo perguntas difíceis?"
    mc "Calma aí... ainda tem um pequeno problema."
    show monika zorder 3 at f43
    m 1d "Hã? O que foi?"
    show monika zorder 2 at t43
    mc "Eu nunca disse que ia entrar para o clube."
    mc "A Sayori pode ter me convencido a dar uma passada, mas eu não tomei uma decisão definitiva."
    mc "Ainda tenho outros clubes para dar uma olhada, e... hã..."
    show monika 1g
    show sayori 1g
    show natsuki 4g
    show yuri 2e
    "Meu raciocínio foi para o espaço."
    "As quatro garotas me encaram com olhares desolados."
    show monika at s43
    m 1p "M-Mas..."
    show yuri at s42
    y 2v "Desculpe, eu achei que..."
    show natsuki at s44
    n 5s "Humpf."
    show sayori at s41
    s 1k "[player]..."
    mc "V-Vocês, hã..."
    "Eu... Eu fico indefeso contra essas garotas."
    "Como é que eu vou tomar uma decisão sensata com um clima desses?"
    "Quer dizer, se escrever poemas for o preço a pagar para passar o dia a dia com a Yuri..."
    mc "...Tá bom."
    mc "Beleza, decidi então."
    mc "Eu entro para o Clube de Literatura."
    show monika 1e zorder 2 at t43
    show yuri 3f zorder 2 at t42
    show natsuki 1k zorder 2 at t44
    show sayori 4b zorder 2 at t41
    "Uma a uma, os olhos das garotas vão se iluminando."
    show sayori at h41
    s 4r "Issoo! Tô TÃO feliz~"
    "A Sayori me abraça num aperto mortal, pulando de alegria."
    mc "E-Ei--"
    show yuri zorder 3 at f42
    y 1m "Você quase me matou de susto por um instante..."
    show yuri zorder 2 at t42
    show natsuki zorder 3 at f44
    n 5q "Se você tivesse vindo só pelos cupcakes, eu ia ficar P da vida."
    show natsuki zorder 2 at t44
    show monika zorder 3 at f43
    m 5 "Então está oficializado!"
    m "Bem-vindo ao Clube de Literatura!"
    show monika zorder 2 at t43
    mc "Ah... valeu, eu acho."
    show yuri zorder 1 at thide
    show natsuki zorder 1 at thide
    show sayori zorder 1 at thide
    show monika zorder 2 at t11
    hide yuri
    hide natsuki
    hide sayori
    m 3b "Certo, pessoal!"
    m "Com isso, acho que podemos encerrar a reunião de hoje com chave de ouro."
    m "Lembrem-se da tarefa de hoje à noite:"
    m "Escrevam um poema para trazer na próxima reunião, assim podemos compartilhar!"
    "A Monika olha para mim mais uma vez."
    m 1a "[player], estou curiosa para ver como você se expressa."
    show monika 5 at hop
    m "Ehehe~"
    mc "P-Para você também, Monika..."
    "Mais uma vez eu me atropelo nas palavras na frente da Monika."
    show monika zorder 1 at thide
    hide monika
    "Sinto a ansiedade começar a borbulhar dentro de mim."
    "Enquanto isso, as garotas continuam batendo papo enquanto a Yuri e a Natsuki arrumam as coisas."
    show sayori 1a zorder 2 at t11
    s "Ei, [player], já que a gente já está por aqui, quer ir para casa comigo?"
    "É verdade — a Sayori e eu nunca voltávamos juntos para casa porque ela sempre ficava depois da aula para os clubes."
    mc "Fechou, pode ser."
    s 4q "Eba~"

    scene bg residential_day
    with wipeleft_scene

    "Dito isso, nós dois saímos da sala do clube e pegamos o caminho de casa."
    "O caminho todo, minha cabeça não para de pensar em uma das garotas:"
    show yuri 1c zorder 2 at t11
    "A Yuri."
    "Posso estar maluco, mas com certeza senti um clima entre a gente."
    "Será que eu vou curtir mesmo passar todo dia depois da aula num clube de literatura?"
    "Talvez eu possa aproveitar a oportunidade para me aproximar dela..."
    hide yuri
    with wipeleft
    "Beleza!"
    "É só eu jogar as cartas certas, e tenho certeza de que a sorte vai sorrir para mim."
    "E acho que isso começa escrevendo um poema hoje à noite..."
    "Talvez se eu escrever um poema legal, eu consiga a atenção de certa garota."
    "A Yuri disse que gostava de terror, né?"
    "Então vamos ver o que eu consigo conjurar com isso."

    stop music fadeout 2.0
    scene bg bedroom
    with wipeleft_scene
    play music t112

    "Me sento na escrivaninha."
    "Poemas..."
    "Poemas, poemas, poemas, poemas."
    "Fico repetindo a palavra sem parar na cabeça como se isso fosse me trazer inspiração."
    "*toc* *toc* *toc*"
    "Não sei o que escrever."
    "Não tô sentindo a menor inspiração."
    "Talvez se eu só despejar umas vinte palavras aleatórias..."
    "..."
    "Não, isso nunca daria certo."
    "Levanto da cadeira."
    mc "Caramba..."
    "O que eu faço?"
    "Sou um membro novo. Tenho que provar que sou bom o suficiente para fazer parte do clube."
    "Mais do que isso, eu quero impressionar."
    "Não posso me dar ao luxo de passar vergonha."
    "Já fiz isso quando disse para a Yuri que só lia mangá."
    mc "Hmm."
    mc "Aha!"
    "Eu devia dar uma passada na livraria."
    "Talvez se eu der uma estudada em poesia, consiga impressionar as garotas."
    "Pego meu caderno e saio de casa."

    stop music fadeout 2.0
    scene bg library
    with wipeleft_scene
    play music t8

    "Certo, vamos ver..."
    "Deslizo os dedos por vários livros nas prateleiras."
    "Pego alguns títulos aleatórios."
    mc "Desconectados?"
    mc "Não."
    "..."
    mc "It: A Coisa?"
    mc "Não."
    "..."
    mc "O Ladrão de Raios?"
    mc "O que eu sou, um garoto de treze anos?"
    "..."
    mc "Tem que ter algum livro decente por aqui."
    mc "Puxo outro da prateleira."
    mc "Doki Doki Outcast?"
    mc "..."
    mc "Não."
    "Um cara passa do meu lado."
    g "Caramba, é o Outcast?!"
    "Ele pega o livro."
    g "Essa história é animal."
    mc "Imagino que seja."
    "Vou para o próximo corredor."
    mc "Nossa, que inútil."
    "???" "\"O que é inútil?\""
    with vpunch
    mc "Aaah!"
    show monika 1j zorder 2 at t11
    "Dou um pulo para trás e me viro para encarar de onde veio a voz surpresa."
    mc "Ah... é você, Monika."
    m 2l "Te assustei?"
    mc "Eu? Assustado?"
    mc "Imagina."
    "Quase mijei nas calças, mas, no geral, tô de boa."
    mc "O que você tá fazendo aqui?"
    m 2b "Tô procurando uns livros sobre Chopin."
    mc "Quem?"
    m 4k "Frédéric Chopin. Ele foi um virtuoso do piano lá no começo dos anos 1800."
    "Os olhos da Monika parecem brilhar toda vez que ela fala de personalidades do passado."
    mc "Você curte piano, Monika?"
    m 2n "Não exatamente."
    m 2b "Só tô começando a aprender."
    "Piano? Sério? Uma garota talentosa assim?"
    mc "Isso é legal pra caramba, Monika."
    m "Agora é a minha vez."
    m 1b "O que você tá fazendo aqui, [player]?"
    mc "Ué..."
    m "O que eu tô fazendo aqui?"
    mc "Eu nunca viria a uma livraria por livre e espontânea vontade."
    mc "Bom, já que agora eu faço parte de um Clube de Literatura, quis me inteirar melhor sobre o assunto."
    m 5a "Tem alguma coisa em mente?"
    mc "Na real não, só estava dando uma olhada."
    m "Na seção de terror?"
    mc "Hã?"
    "Olho para cima e vejo que este corredor está marcado como 'Terror'."
    m "Será que você por acaso se inspirou em certa pessoa do clube?"
    mc "Umm... Ah..."
    m 1l "Ahaha!"
    m 1b "Você é divertido de provocar, [player]."
    "Meu rosto fica vermelho como um pimentão."
    "Meus olhos começam a desviar por reflexo."
    mc "Hmm?"
    "Avisto um vulto roxo perto do caixa."
    mc "Ei, Monika?"
    mc "Aquela ali não é a Yuri?"
    m 1g "Hã?"
    "A Monika se vira e vê a Yuri pagando por uma pilha de livros."
    mc "Que coincidência três membros do clube virem à livraria ao mesmo tempo."
    mc "Né, Monika?"
    m "..."
    "A Monika parece vidrada na Yuri."
    mc "Monika?"
    m "Hmm."
    m "Ah!"
    m 2b "Foi mal aí, [player]. É que eu acabei me distraindo."
    m 2n "[player], se importa se eu te fizer uma pergunta?"
    mc "Manda."
    m 1d "O que você achou das garotas do clube?"
    mc "Ah..."
    "A Monika parecia bem séria quando perguntou isso."
    mc "Bom..."
    mc "Como você sabe, eu e a Sayori somos melhores amigos."
    mc "A Natsuki parece legal na maior parte do tempo."
    m 2d "E a Yuri?"
    mc "O que tem a Yuri?"
    m "Lá no clube você parecia bem hipnotizado por ela."
    mc "Parecia?"
    m 5b "Parecia sim..."
    mc "*engole em seco*"
    mc "Tem certeza?"
    m "A Yuri é um ótimo reforço para o clube, mas ela é super tímida com pessoas novas."
    m "Eu ficaria muito chateada se ela fosse embora por se sentir desconfortável no clube."
    mc "Monika, eu nunca faria isso."
    m "..."
    m 5a "Bom mesmo."
    m "Só mantenha distância da Yuri, tá?"
    mc "Tem certeza de que isso é o certo a se fazer?"
    mc "Não quero isolar ela."
    m 2e "É melhor para todo mundo desse jeito."
    mc "..."
    "A Monika está agindo de um jeito muito esquisito."
    "Por que diabos eu evitaria a Yuri?"
    m 2b "Bom, agora eu preciso ir."
    m "Tchau, [player]!"
    show monika zorder 1 at thide
    hide monika
    "A Monika sai saltitante."
    "Parece que a Yuri já terminou de pagar os livros e foi embora também."
    "Por que eu faria a Yuri se sentir desconfortável?"
    "'É melhor para todo mundo desse jeito'."
    "Tem alguma coisa no jeito que a Monika falou que me deixou encucado."
    "Talvez eu só esteja me pilhando demais..."
    "No fim, acabo não comprando nenhum livro."
    "Resolvo só ir andando para casa."
    "Ainda tenho um poema para escrever."



    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0



    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

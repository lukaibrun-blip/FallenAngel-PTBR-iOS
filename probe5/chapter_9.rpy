

label chapter9:


    stop music fadeout 2.0
    scene bg bedroom
    with dissolve_scene_half
    play music t112

    "Abro os olhos com a luz do sol batendo no meu rosto."
    mc "Ugh..."
    "O sol ilumina o quarto com um brilho suave."
    "Geralmente, quando a manhã amanhece assim, significa que vem nuvem pesada por aí."
    "É bem provável que chova mais tarde."
    "Pego meu celular para checar as horas."
    mc "Caramba, vou me atrasar!"
    "Pulo da cama e começo logo a me arrumar."

    scene bg living_room
    with wipeleft_scene

    "Hoje é a segunda consulta da Yuri com o Dr. Lankton."
    "Ele pareceu bastante empolgado em continuar o tratamento dela e realmente acredita que pode ajudá-la."
    "Fico pensando no que ele vai dizer quando ela falar sobre as automutilações..."
    "A Yuri me prometeu que abriria o jogo sobre isso hoje."
    "Vou dar o meu melhor para apoiá-la."

    scene bg kitchen
    with wipeleft_scene

    "Vou até a cozinha a passos rápidos."
    "Pego o celular e dou mais uma olhada nas horas."
    mc "Não tenho muito tempo..."
    "Pego uma barra de cereal e abro a geladeira de uma vez."
    "Por sorte, lembrei de comprar leite dessa vez."
    "Despejo o leite na tigela e jogo a barra de cereal lá dentro."
    "..."
    mc "..."
    "Barra de Cereal" "..."
    mc "Ué, por que isso não tá dando certo?"
    "De repente, me dou conta do absurdo."
    mc "Ah..."
    "Tiro a barra de cereal totalmente encharcada de dentro da tigela."
    mc "Um dia ainda vou tomar um café da manhã de verdade..."
    "Pego o celular de novo e mando uma mensagem para a Yuri."
    mc "{i}A caminho.{/i} "
    "Quase que instantaneamente, ela responde."
    y "{i}Tudo bem. Estarei à sua espera.{/i} "
    "Não sei por que a Yuri faz questão de digitar de forma tão formal até em mensagem, mas acho meio fofo."
    "Termino essa minha patética desculpa de refeição e saio de casa em direção à casa da Yuri."

    stop music fadeout 2.0
    scene bg yuri_house
    with wipeleft_scene
    play music t6

    "Chego lá e toco a campainha."
    play sound doorbell
    "..."
    "A Yuri abre a porta."
    show yuri 1ca zorder 2 at t11
    y "Olá, [player]."
    mc "E aí. Pronta para ir?"
    y 3cq "Acho que sim..."
    mc "É normal ficar nervosa. Só lembre que vou estar do seu lado o tempo todo."
    y 3cs "Obrigada. Sou imensamente grata por tudo o que tem feito por mim."
    "Sinto meu rosto esquentar."
    mc "Ehh, que isso... não foi nada."
    "A Yuri tranca a porta e seguimos a caminho do consultório do Dr. Lankton."

    stop music fadeout 2.0
    scene bg waiting_room
    with wipeleft_scene
    play music t108

    "Chegamos ao consultório. O Dr. Lankton já está parado junto à porta nos aguardando."
    d "Ahh, pontuais. É um prazer revê-los."
    "Mais uma vez, cumprimento-o com um aperto de mão firme."
    "Ele se vira para a Yuri."
    show yuri 4ca zorder 2 at t22
    "Hesitante, a Yuri estende uma mão trêmula."
    "O Dr. Lankton a cumprimenta com polidez."
    d "É um prazer revê-la, senhorita."
    d "Podemos começar?"
    y 3cp "Eu quero que o [player] entre comigo!"
    show yuri 4cc
    "O Dr. Lankton e eu nos olhamos surpresos com a atitude repentina da Yuri."
    y 4cb "E... eu me sentiria muito mais confortável se ele estivesse presente."
    d "..."
    "O médico nos observa em silêncio por um instante, ponderando, até tomar uma decisão."
    d "Muito bem. Entrem na minha sala, por favor."

    scene bg office
    with wipeleft_scene

    show yuri 3co zorder 2 at t11
    "Nós o seguimos até a sala."
    show yuri zorder 2 at s11
    "Nos sentamos no sofá."
    d "Pois bem, Yuri... gostaria de começar nos dizendo algo?"
    show yuri 3cn
    "A Yuri me encara, e trocamos olhares por alguns segundos."
    "Pego a mão dela e dou um leve aperto de encorajamento."
    y 3co "Eu... e-eu gostaria de mostrar uma coisa..."
    y "Tem... tem mais uma coisa que e-eu não mencionei."
    "O Dr. Lankton a observa de maneira inquisitiva, mantendo o silêncio."
    "Ela começa a erguer a manga do casaco."
    show yuri zorder 1 at thide
    hide yuri
    "A Yuri começa a revelar a ele tudo o que havia me contado dias atrás."
    "Sobre como recorria aos cortes para escapar da realidade, e como aquilo acabou se tornando um vício incontrolável."
    "Ela relata tudo entre soluços, enquanto o Dr. Lankton permanece em silêncio, ouvindo-a atentamente com uma expressão séria, porém serena."
    "Mantenho-me calado, segurando a mão da Yuri com firmeza durante todo o relato."
    "Preciso fazer força para conter as lágrimas ao ouvir aquela história mais uma vez."
    "Por fim, ela conclui."
    show yuri 3cw zorder 2 at t11
    d "Isso é... um assunto de extrema gravidade."
    d "Com sua licença, só um instante."
    show yuri 3cv
    "O Dr. Lankton se levanta e caminha até a sua mesa de trabalho."
    "Ele digita algo no computador que se assemelha a um e-mail."
    "Em seguida, um pequeno papel é impresso."
    "Ele o pega e retorna até nós."
    show yuri 3ct
    d "Aqui está uma receita médica para antidepressivos."
    d "Eles atuam na regulação emocional e no relaxamento físico."
    d "Isso ajudará a amenizar as crises que você vem enfrentando."
    "A Yuri recebe o papel."
    y "O-Obrigada..."

    scene bg waiting_room
    with wipeleft_scene

    show yuri 3cv zorder 2 at t11
    "Após responder a mais algumas dúvidas que tínhamos, o Dr. Lankton nos acompanha até a saída da sala."
    d "Obrigado por terem vindo hoje e por compartilharem algo tão importante comigo."
    d "E, Yuri..."
    show yuri 3ct
    "Ele se inclina ligeiramente para ficar na altura do olhar dela."
    d "Tudo vai se ajeitar."
    "Ele lhe dá um sorriso acolhedor, mas a Yuri apenas o encara sem reação."
    "A carga emocional de hoje deve ter sido exaustiva para ela."
    "O Dr. Lankton regressa para o consultório."
    play sound closet_close
    "Olho para a Yuri e percebo que ela ainda está visivelmente trêmula."
    "Vejo as horas no relógio da parede."
    mc "Yuri... que tal irmos a algum lugar para relaxar um pouco? O dia hoje foi bem pesado, né?"
    y 3cv "Ehh... t-tudo bem..."
    "Saímos dali juntos."

    stop music fadeout 2.0
    scene bg park
    with wipeleft_scene
    play music t109

    "Acabamos caminhando por um parque público."
    "Me viro para ela."
    show yuri 3ca zorder 2 at t11
    mc "Isso é legal, né Yuri?"
    y 3cb "Devo admitir que é agradável tomar um pouco de ar fresco."
    y "Sinto como se um enorme peso tivesse sido tirado dos meus ombros."
    mc "Ei, Yuri, tive uma ideia bem legal."
    y 3cf "E o que seria--"
    y 3cp "Ahn!"
    show yuri zorder 1 at thide
    hide yuri
    "Seguro a mão dela e saio puxando-a em direção às árvores."

    scene bg lake_day1
    with dissolve_scene_half
    show bg lake_day1:
        subpixel True
        linear 4.0 xalign 1.0
    pause 5.0

    scene bg lake_day
    with fade

    "Me perdi um pouco no caminho, mas em poucos minutos chegamos a uma clareira."
    "Faz muito tempo desde a última vez que estive neste lugar."
    mc "Chegamos!"
    "Abro os braços num gesto meio dramático."
    "Este lugar me traz tantas lembranças boas..."
    "A Sayori e eu descobrimos esse cantinho por acaso quando éramos crianças."
    "Era o nosso esconderijo secreto."
    "Teve uma vez que ela caiu no riacho e eu tive que pular na água para tirar ela de lá."
    "Os pais dela ficaram uma fera naquele dia."
    show yuri 3cf zorder 2 at t11
    y "[player]..."
    y "Este lugar é simplesmente deslumbrante."
    mc "Não mais do que você."
    show yuri 3ce
    "A Yuri fica ali, parada no meio da clareira, admirando o espelho d'água."
    "Eu também fico observando a paisagem... mas o meu olhar está fixo em outra coisa."
    "Para mim, ela é infinitamente mais bela do que qualquer cenário."
    "Observo os cabelos violeta dela balançando suavemente com a brisa."
    "Os olhos dela brilham como estrelas enquanto admira o horizonte que parece não ter fim."
    "Seu rosto carrega uma expressão serena, de pura paz."
    "Não sei se é a minha imaginação pregando peças, mas... parece que há um feixe de sol iluminando diretamente a Yuri."
    "Exclusivamente ela."
    "Como se um raio de luz tivesse viajado milhões de quilômetros apenas para tocar o seu rosto."
    "Faz com que ela pareça reluzir."
    "Ficamos os dois ali, em silêncio na clareira, perdidos no tempo, apreciando cada um a sua própria visão."
    "Fico me perguntando o que se passa pela cabeça dela..."


    scene bg lake_afternoon
    with wipeleft_scene

    "O sol já começa a se pôr no horizonte."
    "Por fim, decido quebrar o silêncio."
    show yuri 3ci zorder 2 at t11
    mc "É melhor a gente voltar..."
    mc "Está ficando tarde."
    y 3cf "..."
    "A Yuri me olha assustada, como se eu tivesse acabado de despertá-la de um transe."
    y 3ct "Já...?"
    "Sinto um tom de decepção em sua voz."
    "Reparo que ela está encolhida, tremendo levemente."
    "Com o entardecer, o vento brando foi se tornando cada vez mais gelado."
    mc "A gente pode voltar aqui qualquer dia desses. Prometo."
    y 3cs "Tudo bem..."
    "A Yuri dá um sorriso tímido enquanto nos viramos e deixamos o lago para trás."

    scene bg park
    with wipeleft_scene

    show yuri 3cv zorder 2 at t11
    "Retornamos à trilha principal em silêncio."
    mc "Sabe... a gente podia fazer um piquenique aqui qualquer dia desses."
    show yuri 3cf
    "A Yuri ergue o olhar, visivelmente animada."
    y "Sério...?!"
    "Impossível não rir diante do tom entusiasmado na voz dela."
    "Acho que é a primeira vez que a vejo reagir de forma tão espontânea e genuína."
    mc "Com certeza."
    mc "A gente traz alguma coisa para comer, prepara um chá, traz uns livros... e vem num dia bem ensolarado."
    y 3cj "Eu..."
    y 3cb "Eu adoraria isso."
    show yuri 3cu
    "Passo o braço ao redor dos ombros da Yuri."
    "Ela nem sequer hesita."
    "Sinto a tensão do corpo dela se esvair aos poucos, como se todo o peso dos últimos tempos tivesse simplesmente deixado de existir."
    "Se ao menos bastasse um {i}estalar{/i} de dedos para fazer metade de todos os problemas desaparecerem..."
    "Dou um risinho contido."
    "E, por um breve instante, me sinto uma pessoa normal outra vez."

    stop music fadeout 2.0
    scene bg yuri_house_afternoon
    with wipeleft_scene
    play music t112

    mc "Bom, chegamos."
    show yuri 1cb zorder 2 at t11
    y "Muito obrigada por me trazer até aqui, [player]."
    mc "Imagina, sem problemas."
    "E a Natsuki ainda dizia que o cavalheirismo tinha morrido."
    mc "Bom, eu já vou... indo nessa."
    y 3ct "Tem certeza...?"
    mc "Quer dizer..."
    "É, melhor não entrar naquela conversa desconfortável de novo."
    mc "Sabe de uma coisa? Eu adoraria ficar aqui com você esta noite."
    y 3cf "Sério...?"
    mc "Ficou surpresa de eu querer passar mais tempo com você?"
    y 4ca "Não... e-é que..."
    y 4cb "Não costumam haver muitas pessoas interessadas na minha companhia."
    "Passo o braço ao redor dela enquanto entramos."
    show yuri zorder 1 at thide
    hide yuri
    mc "Pois é, Yuri..."
    mc "Mas eu não sou 'as outras pessoas'."

    scene bg yuri_house_interior_night
    with wipeleft_scene

    "Entramos e eu logo me sento no sofá."
    show yuri 3cp zorder 2 at t11
    y "[player], o que você pensa que está fazendo?!"
    mc "Quê--"
    "A Yuri me agarra e me puxa para longe do sofá com uma força surpreendente."
    mc "Opa~~!"
    mc "O que foi que eu fiz?!"
    y 3cn "E-Eu sinto muito!"
    y "Eu... eu não quis te puxar assim... é que..."
    y 3co "V-Você..."
    y 4ca "Ainda não tomou banho..."
    "..."
    y "E sentou no meu sofá."
    mc "..."
    "Solto um longo suspiro."
    "Pensando bem, devo estar caindo em suor depois de toda aquela caminhada."
    mc "Tá certo..."
    "A Yuri me observa com um olhar meio preocupado."
    mc "Do fundo do meu coração..."
    mc "Foi mal aí."
    y 3cs "Suas desculpas foram aceitas."
    "A Yuri me dá um sorriso meigo."
    mc "Bom, chega de formalidade."
    mc "Vou lá para cima tomar um banho, e depois a gente pode... sei lá..."
    mc "Ler um pouco, ou algo do tipo."
    y 3cd "Acho uma ótima ideia."
    show yuri zorder 1 at thide
    hide yuri
    "Me viro para subir as escadas."
    "Dou só alguns passos antes de me dar conta de um detalhe e voltar."
    mc "É... Yuri?"
    show yuri 1cb zorder 2 at t11
    y "Sim, querido?"
    show yuri 1ca
    "Ladeio a cabeça, surpreso."
    "Querido?"
    "Essa é nova..."
    "Até que daria para me acostumar com isso."
    "Enfim..."
    mc "É que... eu não trouxe nenhuma roupa para trocar."
    y 3cf "Ah, bem... você pode usar uma das minhas."
    mc "Como assim?"
    "A Yuri me mede de cima a baixo."
    y "Nós temos uma altura razoavelmente parecida."
    "Preciso ter uma força de vontade surreal para não fazer nenhum comentário sobre a diferença brutal de proporções entre nós dois."
    mc "Éeeeee..."
    y 3cj "O que foi, [player]? Não se sente à vontade vestindo um quimono?"
    "Sinto meu rosto esquentar tanto que parece nem haver ar-condicionado na casa."
    mc "N-Não, de boa. Eu posso usar um quimodo."
    y 3cf "Quimono."
    mc "Isso."
    y 3cb "Perfeito. Estão guardados na gaveta do meio."
    show yuri zorder 1 at thide
    hide yuri
    "A Yuri se afasta com um andar triunfante."
    "Enquanto isso, eu fico ali com a cara vermelha de orelha a orelha."
    "Acho que chegou a hora de deixar minha masculinidade de lado e vestir um pijama feminino."
    "Sem querer ser maldoso, mas que sorte a minha que a Yuri não tem muitos amigos para espalhar isso."
    "Se a Natsuki ficasse sabendo, eu nunca mais teria paz na vida."
    "Termino de subir as escadas rumo ao banheiro."

    stop music fadeout 2.0
    scene bg yuri_house_interior_night
    with wipeleft_scene
    play music t107

    "Após o banho, desço vestindo um quimono azul-escuro."
    show yuri 3nc zorder 2 at t11
    y "Ufufu..."
    "A Yuri tenta conter o riso, mas falha miseravelmente."
    mc "É, é, vai... pode rir à vontade."
    mc "Não sei você, mas eu achei que este quimono ficou excelente em mim."
    "Dou uma giradinha rápida para me exibir."
    y 1nb "Pois saiba que ficou realmente muito elegante."
    "A Yuri traz uma bandeja com um bule de chá e duas xícaras pequenas."
    "Aparentemente ela também aproveitou para vestir um pijama."
    "O chá acabou de ser feito, a julgar pela fumaça suave que sobe do bule."
    y 1nj "Pensei que poderíamos nos sentar para tomar um chá enquanto escutamos a chuva."
    "Eu estava tão preocupado com o meu visual que nem tinha reparado no temporal caindo lá fora."
    mc "Ah, legal. Acho uma ótima ideia."
    y 1nb "Importa-se de subirmos? A janela do meu quarto é bem mais ampla."
    mc "De jeito nenhum, vamos lá."

    scene bg yuri_bedroom_night
    with wipeleft_scene

    "Assim que entramos no quarto dela, me sento na cama."
    show yuri 3nu zorder 2 at t11
    "A Yuri serve o chá para nós dois e me entrega uma das xícaras."
    mc "Obrigado."
    "Logo depois, ela alcança um livro na mesa."
    y 3nt "Você se importaria se... nós o terminássemos hoje?"
    "{i}Isolamento Infinito{/i}."
    "O livro que dividi com a Yuri ao longo dos últimos meses."
    "Uma narrativa sombria sobre perda que acabou por nos aproximar... e agora chegamos ao capítulo final."
    mc "Com certeza. Vamos nessa."
    show yuri 3nu
    "Um leve sorriso surge no canto dos lábios dela."
    show yuri zorder 2 at s11
    "Xícaras em mãos, assumimos a nossa posição de leitura de costume."
    "Contudo, desta vez, nossos corpos estão ainda mais próximos."
    "Por um longo momento, permanecemos em silêncio, bebericando o chá, lendo e apreciando o som da chuva."
    "Até que alcançamos as últimas linhas da página final."

    $ fixedsay = True
    window hide
    with Pause(1)
    window show
    with Pause(1)
    $ nvl_enable = True
    mcnvl "Sentado no canto desta cela."
    mcnvl "Sinceramente, não sei o que é pior."
    mcnvl "Estar cercado por quatro paredes de concreto ou o fato de estar completamente sozinho."
    mcnvl "Se existe algo universal entre os seres humanos, é o pavor da solidão."
    mcnvl "A maioria das pessoas consegue encarar a ideia da morte..."
    mcnvl "Muitos não temem lugares fechados, aranhas ou a escuridão."
    nvl clear
    mcnvl "Mas a solidão..."
    mcnvl "Não há nada no mundo mais aterrador do que ela."
    mcnvl "Pois, na solidão, não há ninguém ao seu lado para ajudá-lo a enfrentar seus próprios monstros."
    nvl clear
    mcnvl "Olho para a pequena fresta no alto da cela."
    mcnvl "A sakura..."
    mcnvl "Está em flor."
    mcnvl "Deve ser primavera, afinal."
    mcnvl "O que significa que estou trancado aqui há..."
    mcnvl "Na verdade, já perdi a conta."
    mcnvl "Como medir o tempo quando nem ao menos se enxerga a luz do sol?"
    nvl clear
    mcnvl "Encaminho o olhar para o meu braço enfaixado."
    mcnvl "Já me vi sucumbir à loucura, recobrar a lucidez e despencar no abismo novamente."
    mcnvl "É um ciclo sem fim."
    mcnvl "Passei tanto tempo aqui que aprendi a reconhecer o exato momento em que minha sanidade escorre pelas mãos."
    mcnvl "Até as minhas alucinações já não se dão ao trabalho de falar comigo."
    nvl clear
    mcnvl "\"BUM! BUM! BUM!\""
    mcnvl "Estrondos monstruosos ecoam do outro lado da porta."
    mcnvl "Corro até o centro da cela e fico a encarar a madeira."
    mcnvl "As batidas ficam cada vez mais violentas!"
    mcnvl "Mais e mais próximas!"
    mcnvl "Até que, de repente, cessam..."
    nvl clear
    mcnvl "Permaneço imóvel no meio do quarto, o coração martelando no peito."
    mcnvl "A atmosfera está densa, sufocante."
    mcnvl "Não ouso produzir o menor ruído, temendo romper o frágil silêncio."
    mcnvl "Meus olhos não se desviam da pesada porta de aço que me manteve prisioneiro."
    mcnvl "Um rangido metálico ensurdecedor ecoa por todo o ambiente."
    mcnvl "Cubro os ouvidos por reflexo, sem jamais desviar o olhar."
    mcnvl "Prendo o fôlego."
    mcnvl "E a porta se abre devagar..."
    nvl clear
    window hide
    $ nvl_enable = False
    with Pause(0.5)
    window auto
    $ fixedsay = False

    mc "Espera... o quê?"
    mc "É só isso?"
    "Olho para a Yuri."
    y 3nt "Acho que agora só nos resta aguardar o lançamento do segundo volume."
    "Solto um suspiro frustrado."
    mc "É... faz sentido."
    "Apoio o livro sobre a mesa de cabeceira."
    mc "Mas eu gostei bastante."
    y 3ns "Sério...?"
    mc "Com certeza."
    mc "Obrigado por compartilhar esta leitura comigo."
    show yuri 3nu
    "A Yuri cora, tentando disfarçar a alegria com um sorrisinho tímido."
    "Continuamos ali, ouvindo a chuva bater do lado de fora."
    show yuri 3nw
    "Com o chá já no fim, a Yuri solta um bocejo discreto."
    mc "Cansada?"
    y 3nl "Uhum..."
    "Ela fecha os olhos e apoia a cabeça suavemente no meu ombro."
    "Nos reclinamos juntos, apreciando o som do mundo exterior."
    "A melodia constante das gotas de chuva continua a ressoar sobre o telhado."
    y "[player]...?"
    mc "Oi?"
    y 3nh "Pode ser uma pergunta um pouco estranha, mas..."
    y "Por que os seus pais nunca estão em casa?"
    mc "Ehhhh..."
    y 3nn "Ah, perdoe-me! Se for um assunto muito pessoal, você não precisa--"
    mc "Não, imagina, está tudo bem."
    show yuri 3nt
    mc "Acho que é importante você saber disso."
    "Envolvo meus braços ao redor dela e a trago para mais perto."

    scene black
    with dissolve_scene_full

    show yuri zorder 1 at thide
    hide yuri
    show y_cg8-a at cgfade
    with dissolve_scene_half
    show rain as rain1 at move_diag(0)
    show rain2 as rain2 at move_diag(0.3)
    show rain3 as rain3 at move_diag(0.6)
    show rain4 as rain4 at move_diag(0.9)
    $ persistent.cg_viewed[3] = True


    "O ruído sereno da chuva preenche todo o ambiente."
    "Sinto nossos corações pulsando quase em sincronia com o ritmo das gotas que batem no telhado."
    mc "Quando eu era mais novo, devia ter uns dez ou onze anos, meus pais passaram por uma crise financeira terrível."
    mc "Eu era muito pequeno, então não me recordo de todos os detalhes..."
    mc "Mas me lembro perfeitamente do dia em que me colocaram sentado e disseram que iam se divorciar."
    mc "Eles pediram para eu escolher com qual dos dois queria morar."
    mc "Sei que parece uma responsabilidade pesada demais para um garoto daquela idade, mas eles só queriam ter certeza de que eu ficaria bem."
    mc "No fim das contas, optei por ficar com meu pai... e minha mãe se mudou."
    y "Sinto tanto por isso..."
    mc "Está tudo bem."
    mc "Já faz bastante tempo."
    mc "Depois de ir embora, ela conseguiu um cargo num banco grande e foi morar longe."
    mc "Ainda assim, dei sorte dos dois serem maduros e concordarem em continuar presentes na minha criação."
    y "É uma bênção ter dois pais que verdadeiramente se preocupam com você."
    mc "Era exatamente o que eu pensava."
    mc "Mas aí os negócios do meu pai faliram e nos vimos de novo num buraco sem fundo."
    mc "Sem alternativa, ele acabou se alistando no exército."

    show y_cg8-b at cgfade
    show rain as rain1 zorder 3 at move_diag(0)
    show rain2 as rain2 zorder 3 at move_diag(0.3)
    show rain3 as rain3 zorder 3 at move_diag(0.6)
    show rain4 as rain4 zorder 3 at move_diag(0.9)
    $ persistent.cg_viewed[4] = True

    y "Ele... o deixou sozinho?"
    mc "Praticamente."
    mc "Com a falência, ele não tinha recursos para me sustentar. E como minha mãe morava do outro lado do mundo, ela tampouco tinha como me levar."
    mc "A única alternativa viável para o meu pai conseguir renda foi se alistar."
    mc "O exército paga um salário a ele, e a maior parte vai direto para custear a casa, as contas e os impostos."
    mc "Já a quantia que a minha mãe envia, uso para comprar comida e cobrir pequenas despesas."
    mc "Não é nenhuma fortuna, mas dá para sobreviver sem passar necessidades."
    mc "Então... materialmente não me falta nada, mas às vezes a solidão aperta."
    mc "Passar meses a fio sozinho numa casa vazia..."
    hide y_cg8-b
    "A Yuri me contempla com um olhar profundo."
    "Seus olhos estão marejados."
    "Com delicadeza, ela ergue a mão e roça o polegar na minha bochecha."
    "Só então me dou conta de que estava chorando em silêncio durante todo o relato."
    "A Yuri me envolve num abraço apertado e aninha o rosto no meu peito."
    y "Obrigada..."
    mc "Pelo quê...?"
    y "Por confiar a mim a sua história."
    "Sinto meu corpo finalmente relaxar."
    "Passo a mão pelos seus cabelos e afago levemente sua cabeça."
    "O ritmo suave da respiração dela vai aos poucos acalmando o meu peito."
    "Fecho os olhos, embalado pela melodia constante da chuva caindo no telhado."

    scene black
    with fade

    "Me reclino para trás na cama."
    "Ficamos ali deitados juntos, aproveitando o aconchego um do outro."
    y "[player]... você me promete uma coisa?"
    mc "O que seria?"
    y "Quando a continuação do livro sair... {i}O Guia da Sakura{/i}... nós poderemos ler juntos novamente?"
    "Fico em silêncio por um breve momento."
    mc "Achei que isso nem precisasse ser dito."
    y "Bem... eu não queria presumir nada precipitadamente."
    mc "Compreensível."
    "Afago os cabelos macios dela com ternura."
    mc "Prometido. Assim que o livro for lançado, vamos lê-lo juntos."
    "A Yuri não responde com palavras; apenas me abraça com mais força."
    y "Eu amo você, [player]."
    mc "Eu também te amo."
    "Lá está aquela palavra outra vez."
    "Um sentimento cujo peso e dimensão eu ainda tento compreender totalmente."
    "Ainda assim, eu a pronuncio do fundo do coração."
    "Porque não existe nenhuma outra palavra no mundo capaz de traduzir o que sinto agora."
    "A voz suave dela sussurra um boa-noite..."
    "E eu aos poucos vou adormecendo em seus braços."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0





    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

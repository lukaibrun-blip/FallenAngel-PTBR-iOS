


label chapter17:






    stop music fadeout 2.0
    scene bg act4
    with dissolve_scene_half
    pause 5.0


    $ style.say_dialogue = style.normal
    $ renpy.call_screen("dialog", "Você desbloqueou um poema especial. Gostaria de lê-lo?", ok_action=Return())

    call showpoem (poem_Denial) from _call_showpoem_8


    stop music fadeout 2.0
    scene bg hospital_room
    with dissolve_scene_half

    "Pela segunda vez hoje, me vejo no hospital."
    "Do outro lado desta vez. O pronto-socorro."
    "Sento nos lençóis brancos e engomados da cama de hospital, usando uma tipoia no braço direito."
    "Sem a adrenalina, dependo dos analgésicos para me manter estável."
    "Minhas lembranças só vêm aos pedaços."
    "Fui visitar a Sayori no hospital..."
    "Esbarrei na Monika..."
    "Encontrei um frasco cheio de comprimidos..."
    "Arrombei a porta da Yuri..."
    "E então liguei para a emergência."
    "Minha cabeça ainda está latejando."
    "Dói fisicamente me lembrar do que acabou de acontecer."
    "Meus olhos percorrem as quatro paredes ao meu redor."
    "Estico o pescoço para olhar lá fora, em direção ao pronto-socorro."
    "Enfermeiros e médicos passam por lá de vez em quando."
    "Finalmente, uma enfermeira entra."
    nn "Olá."
    mc "Ah... Olá..."
    nn "Como você está se sentindo?"
    "Não sei como responder."
    "Minha mente está entorpecida pelos analgésicos e pelo choque."
    "A enfermeira então começa a me fazer perguntas para avaliar meu estado mental."
    nn "Você pode me dizer o seu nome?"
    mc "Sim."
    "O choque é uma droga pesada."
    nn "Qual é o seu nome?"
    mc "Ah. Ahm, [player]."
    "Ela continua lendo algumas anotações no computador."
    nn "Você sabe que dia é hoje?"
    mc "Uhn..."
    "Tivemos nossa consulta com o Dr. Lankton no sábado, que foi ontem, então..."
    mc "Domingo."
    "A enfermeira acena com a cabeça."
    nn "E você sabe onde está?"
    "As paredes familiares até demais respondem por mim."
    mc "No hospital..."
    "Encaro a tipoia azul-marinho no meu braço."
    nn "Você deslocou o braço."
    nn "Conseguimos colocá-lo de volta no lugar, mas vai levar um tempo para sarar completamente."
    nn "É melhor mantê-lo na tipoia por enquanto."
    mc "Yuri..."
    mc "Onde está a Yuri?"
    nn "A garota que veio com você?"
    nn "Desculpe, não sou a enfermeira dela."
    nn "Acho que ela está sendo atendida por um médico no fim do corredor..."
    "Dou um pulo da cama e saio do quarto."

    scene bg hospital
    with wipeleft_scene

    "A enfermeira chama."
    nn "Ei, espere!"
    "Continuo correndo pelo corredor."
    d1 "Opa, calma aí, garoto."
    "Um homem de jaleco branco intercepta meu caminho."
    mc "Você é o médico?"
    d1 "Sou médico, sim."
    d1 "Espere..."
    d1 "Você é aquele que veio com aquela garota..."
    mc "A Yuri?!"
    mc "Onde ela está?! Ela está bem?!"
    "A expressão no rosto do médico diz tudo."
    play music t101
    d1 "Por que não nos sentamos?"
    "Ele põe a mão no meu ombro, mas eu a afasto com um tapa."
    mc "Não..."
    mc "Não, eu não acredito em você."
    mc "Deixe-me vê-la."
    mc "Onde ela está?"
    d1 "Sinto muito."
    d1 "Quando conseguimos atendê-la, já era tarde demais."
    mc "Você está mentindo..."
    mc "Você está mentindo..."
    mc "Ela não está morta."
    mc "Ela não..."
    "Minha mente trava, incapaz de formular qualquer reação."
    "Vejo seguranças virando o corredor, vindo rápido na minha direção."
    "O médico faz um sinal com a mão para que eles esperem."
    "Acabo desabando em um banco de madeira."
    "O médico se ajoelha na minha frente e põe a mão no meu ombro mais uma vez."
    "Escondo o rosto nas mãos."

    scene black
    with fade

    mc "Isso não pode ser verdade..."
    mc "Isso não pode ser verdade..."
    mc "Isso não é verdade."
    "Aprendi uma coisa sentado neste banco agora mesmo."
    "O banco onde dizem a uma garotinha que ela tem câncer."
    "O banco onde uma criança descobre que seu pai teve um ataque cardíaco fatal, ou onde uma mãe ouve que seu filho sofreu um acidente de carro horrível."
    "O mesmo banco onde me dizem que a única coisa no mundo com a qual eu me importava foi arrancada de mim..."
    "Exatamente o mesmo banco..."
    "Onde aprendi que o amor não é algo tangível."
    "..."
    "O amor verdadeiro só existe em momentos."
    "E, no instante seguinte, ele vai embora antes mesmo de você perceber que o tinha."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0







    $ style.say_dialogue = style.normal
    $ renpy.call_screen("dialog", "Você desbloqueou um poema especial. Gostaria de lê-lo?", ok_action=Return())

    call showpoem (poem_Anger) from _call_showpoem_9

    scene bg splash4
    with dissolve_scene_half
    play music t108
    pause 3.0

    scene bg office
    with fade

    mc "Doutor... você já olhou pra alguém e sentiu seu coração simplesmente derreter?"
    d "Sinto muito pelo que aconteceu."
    mc "Eu ainda não consigo acreditar que ela se foi... de verdade."
    "Ele anota algumas coisas no bloco de notas."
    d "Como tudo isso faz você se sentir?"
    mc "Vazio..."
    mc "Eu não sinto mais nada. De verdade."
    mc "É difícil de explicar, na verdade."
    mc "Você sabe qual é a sensação do nada, Doutor?"
    d "Sua mente teve um tempo para processar o choque inicial."
    d "Essa fase pode ser muito perigosa para você."
    d "Muitas emoções diferentes podem vir à tona."
    mc "Olha, você não pode só me passar um remédio ou algo assim pra eu ir embora?"
    d "Nós vamos chegar lá. Não posso simplesmente te receitar algo de imediato."
    "Meus olhos correm pelas paredes do consultório."
    d "Pode me dizer o que está passando pela sua cabeça?"
    mc "O que está passando pela minha cabeça..."
    "Repito de forma distante."
    mc "O que está passando pela minha cabeça?"
    d "É bom distrair a mente do que aconteceu."
    mc "Você não ententendo, Doutor."
    mc "Eu não consigo tirar aquilo da cabeça."
    "Minha voz falha a cada palavra."
    d "O que você quer dizer?"
    mc "Você não estava lá!"
    stop music fadeout 10.0
    "Começo a elevar a voz com ele."
    mc "Você não viu a expressão nos olhos dela!"
    mc "Você não teve que sentar numa ambulância e explicar pros paramédicos o que tinha acontecido!"
    mc "Você não teve que reviver cada segundo enquanto era interrogado pela polícia!"
    mc "Você não é a pessoa..."
    mc "Que toda... santa vez..."
    mc "...Toda santa vez que eu fecho os olhos, Doutor..."
    mc "Eu só consigo vê-la."
    mc "...Sentada naquela banheira."
    d "..."
    mc "*fungada*"
    mc "Eu só quero arrancar essa imagem da minha cabeça."
    mc "É por isso que preciso que você me passe uns remédios, qualquer coisa."
    d "Tudo bem..."
    "Olho para ele."
    d "Vai ficar tudo bem."
    d "Posso te dar uma receita com base no que você estiver sentindo."
    d "Então continue me contando o que está sentindo."
    play music t104
    with vpunch
    mc "Eu não sinto nada!"
    "Grito com ele e bato o punho na mesa."
    mc "Eu só não entendo!"
    mc "Eu fiz tudo certo!"
    mc "Eu fiz tudo o que podia, mas não foi o bastante!"
    d "Como isso faz você se sen-- {nw}"
    with vpunch
    mc "Para de me perguntar como eu tô me sentindo, porra!!!"
    "Me levanto num pulo."
    d "Por favor, [player]."
    mc "Não vem com essa conversa pra cima de mim!"
    "Aponto o dedo para ele com raiva."
    mc "Você não tá nem aí pra mim!"
    mc "Eu sou só mais um paciente pra você."
    mc "Você não se importa comigo, nem com a Yuri, nem com ninguém!"
    mc "Para você, somos todos iguais."
    mc "Apenas mais um cheque no fim do mês."
    "Minhas palavras saem cuspidas e ríspidas da minha boca."
    mc "Somos só um jeito de você sustentar seu estilo de vida de luxo."
    mc "Talvez umas joias caras pra sua esposa, ou... ou umas férias divertidas com os seus filhos!"
    mc "É só isso que a gente significa pra você!"
    d "Você sabe que isso não é verdade."
    d "Eu escolhi essa profissão porque quero ajudar pessoas que não conseguem se ajudar sozinhas."
    "Ando de um lado para o outro pelo consultório."
    "Minha voz falha sob o peso da raiva."
    mc "Só me devolve a minha vida!!!"
    stop music fadeout 3.0
    play sound fall
    with vpunch
    "Pego a mesa de centro e a viro de ponta-cabeça."
    "Papéis voam pelo ar enquanto o médico recua instintivamente."
    "Canetas se espalham ruidosamente pelo chão."
    mc "Você senta nessa sua cadeira, me faz umas perguntas e depois me manda embora!"
    mc "Você fala de trauma como se soubesse o que eu tô passando!"
    mc "Você vê tantas pessoas com tantos problemas diferentes, e mesmo assim..."
    mc "Você olha pra todas elas do mesmo jeito."
    "..."
    mc "Então quem é o verdadeiro louco aqui, Doutor?"
    d "..."
    "Ele fica ali, estático, como se estivesse congelado."
    mc "Foi o que pensei..."
    mc "Eu tô vazando daqui."
    d "[player], por favor."
    "Saio batendo a porta como um furacão, sem olhar para trás."

    scene bg living_room_afternoon
    with wipeleft_scene


    "Sento amargurado no sofá e enterro o rosto nas mãos."
    "Minhas mãos tremem de raiva."
    "Passo os dedos pelo cabelo até virar um ninho bagunçado."
    "Lágrimas começam a escorrer pelo meu rosto."
    "Lágrimas de pura frustração e ansiedade."
    "Minhas pernas me impulsionam de volta para cima num piscar de olhos."
    "Por algum motivo, não consigo ficar parado."
    "Começo a andar de um lado para o outro na sala."
    "Meus olhos não param quietos, encarando cada canto da casa."
    "Parando pra pensar, acho que não fixei o olhar em nada estático o dia inteiro."
    play music t104
    mc "AAAAAAAGHH!!!"
    "Grito a plenos pulmões para soltar toda a raiva acumulada no meu peito."
    mc "AAAAAAAAGGGHHHHH!!!"
    "Desabo de volta no sofá, completamente exausto."
    "Minha respiração fica pesada e descompassada."
    "Mesmo assim, a frustração recusa a ir embora."
    "Me debruço no sofá e pego um vaso de planta."
    play sound glassbreak
    "Atiro-o longe, e ele se estilhaça contra a parede."
    "Cacos voam para todas as direções."
    "..."
    "Meu coração continua batendo feito louco."
    "Se continuar assim, sinto que meu peito vai explodir."
    "Jogo meu corpo contra a parede."
    with vpunch
    "Com um baque seco, meus nós dos dedos colidem contra a parede."
    with vpunch
    "De novo."
    with vpunch
    "De novo."
    with vpunch
    "De novo!"
    "Meu punho atravessa a parede."
    "Puxo minha mão de volta, devagar."
    "Meus nós dos dedos estão cobertos de sangue."
    "Meu braço direito numa tipoia e minha mão esquerda sangrando."
    "Olho no vazio para o sangue e a pele esfolada nos meus nós dos dedos."
    "É engraçado como a mesma cor usada para representar o amor também representa a raiva."
    "No fim, acho que são a mesma coisa."
    "Ambos podem destruir tudo em questão de segundos."
    "Ambos só terminam em dor..."
    play sound fall
    "..."
    "Meu corpo cede e eu caio no chão."
    "E assim como eu, todo o meu mundo desaba junto."
    "Fico ali deitado, sem forças."
    "Aperto o punho até os nós dos dedos ficarem esbranquiçados."
    mc "*suspiro*"
    "Deixo escapar um suspiro pesado."
    "Com o tempo, meu corpo relaxa e a cor das minhas mãos volta ao normal."
    "Meu coração continua batendo num ritmo descompassado."
    "Olho para os meus ferimentos."
    mc "Eu só não entendo..."
    mc "Por que eu?"
    "A exaustão física finalmente vence minha mente acelerada, e acabo adormecendo."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0






    $ style.say_dialogue = style.normal
    $ renpy.call_screen("dialog", "Você desbloqueou um poema especial. Gostaria de lê-lo?", ok_action=Return())

    call showpoem (poem_Bargaining) from _call_showpoem_10

    stop music fadeout 2.0
    scene bg living_room
    with fade

    "Acordo no chão da sala."
    "Meu corpo parece chumbo."
    "Mal consigo me lembrar dos últimos dias."
    "Tento me levantar."
    mc "Uuuuggggghh..."
    "Cada músculo do meu corpo grita de dor."
    "Juntando as poucas forças que me restam, me apoio no sofá."
    "Olho em volta no cômodo."
    "Esticando o pescoço, vejo os cacos do vaso espalhados."
    "É estranho ficar isolado por tanto tempo."
    "Sempre vivi numa casa vazia, mas esta é a primeira vez que me sinto realmente sozinho."
    "Dizem que a solidão é um medo universal de qualquer ser vivo."
    mc "Por que não podia ter sido eu..."
    "Me levanto devagar e começo a andar de um lado para o outro."
    play music t3g
    "Meus olhos saltam de um canto a outro."
    "O buraco na parede."
    "O vaso quebrado."
    "Meus nós dos dedos sangrando."
    "Meu braço na tipoia."
    mc "Tem mais alguma coisa nisso... eu sei que tem."

    scene bg kitchen
    with wipeleft_scene

    "Pego um bolo de papel, uma caneta e começo a anotar tudo."
    "Com um braço na tipoia e a mão machucada, o resultado parecem mais rabiscos desconexos."
    "Continuo a colocar meus pensamentos desconexos no papel."
    "Para qualquer um, pareceria só uma bagunça de linhas aleatórias... mas para mim é a linha do tempo de tudo o que aconteceu."
    "Olho para a bagunça na minha frente."
    mc "Por onde eu começo?"
    mc "O que eu podia ter mudado?"
    "..."
    mc "Eu devia ter chegado na casa dela mais cedo..."
    mc "Ou será que já era tarde demais?"
    mc "Antes disso."
    "Passo os olhos por diferentes partes dos rabiscos."
    mc "O que provocou isso?"
    mc "A discussão?"
    mc "As mensagens?"
    mc "Os garotos?"
    mc "Os remédios?"
    "Antes disso."
    "A vida em casa da Yuri."
    mc "Se eu ao menos tivesse conhecido ela antes..."
    mc "Não, não, não."
    mc "Eu devia ter impedido a Monika de contar pra todo mundo."
    "Minha mente salta de um pensamento para o outro."
    mc "Eu devia ter prestado mais atenção naquelas mensagens."
    mc "Eu devia ter ficado em cima da Yuri pra ter certeza de que ela tava tomando os remédios."
    mc "Como eu não percebi que ela não tava tomando os remédios?!"
    "Grito para a cozinha vazia."
    "..."
    "Sem resposta."
    mc "Tudo bem."
    mc "Tá tudo bem."
    mc "Eu tô bem."
    "O monte de papel no balcão diz o contrário."
    mc "Se eu não tivesse demorado tanto pra arrombar aquela porta..."
    mc "Ou se tivesse ligado pra emergência antes..."
    "Todos esses pensamentos se transformam num furacão na minha cabeça."
    "Dá até tontura."
    mc "E se eu não tivesse ido visitar a Sayori no hospital?"
    mc "Só pode ter sido isso."
    mc "Aquilo me fez perder tempo demais."
    "Ou será que a Yuri já tinha se ido logo cedo?"
    mc "Eu devia perguntar pra ela."
    "Mas como eu faria isso?"
    "Olho para o teto."
    mc "Ei..."
    mc "Tem alguém aí?"
    mc "Eu quero fazer um acordo..."
    "Mais uma vez, silêncio."
    mc "Tem alguma chance de eu ter a Yuri de volta?"
    mc "Eu te pago..."
    "..."
    mc "Eu prometo virar uma pessoa melhor, é isso que você quer ouvir?!"
    "Grito mais alto para o teto."
    "Abaixo a cabeça de vergonha e me pego encarando aquela bagunça de papéis de novo."
    "Sussurro para mim mesmo."
    mc "Eu tô enlouquecendo..."
    stop music fadeout 2.0
    play sound doorbell
    "Dou um tranco com o som repentino da campainha."

    scene bg entrance
    with wipeleft_scene

    "Abro a porta com o mínimo de esforço."
    play sound closet_open
    show natsuki 2bn zorder 2 at t11
    "A Natsuki aparece do outro lado."
    play music t112
    n "Ué... oi."
    mc "Que 'oi' o quê..."
    "Murmuro minha resposta sem entusiasmo algum."
    n 2bm "Posso entrar?"
    mc "Acho que sim."
    show natsuki zorder 1 at thide
    hide natsuki
    "Me viro e volto para a sala."
    "Pouco me importa se a Natsuki vem atrás."

    scene bg living_room
    with wipeleft_scene

    "Ela me segue até a cela que eu chamo de casa."
    show natsuki zorder 2 at t11
    n 1bc "E aí... você tá bem?"
    mc "Acho que sim."
    "Não olho para ela."
    "Em vez disso, fico curvado, encarando o chão atrás dela com o olhar vago."
    "A Natsuki dá uma olhada ao redor."
    show natsuki 1bu
    "O olhar dela bate no buraco na parede."
    show natsuki 1bn
    "Depois em mim."
    show natsuki 1bu
    "Depois no vaso quebrado."
    show natsuki 1bn
    "Depois em mim."
    show natsuki 1bu
    "Depois nos rabiscos espalhados pelo balcão."
    show natsuki 1bn
    "E de volta para mim."
    n 3bm "[player]--"
    "Faço um gesto desdenhoso com a mão."
    mc "Eu não quero ouvir."
    mc "Eu só..."
    mc "Quero um pouco de silêncio. Por favor."
    show natsuki 1bn
    "Ela abre a boca para protestar, mas acaba se calando."
    n "..."
    mc "..."
    n "..."
    mc "..."
    "O silêncio é algo frágil."
    "Pode ser destruído por um simples deslize de língua."
    "Dá até pra se perguntar..."
    "Como algo tão pesado consegue ser tão delicado ao mesmo tempo?"
    mc "Por quê?"
    n 1bm "Por que o quê?"
    mc "Por que você veio aqui?"
    n "Pra ver como você tá."
    mc "Por quê?"
    mc "Ficou com pena de mim?"
    mc "Com medo de eu me matar?"
    mc "Com medo de eu pular da ponte mais próxima só pra poder encontrar a Yuri?!"
    n 1bn "..."
    mc "Vocês são todos iguais."
    mc "Você, aquele médico, os moleques da escola..."
    mc "Eu."
    mc "Tentei ser diferente... eu juro que tentei."
    n 3bm "Você era diferente."
    mc "Se isso fosse verdade, a Yuri ainda estaria viva."
    "Luto com todas as forças para prender as lágrimas."
    "O peso da tristeza me sufoca por completo."
    n "Ela amava você de verdade."
    mc "Eu sei."
    mc "É por isso que dói tanto."
    "..."
    "Desvio o olhar da Natsuki, tentando esconder que estou chorando."
    mc "Você pode... por favor, ir embora?"
    n 1bm "Eu não--"
    mc "Eu vou ficar bem."
    "Tento tranquilizá-la."
    mc "Eu só... preciso de um tempo sozinho pra pensar."
    mc "Obrigado por vir me ver."
    mc "Sei que você veio na melhor das intenções, mas prefiro ficar sozinho agora."
    n 1bn "..."
    "Ela fica ali parada, em silêncio, por um instante."
    n 3bq "Eu queria tanto poder voltar no tempo..."
    n "Sério, eu daria tudo por isso."
    n 3bc "Mas a gente não pode, [player]. "
    n "Eu sinto muito, de verdade, pelo que aconteceu."
    n "Eu me sinto igual a você. Todo esse tempo a minha amiga tava sofrendo e eu nem percebi."
    n 4bq "Tem noites que eu nem consigo dormir, pensando onde foi que a gente errou."
    n "O que eu podia ter feito pra mudar tudo."
    n 4bc "Mas não adianta nada deixar isso te corroer por dentro."
    n "Você precisa aprender a viver com o que aconteceu."
    "Ela encara o chão, cabisbaixa."
    n 2bu "Pelo menos... eu tô tentando..."
    "Ela se recompõe e volta a me encarar."
    n 1bm "Cedo ou tarde, você vai ter que aceitar o que aconteceu."
    n "Eu sei que é horrível, mas..."
    n "O tempo cura tudo."
    mc "..."
    stop music fadeout 2.0
    show natsuki zorder 1 at thide
    hide natsuki
    play sound closet_close
    "Dito isso, ela dá meia-volta e sai da minha casa."
    "Ela tá errada..."
    "O tempo não cura ferida nenhuma."
    "O tempo só te deixa anestesiado pra dor."
    "Volto a encarar o teto."
    mc "Eu só queria ela de volta."
    mc "Só queria abraçar ela de novo."
    mc "Olhar nos olhos dela pela última vez..."
    mc "..."
    mc "Só me deixa dizer adeus..."
    "Caio de joelhos."
    "Tô no mesmo lugar onde acordei hoje cedo."
    "Ali mesmo, no chão duro, fecho os olhos mais uma vez."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0





    $ style.say_dialogue = style.normal
    $ renpy.call_screen("dialog", "Você desbloqueou um poema especial. Gostaria de lê-lo?", ok_action=Return())

    call showpoem (poem_Depression) from _call_showpoem_11

    scene bg bedroom_night
    with dissolve_scene_full
    play music t105

    "Acordo no susto, coberto de suor frio."
    "Olho ao redor no meu quarto."
    "Como foi que eu vim parar aqui?"
    "A última coisa de que me lembro foi a Natsuki vindo aqui ontem."
    "Isso foi ontem?"
    "Que dia é hoje?"
    "Olho pela janela."
    "Não vejo nada além de um imenso cinza."
    "Tento sair da cama e caio direto de joelhos."
    mc "Uuuhhhhaaaaggh..."
    "Minha cabeça está latejando."
    "Vou arrastando os pés até o banheiro para molhar o rosto."

    scene bg bathroom
    with wipeleft_scene

    "Abro a torneira e jogo água fria no rosto."
    "Por cima do barulho da água correndo, ouço um som sinistro."
    "???" "\"Seu fracassado.\""
    mc "Hã?"
    "Levanto a cabeça num baque e dou de cara com o meu reflexo."
    "Ele ostenta um sorriso torto no rosto."
    mc "O-O que tá acontecendo?"
    i "Você não conseguiu salvá-la."
    i "Qual é o seu problema?"
    i "Sabe o quanto você era importante pra ela?"
    mc "P-Para com isso."
    i "Você deixou ela morrer sozinha."
    mc "Não."
    mc "Para com isso!"
    i "Ela morreu sozinha!"
    mc "Cala a boca!"
    "Tampo os ouvidos com as mãos."
    "Aperto com tanta força que minhas orelhas começam a doer por dentro."
    mc "Você não é real."
    i "Ah, eu sou tão real quanto você."
    i "Afinal... eu sou só o seu reflexo."
    "Ele — ou eu — diz isso na maior naturalidade."
    i "Você não tem como fugir de si mesmo."
    mc "Para de falar comigo!"
    i "Sabe o quanto você significava pra ela?"
    mc "Por que você tá fazendo isso?"
    i "Você era tudo pra ela."
    i "E aí você simplesmente gritou na cara dela!"
    mc "Isso é loucura..."
    i "Loucura?"
    i "Eu já te contei qual é a definição de loucura?"
    mc "Cala a boca!"
    mc "Por favor..."
    "Encosto a cabeça na bancada."
    "Minhas lágrimas transbordam e caem pesadas no chão."
    i "Desse jeito você vai ter que colocar uma placa de 'piso molhado'."
    mc "Vai pra merda!"
    i "Opa, não é assim que se fala com você mesmo."
    mc "Eu te odeio."
    i "Você parece esquecer que eu sou você."
    i "Ou seja: você se odeia."
    i "Faz todo o sentido, se parar pra pensar."
    i "Você tá furioso, deprimido, em negação."
    i "Esses termos parecem familiares..."
    mc "Eu não tô deprimido."
    i "Então por que tá chorando tanto?"
    i "Por que fica gritando quando não tem ninguém pra te ouvir?"
    i "Só espero que você não tente se enforcar."
    mc "CALA A BOCA!"
    play sound glassbreak
    with vpunch
    stop music fadeout 1.0
    "Meto um soco na cara do meu reflexo."
    "Os cacos estilhaçados despencam no chão com um barulho ensurdecedor."
    "Encaro os cacos no chão."
    "Com as mãos trêmulas, pego um caco longo de vidro."
    "Ele é largo o bastante só pra refletir os meus próprios olhos."
    "Isso me assusta..."
    "O vazio no meu olhar."
    "Olho para cima, para o que sobrou do espelho."
    "O meu outro eu arrogante sumiu. Em pedaços."
    "Volto o olhar para o caco na minha mão."
    show layer master at heartbeat
    play music t105
    "Aperto-o com força usando a mão direita."
    "Meu olhar se fixa na tela em branco que é o meu braço esquerdo."
    "É como escrever um livro, né?"
    "Este vidro é a caneta."
    mc "Meu sangue... a tinta."
    "Pressiono o vidro gelado contra a pele."
    "Meu corpo arrepia inteiro com o contato."
    "Minhas mãos continuam tremendo sem parar."
    "Alinho o caco ao longo do braço e fecho os olhos com força."
    "Só um corte."
    "Eu só preciso ver ela de novo."
    "Não aguento continuar assim."
    "Eu só... quero ficar com ela de novo."
    "Eu... só..."
    "...Quero..."
    "Ver ela..."
    "Minha respiração fica cada vez mais pesada."
    "Meu braço se recusa a se mover."
    mc "Faz isso."
    "..."
    mc "Faz isso!"
    "..."
    "..."
    "..."
    "..."
    mc "Droga!"
    show layer master
    stop music fadeout 3.0
    "Deixo o caco cair, e ele se esfacela em pedaços ainda menores com o impacto."
    "..."
    "Eu não consigo..."
    "Fico sem ar."
    "Deslizo pela parede do banheiro até desabar no chão."
    mc "Eu não consigo..."
    "Me encolho em posição fetal nos azulejos gelados."
    "Fico ali imóvel numa poça de sangue e lágrimas, diante dos cacos do espelho."
    "As lágrimas continuam escorrendo sem parar."
    mc "Por que, Yuri?"
    mc "Por que é que..."
    mc "Por que toda vez..."
    mc "...toda vez que você me faz chorar..."
    mc "...eu te amo ainda mais?"
    "Continuo chorando até secar por completo."
    "Choro até a dor por dentro anestesiar."

    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 1.0







    $ style.say_dialogue = style.normal
    $ renpy.call_screen("dialog", "Você desbloqueou um poema especial. Gostaria de lê-lo?", ok_action=Return())

    call showpoem (poem_Acceptance) from _call_showpoem_12


    scene bg lake_afternoon
    with dissolve_scene_half
    play music t109

    "Abro os olhos bem devagar."
    mc "Quê--!"
    "Meu corpo inteiro trava."
    mc "Que diabos é isso?"
    mc "Como é que eu vim parar aqui?"
    "Olho ao redor da paisagem."
    "Como eu tô aqui?"
    "Eu estava em casa."
    "Lembro de ter apagado no chão."
    mc "Ugh..."
    "O sol poente ofusca minha visão."
    "Ergo a mão para proteger os olhos."
    "De repente, avisto uma silhueta ao longe."
    "Caminho devagar na direção dela."
    "Aos poucos, a silhueta vai tomando forma."
    show yuri 1cu zorder 2 at t11
    "..."
    mc "Hã?"
    "Acelero o passo."
    mc "Yuri?"
    mc "Yuri!"
    "Aceno para chamar a atenção dela."
    "Chego a poucos passos de distância."
    "Ela finalmente me nota."
    y 1cj "Olá, [player]."
    "Olho ao redor no cenário."
    "Yuri está de costas pra mim, contemplando a mesma paisagem."
    "Ela me lança um olhar de canto."
    mc "Yuri..."
    mc "O que tá acontecendo?"
    y 1cg "Como assim?"
    mc "Eu..."
    mc "Eu tô morto?"
    y "Você se sente morto?"
    "Passo as mãos pelo meu corpo."
    mc "Não."
    mc "Isso é um sonho ou é de verdade?"
    y 1ch "Afinal, os sonhos não são apenas reflexos do mundo real?"
    "..."
    "Agora não é hora pra charadas."
    "Dou um passo à frente e estendo a mão na direção dela."
    with vpunch
    mc "Uf!"
    mc "O que é isso?"
    "Pressiono as mãos no ar à minha frente."
    "Ondulações se formam no ar."
    "Existe algum tipo de barreira invisível entre nós dois."
    mc "Yuri..."
    mc "Eu não consigo passar."
    "Bato as mãos contra a barreira."
    "Yuri finalmente se vira pra mim."
    y 1cf "Você ainda não está pronto."
    mc "O quê?"
    "A voz dela ecoa, suave e quase angelical."
    "Soa distante, mas cristalina ao mesmo tempo."
    mc "Não..."
    mc "Por favor..."
    mc "Por favor, me deixa passar."
    y 3cs "Eu queria poder."
    y "Mas se eu deixar, você não vai conseguir voltar."
    mc "E se eu não quiser voltar?"
    mc "Eu só quero ficar com você."
    y 3cv "Eu sei..."
    y "Mas existem outras pessoas que dependem de você."
    y 3cs "Elas precisam de você."
    mc "Eu só vou dececcionar elas do mesmo jeito que decepionei você."
    show yuri 3ce
    "Yuri me olha com uma expressão confusa."
    mc "Me desculpa..."
    "Começo a chorar."
    "As lágrimas escorrem pelo meu rosto e caem na terra."
    mc "Me desculpa de verdade."
    mc "A culpa foi toda minha."
    mc "Eu não devia ter gritado com você."
    mc "Eu devia ter estado lá do seu lado quando você mais precisou."
    y "..."
    y 3ct "Me diga, [player]..."
    y "Por que você se culpa tanto?"
    mc "Não é óbvio?"
    mc "Eu não fiz nada pra te ajudar."
    y "Você não tem ideia do quanto me ajudou."
    y 3cv "Se não fosse por você, eu teria tirado a minha vida muito antes..."
    y "Teria partido sem nem saber o que é o amor verdadeiro."
    y 3ct "Não consigo imaginar um jeito pior de partir."
    mc "Mas eu não quero que você vá..."
    "Respondo com a voz embargada."
    "Dói falar no meio do choro."
    mc "Eu não consigo sem você."
    y 1ch "Meu poema não significou nada para você?"
    y "Cada palavra ali era verdadeira."
    mc "Como você consegue me perdoar tão fácil?"
    y 1ct "[player]."
    y 1cs "Pra começo de conversa, a culpa nunca foi sua."
    "Abaixo a cabeça, sem conseguir parar de soluçar."
    "As lágrimas jorram sem controle dos meus olhos."
    mc "Eu não sei o que fazer."
    mc "Eu preciso de você."
    mc "Tem que ter um jeito de te trazer de volta."
    y 1ct "Acho que nós dois sabemos que isso é impossível."
    mc "..."
    "Minha voz vira um sussurro."
    mc "Eu sei..."
    mc "É só que... tá tão difícil."
    mc "Meu coração se recusa a seguir em frente."
    mc "É como se a minha cabeça dissesse que não vale mais a pena."
    mc "Pra que viver quando a única razão da minha vida foi embora?"
    mc "E o motivo dela ter ido embora... fui eu."
    "..."
    "Sigo de cabeça baixa, vendo minhas lágrimas pingarem na terra."
    y 3cv "Pode me responder mais uma pergunta, [player]?"
    mc "...Tudo bem."
    y 3ct "Numa hipótese... se você recebesse o diagnóstico de um câncer amanhã, você se culparia por ter ficado doente?"
    mc "O quê?"
    "Essa pergunta veio completamente do nada."
    mc "É... não."
    mc "Não, eu não me culparia."
    show yuri zorder 2 at d11
    "Ela dá um passo na minha direção, o mais perto que a barreira invisível permite."
    y "Então por que se culpa por ter depressão?"
    mc "..."
    "Olho para ela."
    "Yuri me encara."
    "Não... não para mim."
    "É como se estivesse olhando no fundo da minha alma."
    "Encarando quem eu sou de verdade."
    "Fico sem reação."
    "As palavras dela ecoam na minha cabeça."
    y 3cv "Você precisa ir agora."
    mc "Espera!"
    mc "Mas--"
    y "Você tem a sua vida para viver."
    y "Tem outras pessoas que contam com você."
    y 3ct "Por favor... não cometa o mesmo erro que eu."
    mc "Mas e você?"
    mc "E a gente?"
    "Ela me dá um sorriso sereno."
    y 3cs "Eu posso esperar por você."
    y "Quem sabe, quando a gente se reencontrar, possamos andar de mãos dadas como antes."
    "Agora é a minha vez de sorrir para ela."
    "Um sorriso sereno, lavado em lágrimas."
    mc "Yuri..."
    mc "Acho que finalmente entendi o que é o amor."
    y 1cc "É mesmo?"
    "Aceno que sim."
    "Ela me olha como se já soubesse que eu diria isso."
    y 1cb "Quem sabe você não me conta esse significado quando a gente se ver de novo?"
    mc "Quando é que isso--"
    y "Mas agora... tem alguém te esperando."
    mc "O quê?"

    stop music fadeout 1.0
    scene black
    pause 2.0

    s "[player]?"
    s "[player]?!"
    s "[player], onde você tá?!"

    scene bg bathroom

    mc "Hã?!"
    "Acordo encharcado de suor frio no chão do banheiro."
    mc "O que aconteceu?"
    mc "Cadê a Yuri?"
    "Olho ao redor, tentando me situar."
    "Os cacos do meu espelho continuam espalhados no chão."
    "A ficha finalmente cai de onde estou."
    s "Oi?"
    s "Tem alguém em casa?"
    "Uma voz familiar chama da porta do banheiro."
    "Sayori."
    "Ela não pode me ver desse jeito."
    "Tento me levantar."
    mc "Aghk!"
    "Sinto minha cabeça rachar ao meio."
    "Pressiono a mão contra a testa e fecho os olhos com força."
    "Sinto meu cérebro latejar de dor."
    "A porta do banheiro se abre devagar."
    play sound closet_open
    play music t107
    show sayori 1bc zorder 2 at t11
    s "[player]--{nw}"
    show sayori 4bm zorder 2 at h11
    s "Ahh! [player]!"
    "Sayori corre até mim."
    s 2bh "[player], o que você fez?"
    "Os olhos dela correm pelo ambiente."
    "Ela nota os cacos no chão e o sangue nos meus nós dos dedos."
    "Sayori agarra o meu pulso e examina minha mão."
    s 2bj "Você deu um soco no espelho?"
    "Ela diz num tom desapontado."
    mc "Não gostei do que eu vi."
    s 1bg "[player]..."
    s "Você se acha feio?"
    s "Porque você não é nada disso."
    s 1by "Eu acho você tão fofo."
    "O canto da minha boca se curva de leve."
    mc "Valeu, Sayori."
    s 3bx "Agora vem, vamos limpar isso."
    "Ela mexe no armário procurando ataduras e água oxigenada."
    s "Achei!"
    s "Vamos tirar você desse chão."
    show sayori zorder 2 at d11
    "Sayori apoia meu braço sobre o ombro dela e me ajuda a levantar."
    "Tento não jogar o peso em cima dela, mas assim que me ergo, o teto roda e me dá uma tontura enorme."
    mc "Ugh..."
    show sayori 4bg
    "Sayori me segura."
    s 4bh "Aqui, se apoia na bancada."
    "Ela empurra os cacos de vidro pro lado com cuidado."
    "Faço o que ela pede e me apoio na bancada."
    mc "O que você tá fazendo aqui?"
    s 1bc "O médico disse que eu já tava bem o bastante pra ter alta."
    s "Aí pensei em passar aqui pra te ver antes de ir pra casa."
    s 1bg "...E ainda bem que eu vim."
    s "Há quanto tempo você tá nesse chão?"
    "Balanço a cabeça."
    mc "Não faço a menor ideia."
    "Sayori me olha fazendo biquinho."
    s 2bh "Você não devia dormir no chão."
    s "Faz mal pro pescoço."
    mc "Eu sei, eu sei."
    "Lá estou eu levando mais uma bronca da Sayori."
    "Ela faz sinal pra eu colocar a mão sobre a pia, e eu obedeço."
    "O frasco de água oxigenada paira ameaçador sobre a minha mão."
    s 2be "Isso vai arder."
    mc "Eu sei."
    "Sayori despeja o líquido."
    with vpunch
    mc "Mmmmmmmmmmmmm!"
    "Mantenho a boca travada pra não soltar um grito de dor."
    "Sayori limpa o machucado com uma toalha úmida e começa a enfaixar."
    mc "Acho que você aprendeu bastante coisa lá no hospital, hein?"
    s 1br "Ehehe."
    "Sayori me abre um sorriso enorme."
    s 1bq "Pode me chamar de {i}Enfermeira Sayori{/i} de agora em diante, ehehe."
    "Solto uma risadinha fraca."
    s 3bx "Sabe, [player]..."
    s "Isso me lembra um pouco de quando a gente era criança."
    mc "É? Como assim?"
    s 3bl "Bom, agora os papéis se inverteram, mas..."
    s "Lembro que a gente vivia brincando pela vizinhança."
    s "A gente corria pra todo lado, subia em árvore..."
    s 1bd "Eu sempre tentava acompanhar seu ritmo, mesmo você sendo bem mais rápido."
    s "E às vezes eu caía e me ralava toda..."
    s 1bk "Aí você parava tudo e vinha cuidar de mim."
    s "Se eu ralasse o joelho ou cortasse a mão, você sempre tava lá pra me ajudar..."
    s 1bd "Você dizia: 'Sayori, olha pra mim. Tá tudo bem. Vai ficar tudo bem'."
    mc "Lembro que até passei a andar com curativo no bolso pra caso você se machucasse."
    s "Você me fazia sentir melhor e ficava do meu lado até a dor passar."
    mc "..."
    "Me lembro de quando eu e a Sayori éramos pequenos."
    "Arrumando confusão a rodo."
    "Todas aquelas coisas de criança."
    "Acho que eu sempre pensei que a gente fosse igual... Nem percebi que, esse tempo todo, ela só tava tentando ficar perto de mim."
    s 1bl "Lembra de quando eu caí naquele lago perto do parque?"
    mc "Ahaha, é."
    mc "Seus pais ficaram uma fera."
    s 1bx "Você pulou na água porque eu tava me afogando."
    mc "Você não tava se afogando. A água não dava nem no joelho."
    s 1by "É mesmo?"
    "Percebo que ela já acabou de enfaixar minha mão, mas a Sayori ainda não me soltou."
    "Meus olhos se prendem nos dela, de um azul tão claro."
    "Era isso que a Yuri queria dizer, não era?"
    "Que eu tenho coisas inacabadas por aqui."
    "Eu não posso ir embora sem ter certeza de que as pessoas com quem me importo vão ficar bem."
    "Sayori percebe que ainda tava segurando a minha mão e solta rapidamente."
    stop music fadeout 3.0
    s 4bm "Desculpa!"
    mc "Tudo bem."
    show sayori 1bg
    mc "É melhor a gente ir sentar."
    s 1bc "Tá bom."

    scene bg bedroom
    with wipeleft_scene

    "Sayori e eu fomos para o meu quarto."
    show sayori 1ba zorder 2 at t11
    "Me sento na cama."
    s 2bx "Ei, o que é aquilo?"
    "Sayori vai até uma caixinha de madeira em cima do meu criado-mudo."
    mc "É um..."
    s 4bn "Parece um rádio."
    mc "É... é sim."
    "Lembro de quando a Yuri me deu esse rádio de presente."
    "Hoje é uma das poucas coisas que guardo pra me lembrar dela."
    show sayori zorder 2 at d11
    "Sayori se abaixa até ficar na altura do rádio de madeira."
    "Os olhos dela brilham feito os de uma criança."
    "Ela passa a mão com cuidado pelas bordas de madeira."
    "Até que seus dedos encontram os botões de sintonia."
    "E então..."
    play music t112
    "{i}*click*{/i}"
    "O quarto se enche de música."
    mc "Até que é uma musiquinha legal."
    s 1bq "Eu gostei."
    "Sayori começa a balançar a cabeça no ritmo da música."
    s 1bx "É muito bonitinha."
    s "Onde você arrumou?"
    mc "A Yuri me deu."
    s "Que fofo."
    s "Cadê a Yuri agora?"
    mc "..."
    "Ela não sabe."
    "Faz todo sentido... ela passou todo esse tempo internada no hospital."
    mc "Sayori... por que você não se senta?"
    s 1bf "Ah, tá bom."
    "Sayori me olha com uma expressão preocupada."
    show sayori zorder 2 at s11
    "Ela se acomoda ao meu lado."
    "Por onde eu começo?"
    "Acho que preciso começar do início..."
    "Lá do começo de tudo."
    mc "Lembra daquele dia em que a Yuri e a Monika discutiram e a Yuri saiu correndo da sala?"

    scene bg bedroom
    with fade

    show sayori 1bu zorder 2 at t11
    "Conto a história inteira para a Sayori."
    "Dou o máximo de detalhes que consigo sobre tudo o que aconteceu nesses últimos meses."
    "Quer dizer... tudo, menos sobre os últimos dias."
    s 1bv "Não..."
    s "Isso não pode ser verdade..."
    "Fico em silêncio, deixando a Sayori absorver o choque."
    s 2bw "Você tá mentindo!"
    s "Você tá--"
    "A voz dela falha e ela desata a chorar."

    scene black

    "Sayori se joga nos meus braços."
    "Sinto a minha camisa encharcar no meu ombro."
    "Ela chora alto, agarrada a mim."
    "Apenas afago a cabeça dela para tentar acalmá-la."
    "..."
    "Depois de alguns minutos, Sayori tenta se recompor como pode."
    "Seguro ela suavemente pelos ombros."

    scene bg bedroom
    with dissolve_scene_half

    show sayori 1bu zorder 2 at t11
    mc "Sayori, olha pra mim."
    "Falo com ela numa voz suave, como se ela fosse feita de vidro e pudesse se despedaçar com qualquer som mais alto."
    mc "Tá tudo bem."
    mc "Vai ficar tudo bem."
    mc "Eu tô aqui com você."
    mc "Sempre."
    "Sayori acena com a cabeça enquanto enxuga as lágrimas."
    s 2bv "{i}*sniff*{/i}"
    s "Você parece... tá lidando tão bem com tudo isso."
    "Olho para a minha mão enfaixada."
    mc "Eu não diria bem assim."
    mc "Mas, há pouco tempo, a minha visão sobre as coisas mudou."
    mc "Como é a palavra pra isso mesmo?"
    "Sayori sorri em meio às lágrimas."
    s 2bt "Uma epifania."
    mc "Acho que não é bem essa a palavra, mas tudo bem, serve essa."
    "Ela dá um leve sorriso."
    mc "Eu não sei explicar direito."
    mc "É só que... sinto como se algo dentro de mim dissesse que tá na hora de seguir em frente."
    mc "Eu sei que soa estranho, mas..."
    s "Eu acredito em você."
    mc "..."
    "Sayori afasta o cabelo do meu rosto."
    mc "Você é a minha melhor amiga, Sayori."
    mc "E digo isso no melhor dos sentidos."
    s 1by "Eu sei..."
    s "Só demorei um tempinho pra entender isso."
    mc "Eu errei demais."
    s 1bd "Eu também."
    mc "Eu machuquei muita gente."
    s "E eu também."
    "Dou uma risadinha fraca."
    mc "Acho que nós dois somos uns desastres ambulantes, né?"
    s 4br "É por is... É por isso que a gente combina tanto como amigos!"
    "Ela me dá o sorriso mais sincero que já vi no rosto dela."
    mc "Acho que eu tava errado, Sayori."
    s 4bc "Hã?"
    mc "A gente não consegue se livrar da depressão sozinho."
    mc "Pelo menos não totalmente..."
    "Olho na direção do banheiro."
    "{i}'Não cometa o mesmo erro que eu.'{/i}"
    "As palavras da Yuri ecoam na minha cabeça."
    mc "Acho melhor a gente seguir essa jornada juntos."
    mc "Ninguém consegue enfrentar os próprios demônios sozinho."
    s 1bk "Eu..."
    s 1bd "Acho que eu ia gostar muito disso."
    "..."
    s 2bk "E... o que a gente faz agora?"
    mc "..."
    mc "Continuar vivendo, eu acho."
    mc "A Yuri pode não estar mais aqui de verdade, mas eu acredito que ela tá em algum lugar."
    mc "Esperando por mim."
    "Sayori também fica encarando a porta do banheiro."
    show sayori 2bg
    "Ela então olha para o meu pulso."
    "Tem uma marca pequena onde eu tinha pressionado o vidro contra a pele."
    s 1bh "Preciso que você continue aqui..."
    "Ela coloca as mãozinhas sobre o lugar no meu braço onde quase me cortei."
    s 1bv "Por favor."
    "Encaro ela."
    "Olho no fundo daqueles olhos azuis."
    "As janelas da alma dela."
    mc "Eu vou continuar aqui."
    "Pego a mão dela e entrelaço meus dedos nos dela."
    s 1bt "Promete?"
    mc "Prometo, Sayori..."
    mc "A minha história ainda não acabou."


    stop music fadeout 3.0
    scene black
    with dissolve_scene_full
    pause 2.0







    stop music fadeout 2.0
    play music t106
    scene bg act5
    with dissolve_scene_half
    pause 7.0

    stop music fadeout 3.0
    scene bg splash5
    with dissolve_scene_full
    pause 3.0

    scene bg bedroom
    with fade

    "Acordo com o sol invadindo o quarto."
    "A luz da manhã entra pela janela, iluminando tudo."
    "Mesmo assim, não me sinto nada bem hoje."
    "Hoje é um dia dolorosamente difícil para se levantar da cama."
    "5 de janeiro."
    "Aniversário da Yuri."
    "Um lembrete cruel de como eu falhei em proteger ela."
    "..."
    "Me espreguiço devagar."
    "Hora de levantar."

    scene bg kitchen
    with wipeleft_scene
    play music t112

    "Sigo minha rotina matinal como em qualquer outro dia."
    "Tomo banho, me troco, tomo café."
    "A mesma rotina de sempre. Faço rigorosamente as mesmas coisas todos os dias."
    "Pra quê, afinal? Não é como se eu tivesse algo grande me esperando."
    "Me pego caindo de novo nesses pensamentos sombrios."
    "Foram esses mesmos pensamentos que quase me destruíram há um ano."
    "Dou um tapinha no próprio rosto pra cair na real."
    "Preciso espantar essa negatividade."
    "Afinal, prometi que continuaria em frente... se não por mim, pela Yuri."
    "Hoje é um dia especial, e tenho planos especiais."
    "Abro o armário e pego uma cesta de piquenique."
    "Em seguida, começo a preparar a comida."
    "Faço uns sanduíches, pego frutas, água, e separo alguns doces de sobremesa."
    "Se não me falha a memória, deve ter um cobertor guardado no maleiro."
    "Vou até lá e abro a porta devagar."
    "Perfeito."
    "Pego o cobertor e coloco ao lado da cesta."
    "Comida, água, cobertor."
    "Tudo pronto."
    "Deixo a cesta perto da porta."
    mc "Ah, quase esqueci."

    scene bg bedroom
    with wipeleft_scene

    "Subo correndo para o meu quarto."
    "Minha mochila está jogada no canto."
    "Coloco ela nas costas."
    "Depois de me certificar de que tá bem ajustada, estendo a mão na direção da gaveta."
    stop music fadeout 2.0
    "..."
    "Eu travo."
    "Fico paralisado no lugar."
    "Por mais que eu queira, meu braço se recusa a andar."
    "Minha mão fica parada a centímetros do puxador, como se houvesse dois ímãs se repelindo."
    "Uma eternidade se passa enquanto encaro a gaveta da escrivaninha... onde guardo uma verdadeira Caixa de Pandora com todas as minhas memórias."
    "Juntando cada réstia de força de vontade, pego o puxador e abro a gaveta de uma vez."
    "Lá dentro está um presente retangular, embrulhado de qualquer jeito."
    "Pego o embrulho, pego a cesta e o cobertor no caminho e saio de casa."

    scene bg residential_day
    with wipeleft_scene
    play music t109

    "Assim que pondo os pés fora de casa, me sinto bem melhor."
    "O sol bate no meu rosto e o ar fresco do inverno enche meus pulmões."
    "Um ar leve e puro."
    "Apesar do dia ensolarado, a brisa suave deixa a temperatura agradável na medida certa."
    "Eu não poderia ter pedido um dia mais bonito."
    "Toda aquela aura pesada do dia se dissipa, dando lugar a uma sensação de paz."
    "Sigo meu caminho em direção ao meu destino."

    scene bg park
    with wipeleft_scene

    "O parque continua lindo como sempre."
    "Os pássaros migraram por causa do inverno, deixando um silêncio acolhedor no ar."
    "Só dá pra ouvir o som dos meus passos e o sussurro do vento."
    "Apesar do dia lindo, quase não tem ninguém por aqui."
    "Vejo algumas poucas pessoas ao longe, mas, tirando isso, o lugar tá deserto."
    "Pra mim, melhor assim."
    "Em determinado momento, saio da pista de caminhada."

    scene bg cherry_blossom
    with wipeleft_scene

    "A vegetação mais fechada vai se abrindo até eu chegar à clareira."
    "Faz exatamente um ano desde a última vez que estive aqui. Por algum motivo, a grama parece até mais verde hoje."
    "Dou mais alguns passos e fico cara a galho com [name]."
    mc "Olha só... como você cresceu."
    "Cresceu um bocado, mas a [name] ainda tá um pouco mais baixa que eu."
    "Coloco a cesta e o presente no chão e começo a estender o cobertor."
    "Em menos de dez minutos, arrumo toda a comida na minha frente."
    "Depois, tiro mais algumas coisas da mochila."
    "Um jogo de chá portátil e um pequeno difusor de óleos."
    "Ligo o aquecedor de água portátil e depois pego o difusor."
    "É um pequeno cilindro de madeira com um furinho no topo."
    "Do bolso lateral da mochila, pego um frasquinho com líquido."
    "Pingo algumas gotas no difusor."
    "Um pequeno filete de vapor começa a subir."
    "É essência de lavanda. Li na internet que lavanda tem efeito acalmante no corpo e na mente."
    mc "Só mais uma coisa..."
    "Coloco a mão no fundo da mochila e sinto a madeira firme do porta-retrato."
    "Tiro de lá e o coloco apoiado na minha frente."
    "É a foto emoldurada da Yuri."
    stop music fadeout 6.0
    "A mesma que ela me deu há um ano, de presente por estarmos namorando."
    mc "Ehehe."
    "Não consigo conter uma risadinha."
    "Na época, achei meio engraçado ela me dar uma foto dela mesma."
    "Hoje, é o que me restou pra me lembrar dela..."
    "Pego um dos sanduíches e começo a comer."
    "Presunto e queijo. Simples e saboroso."
    "Ter a foto da Yuri aqui faz com que eu não me sinta tão sozinho."
    mc "..."
    play music t115
    mc "Ei, Yuri..."
    mc "Você tá me ouvindo?"
    mc "Faz um tempo desde a última vez que a gente se falou, né?"
    mc "Sinto tanto a sua falta..."
    "A foto da Yuri continua ali, me encarando com aquele olhar profundo."
    mc "Tá todo mundo bem."
    mc "A Monika foi expulsa da escola."
    mc "E quanto a mim, a Sayori e a Natsuki... nós nos formamos."
    mc "Quer dizer, a gente teve que fazer umas aulas de recuperação no verão pra conseguir o diploma."
    mc "Ninguém mais conseguiu pisar na escola depois do que aconteceu."
    mc "Mas, no fim das contas, a gente se formou."
    mc "A Natsuki foi aceita num curso de confeitaria numa faculdade."
    mc "A gente ficou orgulhoso demais por ela."
    mc "..."
    mc "Voltei a fazer terapia com o Dr. Lankton."
    mc "Ele aceitou me atender de novo, mesmo depois daquele meu surto."
    mc "Ele tem me ajudado demais, de verdade."
    mc "Até pegou a Sayori como paciente."
    mc "Incrível, né?"
    mc "A Sayori tá se saindo super bem no tratamento da depressão dela."
    mc "Nem sei explicar o orgulho que tenho dela."
    "..."
    "O vento assopra de leve perto do meu ouvido."
    "É uma sensação estranha estar aqui fora em pleno inverno."
    "Quando a gente pensa no som da natureza, quase sempre imagina pássaros cantando."
    "Mas eles já migraram pro sul."
    "Então não há som algum de natureza."
    "Não tem nada ao redor a não ser o campo aberto, o vento fresco e a nossa pé de cerejeira."
    "De vez em quando, dá pra ouvir um estalo vindo do lago por causa de algum bicho."
    "A única palavra que consegue descrever isso é: paz."
    "Um 'sinal' sonoro interrompe o silêncio."
    "O chá tá pronto."
    "Sirvo em duas xícaras pequenas."
    "Coloco uma xícara na minha frente e a outra... ao lado da Yuri."
    "O vapor sobe suavemente pelo ar frio do inverno."
    "O aroma bom chega até o meu nariz."
    "Dou um gole."
    mc "É oolong... o seu favorito."
    mc "Não sou nenhum mestre do chá que nem você, mas acho que mandei bem."
    mc "Pra falar a verdade, peguei vários hábitos novos por sua causa."
    mc "Chá, leitura..."
    mc "Até comecei a tentar escrever um livro... acredita nisso?"
    "..."
    "Mais uma rajada suave de vento sopra."
    "A [name] balança de leve, e algumas folhinhas se desprendem."
    "Uma folha em especial chama minha atenção."
    "A luz do sol reflete nela enquanto plana no ar, na minha frente."
    "Ela vai caindo devagar até pousar suavemente diante do retrato da Yuri."
    mc "Olha só..."
    "..."
    mc "Eu trouxe uma coisa pra você."
    "Pego o presente que ficou ali do meu lado e o mostro na frente da foto da Yuri."
    mc "Vou abrir pra você."
    "Começo a rasgar o papel bem devagar."
    "Conforme faço isso, minhas lágrimas começam a embaçar a visão."
    "Termino de tirar o embrulho e revelo o objeto retangular."
    "Um livro."
    "Passo os dedos pelas letras em alto-relevo da capa."
    "{i}O Guia de uma Sakura.{/i}"
    mc "Lembra de quando você me falou o quanto tava ansiosa pelo lançamento desse livro?"
    mc "Pois é... ele finalmente saiu."
    "Ergo o livro com orgulho."
    mc "E você lembra de quando me fez prometer que, quando saísse, a gente ia ler juntos?"
    "Encaro o chão em silêncio."
    "Essas lembranças são a única coisa que me sobrou pra me apegar."
    mc "Bom..."
    mc "Acho que a gente pode ler juntos agora."
    "..."
    "Meus olhos marejados encaram a Yuri."
    "A expressão dela continua a mesma."
    "Claro que não mudaria... afinal, é só uma foto."
    "Mas, pra mim, é como se ela estivesse de verdade ali do meu lado."
    mc "Já que você não pode estar aqui em carne e osso, eu vou ler em voz alta."
    mc "Melhorei bastante a minha leitura, então espero não ler devagar demais pra você, hehe."
    "Dou um risinho do meu próprio humor solitário."
    "Abro o livro na primeira página."
    "Segundo a Yuri, esse livro é a continuação de {i}Isolamento Infinito{/i}, aquele livro que a gente leu juntos."
    "Pelo visto, este envolve elementos sobrenaturais, onde o espírito do Keanu guia indiretamente a Lena em busca da liberdade."
    "Era uma história que eu e a Yuri devíamos ter lido juntos..."
    stop music fadeout 2.0
    mc "..."
    mc "Acho que vou começar."
    play music t115 

    $ fixedsay = True
    window hide
    with Pause(1)
    window show
    with Pause(1)
    $ nvl_enable = True
    mcnvl "A solidão é um medo que todos precisam enfrentar sozinhos."
    mcnvl "Pelo menos era o que eu pensava."
    mcnvl "Mas talvez eu estivesse errado..."
    mcnvl "Ninguém nunca está verdadeiramente só."
    mcnvl "Sempre há alguém olhando por você."
    nvl clear
    mcnvl "Volto a mim."
    mcnvl "\"Que diabo é isso?\", murmuro."
    mcnvl "A porta..."
    mcnvl "Ela simplesmente se abriu do nada."
    mcnvl "Paraliso no lugar."
    mcnvl "Não se ouve nenhum ruído vindo do outro lado."
    mcnvl "Por algum motivo desconhecido, decido me virar e olhar pela janela."
    nvl clear
    mcnvl "Através das grades da janela, vejo uma única pétala de cerejeira flutuar para dentro do meu quarto."
    mcnvl "Ela dança no ar antes de pousar suavemente sobre o chão duro."
    mcnvl "O que faço em seguida... nem sei explicar o porquê."
    mcnvl "Sinto-me inexplicavelmente atraído por aquela pétala."
    mcnvl "Abaixo-me com cuidado e a pego."
    nvl clear
    mcnvl "Ela brilha enquanto a giro entre os dedos."
    mcnvl "Há um contraste imenso entre a delicadeza daquela pétala e as marcas em minhas mãos."
    mcnvl "É uma cena curiosamente harmoniosa."
    mcnvl "Sem pensar duas vezes, guardo a pétala no bolso da camisa."
    nvl clear
    window hide
    $ nvl_enable = False
    with Pause(1)
    window auto
    $ fixedsay = False

    "Cerca de dez minutos se passam e eu termino o primeiro capítulo."
    "Fecho o livro devagar e ergo o olhar para a foto da Yuri."
    "Já nem tento mais segurar o choro."
    "Deixo as lágrimas escorrerem livremente pelo meu rosto."
    "Faz parte... as lágrimas precisam cair."
    show credits_cg
    with fade
    $ persistent.cg_viewed[8] = True
    mc "Yuri..."
    mc "E-Eu te amo de verdade."
    mc "Você... me salvou."
    "Sinto um nó imenso na garganta."
    mc "Você me mostrou um lado meu que eu nem sabia que existia."
    mc "Me fez sentir coisas que eu nem conseguia entender direito."
    mc "Mas, por algum motivo... eu me sentia em paz com isso."
    mc "Pela primeira vez na vida... entendi o que significa amar alguém de verdade."
    mc "Amar a ponto de querer dar o mundo inteiro pra pessoa, se fosse possível..."
    mc "..."
    mc "Você era o meu mundo..."
    mc "...E me perdoa por não ter conseguido te proteger."
    "Meus olhos estão vermelhos e inchados, e minha manga tá encharcada de enxugar o rosto."
    mc "Mesmo assim... eu vou continuar em frente."
    mc "...Eu te prometo."
    mc "E eu nunca vou quebrar essa promessa."
    "O retrato da Yuri continua me encarando."
    "Seus olhos lavanda parecem atravessar a minha alma."
    "Mas, por trás daquele olhar, existia uma garota despedaçada que só precisava de alguém pra ajudar a juntar os cacos."
    "É difícil acreditar que alguém tão incrível pudesse ter feito parte deste mundo."
    "Ela era pura... não pertencia a este lugar."
    "Ela era um anjo..."
    stop music fadeout 5.0
    "...E agora, o anjo finalmente voltou para casa."

    pause 3.0

    $ renpy.movie_cutscene("mod_assets/Amethyst_Angel.webm")

    scene Final Message
    with dissolve_scene_full
    pause (53.0)



    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

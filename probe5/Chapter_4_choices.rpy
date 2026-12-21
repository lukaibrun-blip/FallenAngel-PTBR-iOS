






label order_for_yuri:

    "Me viro de volta para o atendente."
    mc "Ela vai querer um chá de ginseng."
    "Ele anota o pedido."
    c "Um chá de ginseng e um chá verde. Vai ser só isso?"
    mc "Sim, obrigado."
    "Pago o nosso pedido e levo a Yuri até uma mesa vazia."

    scene bg cafe
    with wipeleft_scene

    show yuri zorder 2 at t11
    y 4cc "D-Desculpe."
    mc "Tudo bem, Yuri. Você não precisa pedir desculpas."
    y "Mas a-aquelas pessoas estavam claramente i-irritadas comigo."
    y "E-Eu fiz você passar vergonha, não fiz?"
    mc "Yuri, olha para mim."
    show yuri 4ca
    mc "Tudo bem. Você não me fez passar vergonha. Além disso, quem se importa com o que essa gente pensa?"
    mc "Se eles querem ser impacientes e ficar bravos, o problema é deles."
    mc "Não se preocupe com o que os outros pensam..."
    mc "Ah, e me desculpe. Eu não devia ter te distraído enquanto você ensaiava o seu pedido."
    y 3cw "..."
    y 3cs "Obrigada... por ter pedido por mim."
    mc "Imagina."


    return







label let_yuri_order:

    "Acho que a Yuri dá conta."
    "Ela levanta o braço, e dá para ver que está tremendo inteira."
    "Com o dedo trêmulo, ela aponta para o cardápio."
    y 3cn "P-Pode me dar... U-Um..."
    "Ela balbucia uma palavra quase inaudível."
    y "...Ginseng."
    "O atendente olha para o cardápio atrás dele."
    c "Disse um chá de ginseng?"
    show yuri 4cc
    "Yuri assente de leve."
    c "Beleza, um chá verde e um de ginseng."
    y "E-Eu preciso ir ao banheiro."
    show yuri at lhide
    hide yuri
    "Pago o pedido e encontro uma mesa vazia para sentar."

    scene bg cafe
    with wipeleft_scene

    "Depois de esperar alguns minutos, uma Yuri de olhos inchados se senta à minha frente."
    show yuri zorder 1 at t11
    y 4cc "D-Desculpe."
    mc "Tudo bem, Yuri. A gente pode esquecer que isso aconteceu, se você quiser."
    y 3cw "..."
    "Yuri solta um suspiro profundo."
    y 3cs "Está bem..."


    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

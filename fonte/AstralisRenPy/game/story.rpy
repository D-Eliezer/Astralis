## Gerado a partir de astralis_story.json — a história do Astralis.
## Para editar falas, mude aqui mesmo: cada "label" é uma cena.

label p1:
    scene bg void with dissolve
    "Era só mais uma noite de estudos. A biblioteca municipal estava vazia, e você já devia ter ido para casa."
    "Mas na última prateleira havia um livro que não estava ali ontem. Capa azul-noite, letras que se mexiam sozinhas."
    "Você o abriu. As páginas estavam em branco — até que uma frase surgiu, escrita em luz:"
    voz "“Viajante de outro mundo... a Academia Astralis precisa de você.”"
    menu:
        "“Pode me levar. Estou pronto.”":
            $ fx(honra=1)
            jump p2
        "“Quem está falando?”":
            $ fx(saber=1)
            jump p2
        "Fechar o livro com força":
            $ fx(poder=1)
            jump p2

label p2:
    scene bg hall with dissolve
    show orv neutral at stage_center with dissolve
    "Uma queda sem fim. Vento. Estrelas. E então, pedra fria sob as costas."
    orv smile "Ah, acordou. Bem-vindo, [nome]. Sou Orvalla Steinhart, diretora da Academia Astralis."
    orv neutral "Faz trezentos anos que nenhum forasteiro atravessa o Véu. E você chegou justo na semana do Torneio das Estrelas."
    p "Forasteiro? Véu? Eu estava numa biblioteca agora há pouco..."
    orv lecture "Explicações depois. Primeiro, toque este cristal. Ele revela a afinidade da sua alma."
    menu:
        "Pensar em coragem — Chama":
            $ set_el('Chama')
            $ fx(poder=1)
            jump p3
        "Pensar em calma — Maré":
            $ set_el('Maré')
            $ fx(honra=1)
            jump p3
        "Pensar em liberdade — Tempestade":
            $ set_el('Tempestade')
            $ fx(fama=1)
            jump p3
        "Pensar em segredos — Sombra":
            $ set_el('Sombra')
            $ fx(corr=1, af_iris=1)
            jump p3

label p3:
    scene bg hall with dissolve
    show orv neutral at stage_center with dissolve
    "O cristal explode num brilho [el_desc]."
    orv surprised "[elemento]... e com uma intensidade que eu não via há décadas."
    orv serious "Você vai precisar de treino. E de cuidado. Nem todos aqui ficaram felizes com a sua chegada."
    jump c1

label c1:
    scene bg hall with dissolve
    show ren neutral at stage_center with dissolve
    "Um murmúrio corre pelo salão. Um rapaz de cabelos prateados se aproxima, uniforme impecável, capa bordada com um floco de neve."
    ren cold "Então este é o “milagre” de que todos falam? Um forasteiro sem sobrenome, sem treino, sem modos."
    ren smug "Ren Valcroix. Lembre desse nome — vai ouvi-lo muito quando eu vencer o Torneio."
    menu:
        "“Vou lembrar. Para riscar da lista.”":
            $ fx(af_ren=1, fama=1)
            jump c1b
        "Ignorar a provocação e estender a mão":
            $ fx(honra=1, af_ren=1)
            jump c1c
        "Desafiá-lo para um duelo agora":
            $ fx(poder=1)
            jump c1d

label c1b:
    scene bg hall with dissolve
    show ren neutral at stage_center with dissolve
    ren smug "Hah. Pelo menos tem a língua afiada. Veremos se a magia acompanha."
    jump c2

label c1c:
    scene bg hall with dissolve
    show ren neutral at stage_center with dissolve
    ren surprised "...O que é isso? Você quer apertar a minha mão?"
    "Ele não aperta. Mas desvia o olhar, e as orelhas ficam vermelhas."
    ren shy "Você é estranho. Muito estranho."
    jump c2

label c1d:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    ren smug "Um duelo? No primeiro dia? ...Muito bem. Considere uma aula prática."
    "Dica: leia a intenção do adversário. Defenda quando ele concentrar mana."
    $ venceu = run_duel('ren1')
    if venceu:
        jump c1w
    else:
        jump c1l

label c1w:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    $ fx(fama=2, af_ren=2)
    ren angry "Impossível... Sorte de principiante. Só pode ser."
    "Mas ele olha para você como quem acabou de encontrar algo que estava procurando."
    jump c2

label c1l:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    $ fx(af_ren=1, poder=1)
    ren neutral "Previsível. Mas... você não recuou. Isso já é mais do que a maioria faz."
    jump c2

label c2:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    "À tarde, você se perde nos corredores e acaba na Biblioteca Suspensa, onde as estantes flutuam no ar."
    "Uma pilha de livros despenca. Atrás dela, uma garota de óculos tenta segurar uma escada que voa sozinha."
    sena surprised "Ah! Desculpa, desculpa! Os livros de runas ficam agitados quando chega gente nova..."
    sena shy "Eu sou Sena Aldwyn, monitora da biblioteca. Você é a pessoa do outro mundo, né?"
    menu:
        "Ajudar a recolher os livros":
            $ fx(af_sena=2)
            jump c2a
        "Perguntar se existe um jeito de voltar para casa":
            $ flag('pista')
            $ fx(saber=1)
            jump c2b
        "Dizer que ela fica fofa quando se assusta":
            $ fx(af_sena=1)
            jump c2c

label c2a:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    sena happy "Obrigada! Quase ninguém ajuda... Se precisar de qualquer livro, é só me chamar. Qualquer um mesmo."
    jump c3

label c2b:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    sena serious "Voltar? Existe um registro do último forasteiro, de trezentos anos atrás. Mas a página sobre o retorno foi arrancada."
    sena sad "Só professores têm acesso àquela seção. Quem faria uma coisa dessas?"
    jump c3

label c2c:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    sena shy "F-fofa? Eu?! ...Agora as runas estão rindo de mim, sabia?"
    jump c3

label c3:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    "À noite, sem sono, você caminha pelo Jardim das Cerejeiras Lunares. Lanternas flutuam como vaga-lumes."
    iris neutral "Você também ouve? O Véu sussurrando."
    "Uma garota de cabelos negros está sentada no muro, balançando as pernas. Os olhos brilham num vermelho suave."
    iris neutral "Iris Nocturne. Transferida. Ninguém gosta muito de mim, então não precisa fingir."
    iris serious "Um conselho de graça, [nome]: você não caiu aqui por acidente. Alguém te puxou. E quem puxa uma corda quer algo na outra ponta."
    menu:
        "“Me conta o que você sabe.”":
            $ flag('malv')
            $ fx(af_iris=2)
            jump c3a
        "“E por que eu deveria acreditar em você?”":
            $ fx(saber=1)
            jump c3b
        "Contar tudo à diretora no dia seguinte":
            $ fx(honra=1, af_iris=-1)
            jump c3c

label c3a:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    iris smile "Hm. Você é o primeiro que não sai correndo."
    iris serious "Fique de olho no vice-diretor Malvoren. Ele entrou na sala do cristal na noite em que você chegou."
    jump c4

label c3b:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    iris smug "Não deveria. E é exatamente por isso que você talvez sobreviva aqui."
    "Ela se dissolve na sombra das cerejeiras, deixando só o perfume de chuva."
    jump c4

label c3c:
    scene bg hall with dissolve
    show orv neutral at stage_center with dissolve
    orv think "Iris Nocturne... A família dela tem uma história complicada com o Véu. Tenha cuidado, [nome]."
    jump c4

label c4:
    scene bg hall with dissolve
    show orv neutral at stage_center with dissolve
    orv happy "Atenção, alunos! O Torneio das Estrelas começa em sete dias. Cada um deve escolher um parceiro de treino."
    "E, por algum motivo, três pessoas olham para você ao mesmo tempo."
    menu:
        "Treinar com Ren — força e técnica":
            $ fx(af_ren=2, poder=1)
            jump trR
        "Treinar com Sena — runas e estudo":
            $ fx(af_sena=2, saber=1)
            jump trS
        "Treinar com Iris — magia proibida":
            $ fx(af_iris=2, poder=1, corr=1)
            jump trI

label trR:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    ren cold "Postura errada. De novo. ...De novo."
    "Horas depois, vocês dois estão deitados na areia da arena, sem fôlego."
    ren neutral "Por que você se esforça tanto? Você nem é daqui."
    menu:
        "“Porque quero merecer estar aqui.”":
            $ fx(af_ren=2, honra=1)
            jump trR2
        "“Porque quero vencer você.”":
            $ fx(af_ren=1, poder=1)
            jump trR3

label trR2:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    ren sad "Merecer... Meu pai nunca me deixou pensar em merecer nada. Só em vencer."
    ren shy "Esquece o que eu disse. Levanta. Mais uma vez — e dessa vez eu não pego leve."
    jump c6

label trR3:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    ren smug "Finalmente uma resposta honesta. Então vamos tornar isso interessante."
    jump c6

label trS:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    sena smile "A runa de proteção não é sobre força. É sobre aquilo que você quer proteger."
    sena neutral "Feche os olhos e desenhe pensando em alguma coisa importante."
    menu:
        "Desenhar pensando em casa":
            $ flag('pista')
            $ fx(saber=1)
            jump trS2
        "Desenhar pensando nela":
            $ fx(af_sena=2)
            jump trS3

label trS2:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    sena surprised "A runa ficou... azul-noite. Igual à capa do livro que te trouxe? Isso é uma pista, [nome]!"
    sena happy "Vou procurar nos arquivos. Juntos a gente descobre."
    jump c6

label trS3:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    "A runa brilha rosa-claro. Sena olha para ela, depois para você, e fica muito, muito vermelha."
    sena shy "E-esse tom significa... deixa pra lá! Próxima runa!"
    jump c6

label trI:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    iris serious "A sombra só obedece a quem admite que tem uma. Qual é a sua, forasteiro?"
    menu:
        "Aceitar a própria sombra":
            $ fx(corr=1, poder=1, af_iris=1)
            jump trI2
        "“Me mostra a sua primeiro.”":
            $ flag('malv')
            $ fx(af_iris=2)
            jump trI3

label trI2:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    "Algo frio sobe pelo seu braço. É poderoso. É bom demais."
    iris smug "Cuidado. A sombra é uma ótima serva e uma péssima dona."
    jump c6

label trI3:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    iris surprised "...Ninguém nunca pediu isso."
    iris sad "Malvoren me amaldiçoou quando eu era criança. Fui mandada para cá para vigiar o forasteiro. Para vigiar você."
    iris shy "Só que eu não quero mais obedecer a ele."
    jump c6

label c6:
    scene bg library with dissolve
    show malv neutral at stage_center with dissolve
    "Na véspera do torneio, você encontra um diário escondido na seção proibida da biblioteca."
    if 'malv' in flags:
        "Com o aviso de Iris na cabeça, você reconhece a assinatura: Malvoren."
    if 'malv' not in flags and 'pista' in flags:
        "Ali está a página arrancada do registro do forasteiro — e uma assinatura: Malvoren."
    if 'malv' not in flags and 'pista' not in flags:
        "Uma assinatura no final: Malvoren."
    malv smug "Curiosidade é uma virtude perigosa, jovem forasteiro."
    malv serious "O Portão Velado se abrirá durante a final. Um forasteiro é a chave. E a chave pode escolher de que lado da porta fica."
    malv smile "Junte-se a mim e terá poder para voltar ao seu mundo... ou para governar este."
    menu:
        "Recusar e avisar a diretora":
            $ fx(honra=2)
            jump c6a
        "Fingir aceitar para investigar":
            $ fx(saber=1, corr=1)
            jump c6b
        "Aceitar o poder":
            $ fx(corr=3, poder=2)
            jump c6c

label c6a:
    scene bg hall with dissolve
    show orv neutral at stage_center with dissolve
    orv glare "Malvoren? ...Vou vigiar a final pessoalmente. Mas ele já desapareceu da academia."
    jump c7

label c6b:
    scene bg library with dissolve
    show malv neutral at stage_center with dissolve
    malv smile "Esplêndido."
    "Ele sorri. Você não sabe se ele acreditou."
    jump c7

label c6c:
    scene bg library with dissolve
    show malv neutral at stage_center with dissolve
    malv smug "Sábio. Muito sábio."
    "Uma marca negra se espalha pela palma da sua mão. Ela esquenta. Ela sussurra o seu nome."
    jump c7

label c7:
    scene bg garden with dissolve
    "Naquela noite acontece o Festival das Lanternas. Diz a lenda que quem solta uma lanterna junto com alguém fica ligado a essa pessoa para sempre."
    "Com quem você vai?"
    menu:
        "Convidar Sena":
            $ fx(af_sena=3)
            jump fS
        "Convidar Ren":
            $ fx(af_ren=3)
            jump fR
        "Convidar Iris":
            $ fx(af_iris=3)
            jump fI
        "Ir sozinho e treinar":
            $ fx(poder=1, saber=1)
            jump fN

label fS:
    scene bg garden with dissolve
    show sena neutral at stage_center with dissolve
    sena shy "Eu nunca fui ao festival com ninguém. Sempre fiquei na biblioteca, vendo as lanternas pela janela."
    "Vocês soltam a lanterna juntos. Ela escreveu uma runa nela, pequena, tímida."
    sena sad "É a runa de “ficar”. Só... caso você esteja pensando em ir embora."
    jump c8

label fR:
    scene bg garden with dissolve
    show ren neutral at stage_center with dissolve
    ren cold "Isso é ridículo. Lanternas, lendas... Eu só vim porque você insistiu."
    "Mas é ele quem segura a lanterna com mais cuidado. E é ele quem não solta a sua mão depois."
    ren shy "Amanhã, na arena, não se atreva a perder para ninguém além de mim."
    jump c8

label fI:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    iris smug "Você sabe que todos estão olhando, né? O forasteiro com a garota amaldiçoada."
    iris shy "...Obrigada. Por não ter medo de mim."
    "A lanterna de vocês sobe mais alto que todas as outras, e por um instante a sombra dela parece desaparecer."
    jump c8

label fN:
    scene bg arena with dissolve
    "Você treina sozinho sob as lanternas distantes. Cada feitiço sai um pouco mais forte. Cada silêncio, um pouco mais pesado."
    jump c8

label c8:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    "O dia do Torneio. A arena explode em aplausos. Na semifinal, do outro lado do círculo mágico: Ren Valcroix."
    if af_ren >= 6:
        ren serious "Não se segure, [nome]. Eu quero ver tudo o que você é."
    if af_ren < 6:
        ren smug "Hoje eu te mostro a diferença entre um Valcroix e um forasteiro."
    $ venceu = run_duel('ren2')
    if venceu:
        jump c8w
    else:
        jump c8l

label c8w:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    $ fx(fama=2, af_ren=1)
    if af_ren >= 6:
        ren sad "...Você venceu. Estranho, não dói tanto quanto eu imaginava."
    if af_ren < 6:
        ren angry "Tch. Da próxima vez será diferente."
    jump c9

label c8l:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    $ flag('perdeu')
    ren smile "Foi uma boa luta. De verdade."
    "Mas antes que Ren possa erguer o troféu, o céu sobre a arena se rasga ao meio."
    jump c9

label c9:
    scene bg gate with dissolve
    show malv neutral at stage_center with dissolve
    "O Portão Velado se abre sobre a arena, um anel de fogo cor-de-rosa girando no céu."
    malv smile "Chegou a hora, chave. Venha até mim — por bem ou por mal."
    if topv() < 4:
        "Você olha ao redor. Ninguém vem. Você terá que enfrentá-lo sozinho."
    if topv() >= 4 and top_key() == 'sena':
        hide malv with dissolve
        show sena serious at stage_center with dissolve
        sena serious "Eu não vou deixar você sozinho! Runa de proteção — agora!"
    if topv() >= 4 and top_key() == 'ren':
        hide malv with dissolve
        show ren cold at stage_center with dissolve
        ren cold "Ninguém derrota o meu rival além de mim."
    if topv() >= 4 and top_key() == 'iris':
        hide malv with dissolve
        show iris serious at stage_center with dissolve
        iris serious "Hoje eu escolho o meu lado. E é o seu."
    $ venceu = run_duel('malv')
    if venceu:
        jump c10
    else:
        if corr >= 3:
            jump eVaso
        else:
            jump eQueda

label c10:
    scene bg gate with dissolve
    show orv neutral at stage_center with dissolve
    "Malvoren cai de joelhos, e sua magia se desfaz como cinzas ao vento."
    orv serious "Você salvou a academia, [nome]. Mas o Portão continuará aberto até o amanhecer."
    orv bow "Do outro lado está o seu mundo. A escolha é sua."
    menu:
        "Voltar para casa":
            jump eCasa
        "Ficar em Astralis":
            if topv() >= 6 and top_key() == 'sena':
                jump eSena
            elif topv() >= 6 and top_key() == 'ren':
                jump eRen
            elif topv() >= 6 and top_key() == 'iris':
                jump eIris
            else:
                jump eSolo
        "Tomar o poder do Portão para si" if corr >= 4:
            jump eTrono

label eSena:
    scene bg library with dissolve
    show sena neutral at stage_center with dissolve
    "Um ano depois, a Biblioteca Suspensa tem dois monitores."
    sena happy "Achei, [nome]! A runa completa de “ficar”. Quer que eu desenhe em você?"
    "Você estende a mão. Ela desenha devagar, e a runa brilha rosa-claro — a mesma cor daquela noite."
    $ finish_ending('sena')
    return

label eRen:
    scene bg arena with dissolve
    show ren neutral at stage_center with dissolve
    "Na revanche do Torneio do ano seguinte, a arena inteira para quando Ren abaixa a espada no meio do duelo."
    ren shy "Eu passei a vida inteira querendo vencer. Agora só quero que você continue aqui, me fazendo perder."
    "O gelo que sempre o cercou derrete em pétalas de flor que caem sobre os dois."
    $ finish_ending('ren')
    return

label eIris:
    scene bg garden with dissolve
    show iris neutral at stage_center with dissolve
    "Com Malvoren derrotado, a maldição de Iris começa a desaparecer, noite após noite."
    iris smile "Ainda tenho sombra, sabia? Só que agora ela tem o formato da sua mão segurando a minha."
    "Sob as cerejeiras, duas sombras se tornam uma só."
    $ finish_ending('iris')
    return

label eSolo:
    scene bg hall with dissolve
    show orv neutral at stage_center with dissolve
    "Você fica. Estuda. Treina. Anos depois, assume a cátedra de magia de [elemento]."
    orv happy "O primeiro forasteiro a se tornar Arquimago. Os livros vão falar de você, [nome]."
    "Às vezes você olha as lanternas do festival e se pergunta com quem poderia ter soltado uma."
    $ finish_ending('solo')
    return

label eCasa:
    scene bg home with dissolve
    "Você atravessa o Portão. A biblioteca municipal. A mesma cadeira. O mesmo relógio. Foram só cinco minutos."
    if topv() >= 6:
        "No bolso, você encontra um bilhete com a letra de [top_name]: “Se o livro brilhar de novo, abra. Eu vou estar do outro lado.”"
    if topv() < 6:
        "Nenhuma prova de que aconteceu. Só a palma da sua mão, ainda morna de magia."
    "Na última prateleira, a capa azul-noite pisca, uma única vez."
    $ finish_ending('casa')
    return

label eTrono:
    scene bg gate with dissolve
    "Você estende a mão marcada para o Portão, e ele obedece."
    "A academia se ajoelha. O céu muda de cor. Ninguém mais ousa dizer “forasteiro”."
    "No trono do Véu não há lugar para mais ninguém. Você descobre isso tarde demais."
    $ finish_ending('trono')
    return

label eVaso:
    scene bg gate with dissolve
    show malv neutral at stage_center with dissolve
    malv smug "A marca que você aceitou é a minha coleira. Obrigado pela cooperação, chave."
    "Sua consciência afunda na escuridão enquanto o seu corpo atravessa o Portão, guiado por outra vontade."
    $ finish_ending('vaso')
    return

label eQueda:
    scene bg home with dissolve
    "O Portão te engole. Antes que tudo se apague, alguém fecha a fenda do outro lado, sacrificando a própria magia."
    "Você acorda na biblioteca municipal sem lembrar de nada. Só sabe que, toda vez que vê uma lanterna, sente vontade de chorar."
    $ finish_ending('queda')
    return

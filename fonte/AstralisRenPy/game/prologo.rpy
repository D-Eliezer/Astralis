## Prólogo: a manhã do primeiro dia de aula.
## A tela fica preta: o protagonista ainda está dormindo e só ouve a voz da mãe.

define mae = Character("Mãe", color="#FFB38A", callback=voice_blip)

## Nome da amiga de infância (troque aqui se quiser outro nome).
define amiga_nome = "Yuna"

## A amiga de infância. As imagens ficam em images/characters ("amiga angry.png" etc.).
define amiga = Character("[amiga_nome]", color="#E0704A", image="amiga", callback=voice_blip)

## Texto do ronco, sem o som de digitação.
define ronco = Character(None, what_italic=True, what_color="#D6E6EA")

## Grito da mãe: texto maior e a tela treme.
define mae_grito = Character("Mãe", color="#FFB38A", what_size=44, what_bold=True, callback=voice_blip)

## Animação dos olhos abrindo e fechando (imagens em images/eye).
image olho_abre:
    Solid("#000")
    "olho 0" with Dissolve(0.3)
    pause 0.2
    "olho 1" with Dissolve(0.3)
    pause 0.15
    "olho 2" with Dissolve(0.3)
    pause 0.1
    "olho 3" with Dissolve(0.4)

image olho_fecha:
    "olho 3"
    "olho 4" with Dissolve(0.25)
    pause 0.1
    "olho 5" with Dissolve(0.25)
    pause 0.1
    Solid("#000") with Dissolve(0.3)

label prologo:
    scene black
    stop music fadeout 1.0
    pause 1.0

    "..."
    play sound "audio/sfx/snore.wav" loop
    ronco "{cps=8}Zzzzzz...{/cps}"
    mae "{i}Filho...{/i}"
    stop sound fadeout 0.5

label pr_acorda:
    scene black
    mae "Filho, acorda! Você vai se atrasar!"

    # Ele abre os olhos e vê o quarto.
    scene olho_abre
    $ renpy.pause(2.2, hard=True)

    menu:
        "Só mais cinco minutinhos...":
            scene olho_fecha
            $ renpy.pause(1.2, hard=True)
            "Você fecha os olhos novamente..."
        "Fingir que não ouviu":
            scene olho_fecha
            $ renpy.pause(1.2, hard=True)
            "Você prende a respiração e fica imóvel, como se isso fosse te deixar invisível."

label pr_escada:
    scene black
    play sound "audio/sfx/escadas.mp3"
    with hpunch
    "Passos pesados na escada. Cada degrau soa como uma contagem regressiva."

label pr_porta:
    # Batida forte na porta, sem texto.
    scene black
    window hide
    play sound "audio/sfx/bater_porta.wav"
    with vpunch
    $ renpy.pause(0.9, hard=True)
    window show

label pr_grito:
    scene black
    play sound "audio/sfx/hit.wav"
    with vpunch
    mae_grito "FILHO! É o seu PRIMEIRO DIA de aula e você ainda está na cama?!"

    play sound "audio/sfx/hit.wav"
    with hpunch
    mae_grito "A [amiga_nome] está te esperando lá fora faz quinze minutos!"

    mae "Ela já tocou a campainha três vezes, filho. TRÊS."

label pr_levantar:
    scene black
    "O nome dela atravessa o sono como um balde de água fria."
    "[amiga_nome]. Sua amiga de infância. A mesma que nunca se atrasou para nada na vida inteira."

    menu:
        "Pular da cama na hora":
            $ fx(honra=1)
            "Você joga o cobertor longe e quase tropeça no próprio pé."
        "“Já vou, já vou!” (sem sair do lugar)":
            with hpunch
            mae_grito "Eu tô OUVINDO você não levantar!"

label pr_final:
    scene black
    "Lá fora, uma voz conhecida grita seu nome, meio irritada, meio rindo."

    ## Continuação: aqui entra a próxima parte da nova história.
    centered "{size=50}Continua...{/size}"
    return

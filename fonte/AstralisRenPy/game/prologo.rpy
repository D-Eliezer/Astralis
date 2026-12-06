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

label prologo:
    scene black
    stop music fadeout 1.0
    pause 1.0

    "..."
    play sound "audio/sfx/snore.wav" loop
    ronco "{cps=8}Zzzzzz...{/cps}"
    mae "{i}[nome]...{/i}"
    stop sound fadeout 0.5
    mae "[nome], acorda! Você vai se atrasar!"

    menu:
        "Só mais cinco minutinhos...":
            "Você puxa o cobertor até a cabeça. A escuridão fica ainda mais confortável."
        "Fingir que não ouviu":
            "Você prende a respiração e fica imóvel, como se isso fosse te deixar invisível."

    play sound "audio/sfx/heavy.wav"
    with hpunch
    "Passos pesados na escada. Cada degrau soa como uma contagem regressiva."

    play sound "audio/sfx/hit.wav"
    with vpunch
    mae_grito "[nome!u]! É o seu PRIMEIRO DIA de aula e você ainda está na cama?!"

    play sound "audio/sfx/hit.wav"
    with hpunch
    mae_grito "A [amiga_nome] está te esperando lá fora faz quinze minutos!"

    mae "Ela já tocou a campainha três vezes, [nome]. TRÊS."

    "O nome dela atravessa o sono como um balde de água fria."
    "[amiga_nome]. Sua amiga de infância. A mesma que nunca se atrasou para nada na vida inteira."

    menu:
        "Pular da cama na hora":
            $ fx(honra=1)
            "Você joga o cobertor longe e quase tropeça no próprio pé."
        "“Já vou, já vou!” (sem sair do lugar)":
            with hpunch
            mae_grito "Eu tô OUVINDO você não levantar!"

    "Lá fora, uma voz conhecida grita seu nome, meio irritada, meio rindo."

    ## Continuação: aqui entra a próxima parte da nova história.
    centered "{size=50}Continua...{/size}"
    return

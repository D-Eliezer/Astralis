## Astralis: O Forasteiro da Academia Estelar
## Personagens, atributos, avisos e o início do jogo.
## A história em si está em story.rpy; os duelos em duel.rpy.

## ---------- Personagens ----------
## O "image" liga cada personagem às imagens em images/characters ("sena shy.png" etc.).

define ren  = Character("Ren Valcroix", color="#4FC3FF", image="ren", callback=voice_blip)
define sena = Character("Sena Aldwyn", color="#E89A6A", image="sena", callback=voice_blip)
define iris = Character("Iris Nocturne", color="#FF4D6D", image="iris", callback=voice_blip)
define orv  = Character("Diretora Orvalla", color="#E8D8B0", image="orv", callback=voice_blip)
define malv = Character("Vice-diretor Malvoren", color="#B6FF6A", image="malv", callback=voice_blip)
define p    = Character("[nome]", color="#9FE3FF", callback=voice_blip)
define voz  = Character("Voz misteriosa", color="#FF7A90", what_italic=True, callback=voice_blip)
define narrator = Character(None, what_italic=True, what_color="#D6E6EA", callback=voice_blip)

## Posição e "respiração" dos personagens em cena.
transform stage_center:
    xalign 0.5 yalign 1.0 yoffset 40
    block:
        ease 2.2 yoffset 34
        ease 2.2 yoffset 40
        repeat

## ---------- Estado da partida ----------
default nome = "Kai"
default elemento = "Chama"
default el_desc = ""
default top_name = ""
default poder = 0
default saber = 0
default honra = 0
default corr = 0
default fama = 0
default af_ren = 0
default af_sena = 0
default af_iris = 0
default flags = set()
default toasts = []

## Finais descobertos ficam salvos mesmo entre partidas.
default persistent.endings = set()

init -1 python:
    import random

    ROMANCES = [("sena", "Sena"), ("ren", "Ren"), ("iris", "Iris")]
    ELEMENTS = {
        u"Chama": (u"vermelho-rubi, quente como uma fornalha", u"Lança Rubra"),
        u"Maré": (u"azul-profundo, como o fundo do oceano", u"Maremoto"),
        u"Tempestade": (u"branco-elétrico, estalando no ar", u"Raio Celeste"),
        u"Sombra": (u"um negro que engole a luz ao redor", u"Abraço Sombrio"),
    }
    ENDINGS = [
        ("sena", u"Runas para Dois"), ("ren", u"O Gelo que Derrete"), ("iris", u"Sob a Mesma Sombra"),
        ("solo", u"Arquimago das Estrelas"), ("casa", u"Lembranças de Astralis"), ("trono", u"Coroa do Véu"),
        ("vaso", u"O Recipiente"), ("queda", u"O Véu se Fecha"),
    ]
    LABELS = {"poder": u"Poder", "saber": u"Saber", "honra": u"Honra", "corr": u"Corrupção", "fama": u"Fama",
              "af_ren": u"Ren ♥", "af_sena": u"Sena ♥", "af_iris": u"Iris ♥"}

    def top_key():
        best = "sena"
        for key, _ in ROMANCES:
            if getattr(store, "af_" + key) > getattr(store, "af_" + best):
                best = key
        return best

    def topv():
        return getattr(store, "af_" + top_key())

    def refresh_derived():
        store.top_name = dict(ROMANCES)[top_key()]
        store.el_desc = ELEMENTS[store.elemento][0]

    def fx(**changes):
        # Muda atributos/afeto e mostra um aviso para cada mudança.
        for key, value in changes.items():
            setattr(store, key, getattr(store, key) + value)
            sign = "+" if value > 0 else ""
            love = key.startswith("af_")
            toast(u"%s %s%d" % (LABELS[key], sign, value), "#FF7A90" if love else ("#B6FF6A" if key == "corr" else "#9FE3FF"))
            if love and value > 0:
                renpy.play("audio/sfx/chime.wav", channel="sound")
        refresh_derived()

    def flag(name):
        store.flags.add(name)

    def set_el(name):
        store.elemento = name
        refresh_derived()
        toast(u"Afinidade: " + name, "#9FE3FF")

    _toast_id = [0]

    def toast(text, color):
        _toast_id[0] += 1
        store.toasts = store.toasts + [(_toast_id[0], text, color)]
        renpy.show_screen("toast_stack")

    def drop_toast(tid):
        store.toasts = [t for t in store.toasts if t[0] != tid]
        renpy.restart_interaction()

    def finish_ending(key):
        persistent.endings.add(key)
        renpy.save_persistent()
        renpy.call_screen("ending_card", key=key)

    # Som de "digitação" enquanto o texto aparece.
    def voice_blip(event, interact=True, **kwargs):
        if not interact:
            return
        if event == "show":
            renpy.music.play("audio/sfx/blip.wav", channel="blip", loop=True)
        elif event in ("slow_done", "end"):
            renpy.music.stop(channel="blip", fadeout=0.05)

    renpy.music.register_channel("blip", "sfx", loop=True)

## ---------- Início ----------
label start:
    stop music fadeout 1.0
    scene black with fade
    $ nome = renpy.input(u"Qual é o seu nome?", default=u"Kai", length=16).strip() or u"Kai"
    $ refresh_derived()
    jump prologo

## ---------- Música por cenário ----------
## Troca a música sozinha quando o cenário muda (calma, sonho ou tensão).
init python:
    MUSIC = {"arena": "tense", "gate": "tense", "void": "dream", "home": "dream"}

    def music_for_scene(*args, **kwargs):
        bg = renpy.get_attributes("bg")
        if bg:
            track = "audio/music/%s.wav" % MUSIC.get(bg[0], "calm")
            if renpy.music.get_playing("music") != track:
                renpy.music.play(track, channel="music", loop=True, fadeout=1.0, fadein=1.0)

    config.start_interact_callbacks.append(music_for_scene)

## ---------- Telas: avisos, ficha e finais ----------
screen toast_stack():
    zorder 100
    vbox:
        xpos 1890 xanchor 1.0 ypos 24
        spacing 10
        for tid, msg, color in toasts:
            frame:
                xalign 1.0
                background Frame("gui/notify.png", 24, 24)
                padding (28, 12)
                text msg size 30 color color at toast_in
    # Os temporizadores ficam fora da caixa, para ela não esticar pela tela toda.
    for tid, msg, color in toasts:
        timer 2.6 action Function(drop_toast, tid)

transform toast_in:
    alpha 0.0 xoffset 30
    easein 0.25 alpha 1.0 xoffset 0

screen sheet():
    tag menu
    use game_menu(_("Ficha"), scroll="viewport"):
        vbox:
            spacing 18 xfill True
            text "[nome] — afinidade: [elemento]" size 40 color "#9FE3FF"
            for key, label in [("poder", "Poder"), ("saber", "Saber"), ("honra", "Honra"), ("fama", "Fama"), ("corr", "Corrupção")]:
                use meter(label, getattr(store, key), 6, "#B6FF6A" if key == "corr" else "#9FE3FF")
            null height 10
            text _("Afeto") size 40
            for key, label in ROMANCES:
                use meter(label, getattr(store, "af_" + key), 12, "#FF7A90")
            null height 10
            text _("Poder aumenta o golpe, Saber o feitiço e Honra a vida nos duelos. Quem tiver mais afeto pode ajudar na batalha final.") size 28 color "#A9C4CC"

screen meter(label, value, maximum, color):
    hbox:
        spacing 24 yalign 0.5
        text label size 34 min_width 260
        bar value StaticValue(max(0, value), maximum) xsize 700 ysize 26 left_bar Frame(Solid(color), 0, 0) right_bar Frame(Solid("#123440"), 0, 0) yalign 0.5
        text str(value) size 34 color "#A9C4CC"

screen endings_gallery():
    tag menu
    use game_menu(_("Finais"), scroll="viewport"):
        vbox:
            spacing 22
            text (u"%d de %d finais descobertos" % (len(persistent.endings), len(ENDINGS))) size 36 color "#9FE3FF"
            for i, (key, title) in enumerate(ENDINGS):
                if key in persistent.endings:
                    text "%d. %s" % (i + 1, title) size 38
                else:
                    text "%d. ???" % (i + 1) size 38 color "#5a7580"

screen ending_card(key):
    modal True
    zorder 200
    add Solid("#030d12cc")
    frame:
        xalign 0.5 yalign 0.5 xsize 1100
        background Frame("gui/frame.png", 40, 40)
        padding (70, 60)
        at transform:
            alpha 0.0 zoom 0.95
            easein 0.5 alpha 1.0 zoom 1.0
        vbox:
            spacing 26 xalign 0.5
            $ idx = [k for k, _ in ENDINGS].index(key)
            text (u"Final %d de %d" % (idx + 1, len(ENDINGS))) size 34 color "#9FE3FF" xalign 0.5
            text ENDINGS[idx][1] size 78 bold True xalign 0.5 text_align 0.5
            text _("Fim") size 44 color "#FF7A90" xalign 0.5
            text (u"Você descobriu %d de %d finais. Cada escolha, afeto e duelo leva a um destino diferente." % (len(persistent.endings), len(ENDINGS))) size 30 xalign 0.5 text_align 0.5 color "#D6E6EA"
            textbutton _("Voltar ao menu") action Return() xalign 0.5
    on "show" action Play("sound", "audio/sfx/win.wav")

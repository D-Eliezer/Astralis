## Duelos por turnos.
## O inimigo mostra a intenção antes; você responde com Golpe, Escudo ou Feitiço.
##  - Golpe: dano 5 + Poder (máx. +4), +2 de mana. Metade do dano se o inimigo estiver defendendo.
##  - Escudo: bloqueia 80% do dano, +3 de mana.
##  - Feitiço: custa 5 de mana (4 com Sombra), dano 11 + Saber (máx. +4), ignora defesa.
##  - Elementos: Chama +4 no feitiço · Maré cura 3 no escudo · Tempestade +2 no golpe · Sombra drena vida no feitiço.
##  - Vida: 30 + Honra x2 (máx. +8). Na luta final, quem tiver mais afeto (4 ou mais) ajuda.

init -1 python:
    ENEMIES = {
        "ren1": dict(sprite="ren", name=u"Ren Valcroix", hp=22, atk=4, big=9, special=u"Lança de Gelo", allies=False),
        "ren2": dict(sprite="ren", name=u"Ren Valcroix", hp=34, atk=5, big=12, special=u"Inverno Absoluto", allies=False),
        "malv": dict(sprite="malv", name=u"Malvoren", hp=48, atk=6, big=15, special=u"Eclipse do Véu", allies=True),
    }
    MAX_MP = 12

    class Duel(object):
        def __init__(self, enemy_id):
            e = ENEMIES[enemy_id]
            self.e = e
            self.max_hp = 30 + min(store.honra, 4) * 2
            self.mp = 5
            self.reduce = 0
            self.log = u"O duelo começa!"
            if e["allies"] and topv() >= 4:
                ally = top_key()
                if ally == "sena":
                    self.max_hp += 10
                    self.log = u"Sena protege você: +10 de vida."
                elif ally == "ren":
                    self.reduce = 2
                    self.log = u"Ren ergue gelo ao seu lado: −2 de dano recebido."
                else:
                    self.mp += 4
                    self.log = u"Iris empresta as sombras: +4 de mana."
            self.hp = self.max_hp
            self.ehp = e["hp"]
            self.intent = "atk"
            self.over = None
            self.fx_count = 0

        @property
        def spell_cost(self):
            return 4 if store.elemento == u"Sombra" else 5

        @property
        def spell_name(self):
            return ELEMENTS[store.elemento][1]

        def intent_text(self):
            n = self.e["name"]
            if self.over:
                return u""
            if self.intent == "def":
                return n + u" assume postura defensiva — golpes causam metade do dano."
            if self.intent == "charge":
                return n + u" concentra mana... {color=#FF7A90}{b}" + self.e["special"] + u" vem no próximo turno!{/b}{/color}"
            if self.intent == "big":
                return u"{color=#FF7A90}{b}" + self.e["special"] + u"!{/b}{/color} Defenda agora!"
            return n + u" prepara um ataque."

        def act(self, a):
            if self.over:
                return
            pd = heal = ed = 0
            el = store.elemento
            if a == "golpe":
                pd = 5 + min(store.poder, 4) + (2 if el == u"Tempestade" else 0)
                self.mp += 2
                if self.intent == "def":
                    pd = (pd + 1) // 2
                msg = u"Seu golpe causa %d." % pd
                renpy.play("audio/sfx/hit.wav", channel="sound")
            elif a == "escudo":
                self.mp += 3
                if el == u"Maré":
                    heal = 3
                msg = u"Você ergue um escudo e recupera 3 de vida." if heal else u"Você ergue um escudo."
                renpy.play("audio/sfx/shield.wav", channel="sound")
            else:
                if self.mp < self.spell_cost:
                    return
                self.mp -= self.spell_cost
                pd = 11 + min(store.saber, 4) + (4 if el == u"Chama" else 0)
                if el == u"Sombra":
                    heal = pd // 3
                msg = u"Seu feitiço causa %d" % pd + (u" e drena %d de vida." % heal if heal else u".")
                renpy.play("audio/sfx/spell.wav", channel="sound")
            self.mp = min(MAX_MP, self.mp)

            if self.intent == "atk":
                ed = self.e["atk"] + (1 if renpy.random.random() < 0.5 else 0)
            elif self.intent == "big":
                ed = self.e["big"]
            if ed:
                if a == "escudo":
                    ed = (ed * 2 + 9) // 10   # 20%, arredondado para cima
                ed = max(0, ed - self.reduce)
                msg += u" %s causa %d de dano." % (self.e["name"], ed)

            self.ehp -= pd
            self.hp = min(self.max_hp, self.hp + heal) - ed

            if pd:
                floater(u"-%d" % pd, "#F3EFE6", 0.5, 0.42)
            if heal:
                floater(u"+%d" % heal, "#7FE0B0", 0.25, 0.62)
                renpy.play("audio/sfx/heal.wav", channel="audio")
            if ed:
                floater(u"-%d" % ed, "#FF7A90", 0.75, 0.62)
            if ed > 2:
                heavy = ed >= 9
                renpy.show_layer_at([duel_shake_heavy if heavy else duel_shake], layer="master", reset=True)
                renpy.show_screen("hit_flash", strength=0.45 if heavy else 0.25)
                if heavy:
                    renpy.play("audio/sfx/heavy.wav", channel="audio")
                    if persistent.vibrate:
                        renpy.vibrate(0.25)

            if self.ehp <= 0:
                self.over = "win"
                msg += u" %s cai. {b}Vitória!{/b}" % self.e["name"]
                renpy.play("audio/sfx/win.wav", channel="sound")
                renpy.show(self.e["sprite"] + " sad", at_list=[stage_center])
            elif self.hp <= 0:
                self.hp = 0
                self.over = "lose"
                msg += u" Você não consegue mais se levantar. {b}Derrota...{/b}"
                renpy.play("audio/sfx/lose.wav", channel="sound")
                renpy.show(self.e["sprite"] + " smug", at_list=[stage_center])
            else:
                r = renpy.random.random()
                self.intent = "big" if self.intent == "charge" else ("atk" if r < 0.5 else ("def" if r < 0.72 else "charge"))
            self.log = msg
            renpy.restart_interaction()

    _float_id = [0]

    def floater(txt, color, x, y):
        _float_id[0] += 1
        renpy.show_screen("damage_float", txt=txt, color=color, x=x, y=y, _tag="float%d" % _float_id[0])

    def run_duel(enemy_id):
        store.duel = Duel(enemy_id)
        renpy.show(store.duel.e["sprite"] + " serious", at_list=[stage_center])
        renpy.with_statement(dissolve)
        quick = store.quick_menu
        store.quick_menu = False
        try:
            won = renpy.call_screen("duel_screen")
        finally:
            store.quick_menu = quick
        return won

default persistent.vibrate = True
default duel = None

transform duel_shake:
    xoffset 0
    linear 0.04 xoffset -10
    linear 0.04 xoffset 9
    linear 0.04 xoffset -6
    linear 0.04 xoffset 4
    linear 0.04 xoffset 0

transform duel_shake_heavy:
    xoffset 0 yoffset 0
    linear 0.05 xoffset -24 yoffset 6
    linear 0.05 xoffset 20 yoffset -8
    linear 0.05 xoffset -14 yoffset 4
    linear 0.05 xoffset 9
    linear 0.05 xoffset -4 yoffset 0
    linear 0.05 xoffset 0

screen hit_flash(strength=0.3):
    zorder 50
    add Solid("#FF7A90") at transform:
        alpha strength
        linear 0.35 alpha 0.0
    timer 0.4 action Hide()

screen damage_float(txt, color, x, y):
    zorder 60
    text txt:
        size 90 bold True color color outlines [(5, "#0a141a", 0, 0)]
        xanchor 0.5 yanchor 0.5 xpos x ypos y
        at transform:
            alpha 1.0 yoffset 0
            parallel:
                easeout 0.9 yoffset -150
            parallel:
                pause 0.5
                linear 0.4 alpha 0.0
    timer 1.0 action Hide()

screen duel_screen():
    modal True
    zorder 10

    # Barra do inimigo, no topo.
    frame:
        xalign 0.5 ypos 24 xsize 1500
        background Frame("gui/frame.png", 30, 30)
        padding (40, 22)
        vbox:
            spacing 10
            hbox:
                xfill True
                text duel.e["name"] size 40 bold True
                text "%d/%d" % (max(0, duel.ehp), duel.e["hp"]) size 34 color "#A9C4CC" xalign 1.0
            bar value AnimatedValue(max(0, duel.ehp), duel.e["hp"], 0.4) ysize 26 left_bar Frame(Solid("#FF7A90"), 0, 0) right_bar Frame(Solid("#123440"), 0, 0)

    # Painel do jogador, embaixo.
    frame:
        xalign 0.5 yalign 1.0 yoffset -20 xsize 1840
        background Frame("gui/frame.png", 30, 30)
        padding (44, 30)
        hbox:
            spacing 50
            vbox:
                xsize 760 spacing 10
                hbox:
                    xfill True
                    text nome size 36 bold True
                    text "%d/%d" % (duel.hp, duel.max_hp) size 32 color "#A9C4CC" xalign 1.0
                bar value AnimatedValue(duel.hp, duel.max_hp, 0.4) ysize 24 left_bar Frame(Solid("#7FE0B0"), 0, 0) right_bar Frame(Solid("#123440"), 0, 0)
                hbox:
                    xfill True
                    text _("Mana") size 32
                    text "%d/%d" % (duel.mp, MAX_MP) size 32 color "#A9C4CC" xalign 1.0
                bar value AnimatedValue(duel.mp, MAX_MP, 0.3) ysize 24 left_bar Frame(Solid("#9FE3FF"), 0, 0) right_bar Frame(Solid("#123440"), 0, 0)
                null height 6
                text duel.intent_text() size 30 color "#9FE3FF"
                text duel.log size 28 color "#D6E6EA"
            vbox:
                yalign 0.5 spacing 16 xfill True
                if duel.over:
                    textbutton _("Continuar"):
                        style "duel_button" xfill True
                        action Return(duel.over == "win")
                else:
                    hbox:
                        spacing 16
                        textbutton _("Golpe\n{size=24}{color=#A9C4CC}dano + mana{/color}{/size}"):
                            style "duel_button"
                            action Function(duel.act, "golpe")
                        textbutton _("Escudo\n{size=24}{color=#A9C4CC}bloqueia 80%{/color}{/size}"):
                            style "duel_button"
                            action Function(duel.act, "escudo")
                        textbutton (duel.spell_name + u"\n{size=24}{color=#A9C4CC}%d de mana{/color}{/size}" % duel.spell_cost):
                            style "duel_button"
                            action Function(duel.act, "feitico")
                            sensitive duel.mp >= duel.spell_cost

style duel_button is button:
    xsize 300 ysize 150
    background Frame("gui/frame.png", 24, 24)
    hover_background Frame(Solid("#163f4e"), 0, 0)
    insensitive_background Frame(Solid("#0b253080"), 0, 0)
style duel_button_text is button_text:
    size 36 xalign 0.5 yalign 0.5 text_align 0.5
    color "#F3EFE6" hover_color "#FF7A90" insensitive_color "#5a7580"

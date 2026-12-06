## Ferramenta de teste: pular direto para uma cena.
## Para tirar do jogo final, troque True por False.
define dev_mode = True

## Pontos da história que aparecem na lista (rótulo, nome mostrado).
define DEV_CENAS = [
    ("prologo", "Prólogo — começo (ronco)"),
    ("pr_acorda", "Prólogo — a mãe chama / olhos abrem"),
    ("pr_escada", "Prólogo — passos na escada"),
    ("pr_porta", "Prólogo — batida na porta"),
    ("pr_grito", "Prólogo — a mãe grita"),
    ("pr_levantar", "Prólogo — levantar da cama"),
    ("pr_final", "Prólogo — a amiga grita lá fora"),
]

screen dev_cenas():
    modal True
    zorder 150
    add Solid("#030d12d0")
    frame:
        xalign 0.5 yalign 0.5 xsize 1000
        background Frame("gui/frame.png", 40, 40)
        padding (60, 50)
        vbox:
            spacing 14
            text _("Cenas (teste)") size 56 color "#FF7A90"
            text _("Escolha uma cena para ir direto para ela.") size 28 color "#A9C4CC"
            null height 8
            for lbl, nome_cena in DEV_CENAS:
                textbutton nome_cena action [Hide("dev_cenas"), Stop("sound"), Stop("music"), Jump(lbl)]
            null height 12
            textbutton _("Fechar") action Hide("dev_cenas")
    key "game_menu" action Hide("dev_cenas")

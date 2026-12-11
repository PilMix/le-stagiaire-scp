"""SCP-035 « Le Masque possessif » / « The Possessive Mask » (style v2, 11/12/2026).
Dessin ORIGINAL d'apres la description ecrite de l'article (CC BY-SA 3.0, « SCP-035 » par « Kain Pathos Crow ») :
masque de comedie en porcelaine blanche, qui devient parfois masque de tragedie ; un liquide noir, visqueux et corrosif
suinte des yeux et de la bouche (seulement sur la face avant) ; garde dans une vitrine de verre epaisse sur un socle.
Aucun fan art ni image de jeu reprise. Rien de gore : le liquide est noir, ce qu'il touche « fond » (metal, verre).
  masque(c, cx, cy, s, t, expr, coulure, rim, lueur)    : le masque seul, centre (cx, cy) ; ~340 px de haut a s = 1
  dessiner(c, cx, fy, s, t, expr, coulure, fonte, vide) : socle + vitrine + masque (fy = sol)
  porteur(c, cx, fy, s, t)                              : silhouette d'un gardien (pour contre_jour) ; renvoie (x, y, s) du visage
"""
import math, random, cairo
from scp_lib import hexc, rrect
from scp import v2 as SV2

POR, POR2, POR3 = hexc('f3efe6'), hexc('d8d0c1'), hexc('a79d8b')
NOIR = (.03, .025, .03)

def _trous(c, expr, sens=1.0):
    """Chemins des yeux et de la bouche (repere du masque : centre (0, 0), hauteur ~340)."""
    com = expr == 'comedie'
    for sx in (-1, 1):                       # yeux : croissants (rieurs = arc vers le haut ; tristes = tombants vers l'exterieur)
        c.save(); c.translate(sx*62, -30)
        if com:
            c.move_to(-46, 10); c.curve_to(-30, -40, 30, -40, 46, 10); c.curve_to(26, -12, -26, -12, -46, 10)
        else:
            c.rotate(sx*.32); c.move_to(-46, -8); c.curve_to(-30, 34, 30, 34, 46, -8); c.curve_to(26, 14, -26, 14, -46, -8)
        c.close_path(); c.restore()
    c.save(); c.translate(0, 92)            # bouche : grand croissant
    if com:
        c.move_to(-92, -18); c.curve_to(-60, 70, 60, 70, 92, -18); c.curve_to(50, 14, -50, 14, -92, -18)
    else:
        c.move_to(-80, 40); c.curve_to(-50, -44, 50, -44, 80, 40); c.curve_to(44, 4, -44, 4, -80, 40)
    c.close_path(); c.restore()

def _sources(expr):
    """Points d'ou le liquide coule (bas des yeux, coins de la bouche)."""
    if expr == 'comedie':
        return [(-70, -18, 1.0), (58, -18, .8), (-84, 80, .7), (86, 82, .9), (0, 130, .6)]
    return [(-86, -6, 1.0), (84, -6, .9), (-74, 128, .8), (72, 128, .7)]

def masque(c, cx, cy, s=1.0, t=0.0, expr='comedie', coulure=0.4, rim=None, lueur=0.0, a=1.0):
    """Le masque seul. coulure 0..1 : longueur des larmes noires ; lueur : halo blanc froid (dans le noir)."""
    if lueur > 0:
        g = cairo.RadialGradient(cx, cy, 20*s, cx, cy, 330*s)
        g.add_color_stop_rgba(0, .85, .9, 1, .45*lueur*a); g.add_color_stop_rgba(1, .85, .9, 1, 0)
        c.set_source(g); c.arc(cx, cy, 330*s, 0, 2*math.pi); c.fill()
    def f(c, mode):
        k = lambda col: SV2._mode(c, mode, col, .45, rim)
        c.save(); c.translate(cx, cy); c.scale(s, s)
        # forme : ovale un peu plus large en haut, menton arrondi, front bombe
        c.move_to(0, -175); c.curve_to(120, -178, 150, -70, 138, 10); c.curve_to(128, 110, 70, 168, 0, 172)
        c.curve_to(-70, 168, -128, 110, -138, 10); c.curve_to(-150, -70, -120, -178, 0, -175); c.close_path()
        if mode == 'normal':
            g = cairo.RadialGradient(-40, -70, 20, 0, 0, 200)
            g.add_color_stop_rgba(0, *POR[:3], a); g.add_color_stop_rgba(.7, *POR2[:3], a); g.add_color_stop_rgba(1, *POR3[:3], a)
            c.set_source(g)
        else: k(POR)
        c.fill()
        if mode == 'normal':
            # trous noirs, avec un liseré plus sombre (epaisseur de la porcelaine)
            _trous(c, expr); c.set_source_rgba(*POR3[:3], a); c.set_line_width(10); c.stroke()
            _trous(c, expr); c.set_source_rgba(*NOIR, a); c.fill()
            # sourcils peints, fins, et pommettes (le masque « joue » une emotion)
            c.set_source_rgba(.25, .22, .2, .75*a); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for sx in (-1, 1):
                if expr == 'comedie': c.move_to(sx*24, -96); c.curve_to(sx*50, -122, sx*90, -122, sx*112, -92)
                else: c.move_to(sx*24, -112); c.curve_to(sx*50, -100, sx*90, -84, sx*112, -66)
                c.stroke()
            c.set_source_rgba(.9, .55, .55, .16*a)
            for sx in (-1, 1): c.arc(sx*92, 52, 30, 0, 2*math.pi); c.fill()
            # fine felure de porcelaine
            c.set_source_rgba(.45, .4, .35, .6*a); c.set_line_width(2.5)
            c.move_to(70, -168); c.line_to(58, -130); c.line_to(72, -104); c.line_to(62, -80); c.stroke()
            # reflet vernis
            c.set_source_rgba(1, 1, 1, .5*a); c.set_line_width(9)
            c.move_to(-104, -84); c.curve_to(-112, -40, -110, 0, -100, 30); c.stroke()
            # larmes noires visqueuses (face avant seulement)
            if coulure > 0:
                for i, (x, y, f_) in enumerate(_sources(expr)):
                    L = (40 + 170*f_)*coulure*(1 + .06*math.sin(t*2 + i))
                    w = 13 + 5*f_
                    c.set_source_rgba(*NOIR, .96*a)
                    c.move_to(x - w*.55, y); c.curve_to(x - w*.25, y + L*.45, x - w*.3, y + L*.7, x - w*.62, y + L*.86)
                    c.curve_to(x - w*.9, y + L + w*1.1, x + w*.9, y + L + w*1.1, x + w*.62, y + L*.86)
                    c.curve_to(x + w*.3, y + L*.7, x + w*.25, y + L*.45, x + w*.55, y); c.close_path(); c.fill()
                    c.set_source_rgba(1, 1, 1, .35*a); c.set_line_width(3)          # brillance du liquide
                    c.move_to(x - w*.2, y + 8); c.line_to(x - w*.2, y + L*.8); c.stroke()
        c.restore()
    SV2._passes(c, f, s, rim, 'peau' if a > .5 else None, None)

def goutte(c, x, y, s=1.0, a=1.0):
    """Une goutte noire qui tombe."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -26); c.curve_to(10, -6, 14, 6, 0, 14); c.curve_to(-14, 6, -10, -6, 0, -26); c.close_path()
    c.set_source_rgba(*NOIR, a); c.fill()
    c.set_source_rgba(1, 1, 1, .4*a); c.arc(-4, 2, 3, 0, 2*math.pi); c.fill(); c.restore()

def dessiner(c, cx, fy, s=1.0, t=0.0, expr='comedie', coulure=0.3, fonte=0.0, vide=False, flaque=0.0):
    """Socle d'acier + vitrine de verre epaisse + masque. fonte 0..1 : la vitre coule et se perce ; vide : plus de masque."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    # socle (colonne d'acier)
    c.set_source_rgba(0, 0, 0, .45); c.save(); c.translate(14, 4); c.scale(1, .2); c.arc(0, 0, 200, 0, 2*math.pi); c.restore(); c.fill()
    g = cairo.LinearGradient(-130, 0, 130, 0)
    g.add_color_stop_rgba(0, .20, .22, .26, 1); g.add_color_stop_rgba(.35, .42, .45, .5, 1); g.add_color_stop_rgba(1, .14, .15, .18, 1)
    c.set_source(g); c.rectangle(-120, -420, 240, 420); c.fill()
    c.set_source_rgba(.5, .53, .58, 1); c.rectangle(-170, -450, 340, 38); c.fill()
    c.set_source_rgba(.28, .3, .34, 1); c.rectangle(-150, -22, 300, 22); c.fill()
    c.set_source_rgba(.95, .75, .15, 1); c.rectangle(-120, -300, 240, 26); c.fill()       # bande jaune
    c.set_source_rgba(.08, .08, .1, 1)
    for k in range(6): c.move_to(-120 + k*48, -300); c.line_to(-96 + k*48, -300); c.line_to(-120 + k*48 + 22, -274); c.line_to(-144 + k*48 + 22, -274); c.close_path(); c.fill()
    if flaque > 0:     # flaque noire qui deborde du socle
        c.set_source_rgba(*NOIR, 1); c.save(); c.translate(0, -450); c.scale(1, .18); c.arc(0, 0, 170*flaque, 0, 2*math.pi); c.restore(); c.fill()
        for k, x in enumerate((-150, -60, 90, 160)):
            if abs(x) < 170*flaque: c.rectangle(x - 7, -450, 14, 40 + 160*flaque*((k*37) % 5)/5); c.fill()
    c.restore()
    # masque sur sa tige, dans la vitrine
    my = fy - (450 + 230)*s
    if not vide:
        c.set_source_rgba(.12, .12, .14, 1); c.rectangle(cx - 8*s, my + 100*s, 16*s, 130*s); c.fill()
        masque(c, cx, my, .78*s, t, expr, coulure)
    # vitrine : verre epais, bords bleutes, reflets ; fonte : coulures et trous
    x0, x1, y0, y1 = cx - 180*s, cx + 180*s, fy - 900*s, fy - 450*s
    c.set_source_rgba(.7, .85, 1, .10); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    c.set_source_rgba(.75, .9, 1, .55); c.set_line_width(10*s); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.stroke()
    c.set_source_rgba(.8, .92, 1, .45); c.rectangle(x0 - 10*s, y0 - 26*s, x1 - x0 + 20*s, 26*s); c.fill()
    c.set_source_rgba(1, 1, 1, .28); c.set_line_width(16*s)
    for d in (60, 130):
        c.move_to(x0 + d*s, y0 + 20*s); c.line_to(x0 + (d - 50)*s, y0 + 140*s); c.stroke()
    if fonte > 0:
        r = random.Random(35)
        for k in range(9):
            x = r.uniform(x0 + 20*s, x1 - 20*s); y = r.uniform(y0 + 60*s, y0 + 260*s); L = (40 + r.uniform(60, 220)*fonte)*s
            w = r.uniform(8, 16)*s
            c.set_source_rgba(.75, .9, 1, .55); c.move_to(x - w, y); c.curve_to(x - w, y + L*.6, x - w*.6, y + L, x, y + L)
            c.curve_to(x + w*.6, y + L, x + w, y + L*.6, x + w, y); c.close_path(); c.fill()
            c.set_source_rgba(*NOIR, .8); c.set_line_width(3*s); c.move_to(x - w*.3, y); c.line_to(x - w*.3, y + L*.9); c.stroke()
        if fonte > .5:      # trous : on voit le noir a travers
            for (hx, hy, hr) in ((x0 + 90*s, y0 + 300*s, 40), (x1 - 70*s, y0 + 190*s, 30)):
                rr = hr*s*(fonte - .5)*2
                c.set_source_rgba(.75, .9, 1, .6); c.set_line_width(5*s); c.arc(hx, hy, rr + 4*s, 0, 2*math.pi); c.stroke()
                c.set_source_rgba(.02, .02, .03, .9); c.arc(hx, hy, rr, 0, 2*math.pi); c.fill()

def porteur(c, cx, fy, s=1.0, t=0.0):
    """Silhouette d'un gardien (casquette, epaules, bras qui pendent) ; a peindre en noir par contre_jour.
    Renvoie (x, y, s) ou poser le masque sur son visage."""
    sw = 4*math.sin(t*1.6)
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(0, 0, 0, 1)
    for sd in (-1, 1):                                      # jambes
        c.move_to(sd*20, -420); c.line_to(sd*70, -420); c.line_to(sd*62, 0); c.line_to(sd*14, 0); c.close_path(); c.fill()
    c.move_to(-120, -720); c.curve_to(-140, -600, -110, -480, -90, -400); c.line_to(90, -400)   # torse (veste)
    c.curve_to(110, -480, 140, -600, 120, -720); c.curve_to(60, -760, -60, -760, -120, -720); c.close_path(); c.fill()
    c.set_line_width(46)                                    # bras ballants, un peu trop longs
    c.move_to(-118, -700); c.line_to(-150 + sw, -470); c.line_to(-140 + sw, -260); c.stroke()
    c.move_to(118, -700); c.line_to(152 - sw, -470); c.line_to(144 - sw, -250); c.stroke()
    c.set_line_width(26); c.move_to(0, -740); c.line_to(0, -800); c.stroke()                     # cou
    c.save(); c.translate(0, -870); c.rotate(.12); c.scale(1, 1.15); c.arc(0, 0, 70, 0, 2*math.pi); c.restore(); c.fill()   # tete penchee
    c.move_to(-86, -920); c.curve_to(-70, -990, 70, -990, 86, -920); c.line_to(120, -905); c.line_to(-90, -905); c.close_path(); c.fill()  # casquette
    c.restore()
    return cx + 8*s, fy - 862*s, s

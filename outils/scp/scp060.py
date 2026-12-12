"""SCP-060 « Le Squelette en feu » / « The Burning Skeleton » (style v2, 12/12/2026).
Dessin ORIGINAL d'apres la description ecrite de l'article (CC BY-SA 3.0, « SCP-060 » par « Dexanote ») : un bosquet de
dix-sept chenes blancs ; si l'on en brule le moindre morceau, il en sort SCP-060-Alpha, un squelette humain adulte
d'environ 2,30 m, enveloppe de flammes d'un blanc eclatant, rapide et hostile. Aucun fan art ni image de jeu reprise.
Rien de gore : des os propres, du feu blanc, des branches noircies ; on montre peu (silhouette, lueur, doigts).
  squelette(c, cx, fy, s, t, feu, pose, rim) : le squelette (~1000 px de haut a s = 1), fy = sol ; pose 'debout' | 'court' | 'tend'
  flammes(c, cx, fy, s, t, a)                : la lueur et les flammes blanches seules (sans les os)
  chene(c, x, fy, s, t, brule)               : un chene blanc (ecorce gris clair) ; brule = taches noircies 0 -> 1
  branche(c, x, y, s, t, brule)              : branche en gros plan (vue a la lampe)
  briquet(c, x, y, s, t, ouvert, flamme)     : briquet generique (aucune marque), autocollant jaune « NIV. 0 »
  arrosoir(c, x, y, s, t, verse)             : arrosoir en zinc (10 L)
  dessiner(c, cx, fy, s, t)                  : le squelette en feu (roulette, miniatures)
"""
import math, random, cairo
from scp_lib import hexc, rrect, text, INK, YEL, RED
from scp import v2 as SV2

OS, OS2, OS3, CREUX = hexc('ece7da'), hexc('c4bcaa'), hexc('948b78'), hexc('1a1512')
FEU_BORD, FEU_COEUR = (.72, .84, 1.0), (1.0, 1.0, .98)

# --------------------------------------------------------------------------- squelette
def _articulations(pose, t):
    """Points du squelette (repere : pieds en (0, 0), haut = y negatif, ~1000 px)."""
    b = 5*math.sin(t*1.7)
    if pose == 'court':
        P = dict(crane=(70, -900), cou=(50, -840), epg=(-40, -790), epd=(130, -770), bas=(20, -470),
                 cog=(-120, -640), mag=(-170, -500), cod=(260, -700), mad=(380, -760),
                 hg=(-20, -460), gg=(-170, -280), pg=(-300, -120), hd=(60, -460), gd=(200, -300), pd=(150, -20))
    elif pose == 'tend':      # bras tendus vers toi
        P = dict(crane=(0, -930 + b), cou=(0, -860 + b), epg=(-105, -790 + b), epd=(105, -790 + b), bas=(0, -470),
                 cog=(-190, -700), mag=(-250, -760), cod=(190, -700), mad=(250, -760),
                 hg=(-50, -460), gg=(-62, -240), pg=(-58, -30), hd=(50, -460), gd=(62, -240), pd=(58, -30))
    else:
        P = dict(crane=(8, -930 + b), cou=(4, -860 + b), epg=(-105, -790 + b), epd=(105, -790 + b), bas=(0, -470),
                 cog=(-140, -590), mag=(-158, -395), cod=(140, -590), mad=(160, -395),
                 hg=(-50, -460), gg=(-62, -240), pg=(-58, -30), hd=(50, -460), gd=(62, -240), pd=(58, -30))
    return P

def _os(c, a, b, w):
    """Un os long : tige + deux renflements."""
    c.set_line_width(w); c.move_to(*a); c.line_to(*b); c.stroke()
    for p in (a, b): c.arc(p[0], p[1], w*.85, 0, 2*math.pi); c.fill()

def squelette(c, cx, fy, s=1.0, t=0.0, feu=1.0, pose='debout', rim=None, lueur_yeux=1.0):
    P = _articulations(pose, t)
    def f(c, mode):
        def k(col):
            if mode == 'ombre': c.set_source_rgba(0, 0, 0, .45)
            elif mode == 'rim': c.set_source_rgba(*rim)
            else: c.set_source_rgba(*col)
        c.save(); c.translate(cx, fy); c.scale(s, s)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        # jambes
        k(OS2)
        for h, g, p in (('hg', 'gg', 'pg'), ('hd', 'gd', 'pd')):
            _os(c, P[h], P[g], 22); _os(c, P[g], P[p], 18)
            x, y = P[p]; c.save(); c.translate(x + (14 if h == 'hd' else -14), y + 14); c.scale(1.9, .55); c.arc(0, 0, 26, 0, 2*math.pi); c.restore(); c.fill()
        # bassin
        k(OS); bx, by = P['bas']
        c.move_to(bx - 92, by - 30); c.curve_to(bx - 70, by - 90, bx - 20, by - 60, bx, by - 40); c.curve_to(bx + 20, by - 60, bx + 70, by - 90, bx + 92, by - 30)
        c.curve_to(bx + 80, by + 20, bx + 30, by + 30, bx, by + 10); c.curve_to(bx - 30, by + 30, bx - 80, by + 20, bx - 92, by - 30); c.close_path(); c.fill()
        # colonne
        k(OS2); cx0, cy0 = P['cou']
        for i in range(12):
            u = i/11; x = cx0 + (bx - cx0)*u + 10*math.sin(u*3); y = cy0 + (by - 40 - cy0)*u
            rrect(c, x - 13, y - 9, 26, 18, 6); c.fill()
        # cage thoracique
        ex, ey = (P['epg'][0] + P['epd'][0])/2, (P['epg'][1] + P['epd'][1])/2
        k(OS); c.set_line_width(13)
        for i in range(6):
            y = ey + 30 + i*36; w = 92 - abs(i - 2)*7 - (i > 3)*10
            for sd in (-1, 1):
                c.move_to(ex + (bx - ex)*i/14, y); c.curve_to(ex + sd*w*1.15, y - 6, ex + sd*w*1.1, y + 40, ex + sd*w*.55, y + 52); c.stroke()
        rrect(c, ex - 11, ey + 20, 22, 150, 8); c.fill()                              # sternum
        c.set_line_width(14)                                                       # clavicules
        for sd in ('epg', 'epd'): c.move_to(ex, ey + 14); c.line_to(*P[sd]); c.stroke()
        # bras (tres longs, doigts fins)
        for e, co, m in (('epg', 'cog', 'mag'), ('epd', 'cod', 'mad')):
            k(OS2 if e == 'epg' else OS); _os(c, P[e], P[co], 17); _os(c, P[co], P[m], 14)
            mx, my = P[m]; dx, dy = mx - P[co][0], my - P[co][1]; n = math.hypot(dx, dy) or 1
            ux, uy = dx/n, dy/n
            c.set_line_width(6)
            for i in range(4):
                a = (i - 1.5)*.22 + .1*math.sin(t*2 + i)
                ca, sa = math.cos(a), math.sin(a)
                vx, vy = ux*ca - uy*sa, ux*sa + uy*ca
                c.move_to(mx, my); c.line_to(mx + vx*40, my + vy*40); c.line_to(mx + vx*78 + vy*8, my + vy*78 - vx*8); c.stroke()
        # crane
        k(OS); x, y = P['crane']
        c.save(); c.translate(x, y); c.scale(1, 1.12); c.arc(0, 0, 58, 0, 2*math.pi); c.restore(); c.fill()
        rrect(c, x - 34, y + 34, 68, 46, 14); c.fill()                              # machoire
        if mode == 'normal':
            c.set_source_rgba(*CREUX)
            for sx in (-1, 1):
                c.save(); c.translate(x + sx*22, y + 2); c.scale(1, 1.15); c.arc(0, 0, 16, 0, 2*math.pi); c.restore(); c.fill()
            c.move_to(x, y + 22); c.line_to(x - 9, y + 40); c.line_to(x + 9, y + 40); c.close_path(); c.fill()
            c.set_line_width(3)
            for i in range(6): c.move_to(x - 25 + i*10, y + 54); c.line_to(x - 25 + i*10, y + 72); c.stroke()
            c.move_to(x - 30, y + 62); c.line_to(x + 30, y + 62); c.stroke()
            c.set_source_rgba(*OS3); c.set_line_width(3)                            # fissures et soudures
            c.move_to(x - 10, y - 60); c.line_to(x - 4, y - 40); c.line_to(x - 14, y - 26); c.stroke()
            c.move_to(x + 30, y - 46); c.line_to(x + 18, y - 30); c.stroke()
            c.set_source_rgba(0, 0, 0, .25)                                         # ombre sous les cotes
            for i in range(6):
                yy = ey + 60 + i*36; c.rectangle(ex - 70, yy, 140, 8); c.fill()
        c.restore()
    if feu > 0: flammes(c, cx, fy, s, t, feu, pose, derriere=True)
    SV2._passes(c, f, s, rim, 'peau', fy, 1000)
    if feu > 0: flammes(c, cx, fy, s, t, feu, pose, derriere=False)
    if lueur_yeux > 0:
        x, y = P['crane']
        for sx in (-1, 1):
            X, Y = cx + (x + sx*22)*s, fy + (y + 4)*s
            g = cairo.RadialGradient(X, Y, 0, X, Y, 34*s); g.add_color_stop_rgba(0, 1, 1, 1, .95*lueur_yeux); g.add_color_stop_rgba(1, .7, .85, 1, 0)
            c.set_source(g); c.arc(X, Y, 34*s, 0, 2*math.pi); c.fill()

def _langue(c, x, y, w, h, sway):
    c.move_to(x - w/2, y); c.curve_to(x - w/2, y - h*.45, x + sway - w*.25, y - h*.7, x + sway, y - h)
    c.curve_to(x + sway + w*.25, y - h*.7, x + w/2, y - h*.45, x + w/2, y); c.close_path()

def flammes(c, cx, fy, s=1.0, t=0.0, a=1.0, pose='debout', derriere=True):
    """Flammes blanches qui lechent le squelette (derriere : halo + grandes langues ; devant : petites langues vives)."""
    P = _articulations(pose, t)
    seg_ = [('crane', 'cou'), ('epg', 'cog'), ('cog', 'mag'), ('epd', 'cod'), ('cod', 'mad'), ('epg', 'bas'), ('epd', 'bas'),
            ('hg', 'gg'), ('gg', 'pg'), ('hd', 'gd'), ('gd', 'pd'), ('epg', 'epd')]
    pts = [P['crane'], (P['crane'][0], P['crane'][1] - 40)]
    for a_, b_ in seg_:
        for u in (.15, .5, .85): pts.append((P[a_][0] + (P[b_][0] - P[a_][0])*u, P[a_][1] + (P[b_][1] - P[a_][1])*u))
    c.save(); c.translate(cx, fy); c.scale(s, s)
    if derriere:
        g = cairo.RadialGradient(0, -560, 50, 0, -560, 760)
        g.add_color_stop_rgba(0, 1, 1, 1, .40*a); g.add_color_stop_rgba(.5, .7, .82, 1, .16*a); g.add_color_stop_rgba(1, .6, .75, 1, 0)
        c.set_source(g); c.arc(0, -560, 760, 0, 2*math.pi); c.fill()
    r = random.Random(60)
    for i, (x, y) in enumerate(pts):
        for j in range(2 if derriere else 1):
            ph = r.uniform(0, 6.28); sp = r.uniform(5, 9)
            h = (r.uniform(150, 290) if derriere else r.uniform(50, 120))*(0.7 + 0.3*math.sin(t*sp + ph))
            w = r.uniform(60, 110) if derriere else r.uniform(22, 44)
            dx = r.uniform(-40, 40); sway = 22*math.sin(t*sp*.7 + ph)
            if derriere:
                c.set_source_rgba(*FEU_BORD, .30*a); _langue(c, x + dx, y + 30, w, h, sway); c.fill()
                c.set_source_rgba(*FEU_COEUR, .42*a); _langue(c, x + dx, y + 30, w*.55, h*.7, sway*.8); c.fill()
            else:
                c.set_source_rgba(*FEU_COEUR, .55*a); _langue(c, x + dx*.5, y + 20, w, h, sway); c.fill()
    # etincelles qui montent
    for j in range(14):
        ph = r.uniform(0, 1); x0 = r.uniform(-200, 200); v = r.uniform(.5, 1.0)
        u = (t*v*.6 + ph) % 1.0
        c.set_source_rgba(1, 1, 1, (1 - u)*.8*a); c.arc(x0 + 30*math.sin(u*6 + j), -300 - u*900, 5*(1 - u) + 2, 0, 2*math.pi); c.fill()
    c.restore()

def dessiner(c, cx, fy, s=1.0, t=0.0):
    squelette(c, cx, fy, s, t, 1.0, 'debout')

# --------------------------------------------------------------------------- decor : chenes blancs
def chene(c, x, fy, s=1.0, t=0.0, brule=0.0, nuit=1.0):
    """Chene blanc : tronc court et epais, ecorce gris clair en plaques, couronne large de feuilles lobees (masses)."""
    r = random.Random(int(x*7 + fy))
    sway = 4*math.sin(t*.8 + x*.01)
    def f(c, mode):
        def k(col):
            if mode == 'ombre': c.set_source_rgba(0, 0, 0, .4)
            else: c.set_source_rgba(col[0]*nuit, col[1]*nuit, col[2]*nuit, 1)
        c.save(); c.translate(x, fy); c.scale(s, s)
        k(hexc('a9a69c'))
        c.move_to(-60, 0); c.curve_to(-46, -120, -40, -260, -50, -380); c.line_to(50, -380); c.curve_to(42, -260, 48, -120, 66, 0); c.close_path(); c.fill()
        c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for (a, b, d) in ((-30, -360, (-200, -560)), (30, -350, (190, -590)), (0, -380, (20, -660))):
            c.move_to(a, b); c.curve_to(a, b - 80, d[0]*.6, d[1] + 80, d[0], d[1]); c.stroke()
        rng = random.Random(17)
        for (bx, by, br) in ((-210, -600, 150), (200, -620, 160), (0, -720, 170), (-90, -520, 130), (110, -520, 130), (-300, -500, 100), (300, -510, 100)):
            k(hexc('2c4a2a')); c.arc(bx + sway, by, br, 0, 2*math.pi); c.fill()
            if mode == 'normal':
                c.set_source_rgba(.33*nuit, .52*nuit, .30*nuit, 1)
                for _ in range(5):
                    lx, ly = bx + sway + rng.uniform(-br*.6, br*.5), by + rng.uniform(-br*.7, br*.3)
                    c.arc(lx, ly, rng.uniform(16, 30), 0, 2*math.pi); c.fill()
        if mode == 'normal':
            c.set_source_rgba(.45*nuit, .44*nuit, .40*nuit, 1); c.set_line_width(4)        # plaques d'ecorce
            for i in range(9):
                yy = -30 - i*40; c.move_to(-36 + rng.uniform(-6, 6), yy); c.line_to(-36 + rng.uniform(10, 40), yy - 18); c.stroke()
                c.move_to(30 + rng.uniform(-6, 6), yy - 10); c.line_to(30 - rng.uniform(10, 30), yy - 30); c.stroke()
            if brule > 0:
                c.set_source_rgba(.05, .04, .04, .9*brule)
                for (bx, by, br) in ((-10, -150, 40), (20, -300, 30), (-180, -560, 70)):
                    c.arc(bx, by, br*brule, 0, 2*math.pi); c.fill()
        c.restore()
    c.save(); c.translate(10*s, 14*s); f(c, 'ombre'); c.restore(); f(c, 'normal')

def branche(c, x, y, s=1.0, t=0.0, brule=1.0):
    """Branche en gros plan : bois clair qui devient noir, craquele, fines lueurs blanches dans les fentes."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-.12)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(0, 0, 0, .45); c.set_line_width(90); c.move_to(-560, 24); c.curve_to(-200, -10, 200, 40, 600, 14); c.stroke()
    g = cairo.LinearGradient(-560, 0, 600, 0)
    g.add_color_stop_rgba(0, .66, .64, .58, 1); g.add_color_stop_rgba(.35, .55, .52, .46, 1)
    g.add_color_stop_rgba(.5, .10, .08, .07, 1); g.add_color_stop_rgba(1, .05, .04, .04, 1)
    c.set_source(g); c.set_line_width(84); c.move_to(-560, 0); c.curve_to(-200, -34, 200, 16, 600, -10); c.stroke()
    c.set_line_width(36); c.move_to(-100, -20); c.curve_to(-60, -120, 20, -200, 60, -260); c.stroke()
    c.set_source_rgba(.02, .02, .02, 1); c.set_line_width(5)            # craquelures du charbon
    r = random.Random(60)
    for i in range(16):
        xx = r.uniform(40, 560); c.move_to(xx, -30); c.line_to(xx + r.uniform(-14, 14), 0); c.line_to(xx + r.uniform(-10, 10), 30); c.stroke()
    for i in range(6):                                                 # braises blanches dans les fentes
        xx = 100 + i*85; a = .35 + .35*math.sin(t*5 + i*1.7)
        c.set_source_rgba(1, 1, 1, a*brule); c.set_line_width(3); c.move_to(xx, -24); c.line_to(xx + 6, 6); c.stroke()
    c.set_source_rgba(.35, .5, .3, 1)                                   # deux feuilles lobees encore vertes
    for (lx, ly, rot) in ((-430, -60, -.6), (-300, 50, .5)):
        c.save(); c.translate(lx, ly); c.rotate(rot)
        for j in range(4): c.arc(-30 + j*20, (j % 2)*10 - 5, 18, 0, 2*math.pi); c.fill()
        c.restore()
    c.restore()

def briquet(c, x, y, s=1.0, t=0.0, ouvert=False, flamme=0.0):
    """Briquet a capot (generique, sans marque), metal raye, autocollant jaune « NIV. 0 »."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, .45); rrect(c, -62, -120, 136, 250, 18); c.fill()
    g = cairo.LinearGradient(-70, 0, 70, 0)
    g.add_color_stop_rgba(0, .45, .47, .50, 1); g.add_color_stop_rgba(.4, .82, .84, .86, 1); g.add_color_stop_rgba(1, .38, .40, .43, 1)
    c.set_source(g); rrect(c, -70, -128, 136, 250, 18); c.fill()
    c.set_source_rgba(.2, .2, .22, 1); c.rectangle(-70, -40, 136, 6); c.fill()
    c.set_source_rgba(1, 1, 1, .25); c.set_line_width(2)
    for i in range(5): c.move_to(-50 + i*22, -20); c.line_to(-60 + i*22, 110); c.stroke()
    c.set_source_rgba(*YEL); c.save(); c.translate(0, 50); c.rotate(-.08); rrect(c, -50, -24, 100, 48, 6); c.fill()
    text(c, "NIV. 0", 0, 14, 30, INK, fnt='Archivo Black'); c.restore()
    if ouvert:
        c.set_source_rgba(.5, .52, .55, 1); c.save(); c.translate(66, -40); c.rotate(.9); rrect(c, 0, -90, 20, 90, 6); c.restore(); c.fill()
        c.set_source_rgba(.25, .25, .27, 1); c.rectangle(-30, -170, 60, 44); c.fill()
        c.set_source_rgba(.12, .12, .13, 1); c.arc(-46, -150, 22, 0, 2*math.pi); c.fill()
    if flamme > 0:
        g = cairo.RadialGradient(0, -230, 0, 0, -230, 160); g.add_color_stop_rgba(0, 1, .85, .5, .5*flamme); g.add_color_stop_rgba(1, 1, .6, .2, 0)
        c.set_source(g); c.arc(0, -230, 160, 0, 2*math.pi); c.fill()
        sw = 6*math.sin(t*9)
        c.set_source_rgba(1, .62, .18, flamme); _langue(c, 0, -170, 44, 120*flamme, sw); c.fill()
        c.set_source_rgba(1, .95, .7, flamme); _langue(c, 0, -170, 22, 70*flamme, sw*.6); c.fill()
    c.restore()

def arrosoir(c, x, y, s=1.0, t=0.0, verse=0.0, etiquette="10 L"):
    """Arrosoir en zinc (bec a gauche). verse : 0 droit -> 1 incline, filet d'eau."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-.45*verse)
    c.set_source_rgba(0, 0, 0, .4); rrect(c, -118, -146, 260, 230, 30); c.fill()
    g = cairo.LinearGradient(-130, 0, 130, 0)
    g.add_color_stop_rgba(0, .50, .55, .58, 1); g.add_color_stop_rgba(.45, .78, .82, .84, 1); g.add_color_stop_rgba(1, .42, .46, .49, 1)
    c.set_source(g); rrect(c, -130, -160, 260, 230, 30); c.fill()
    c.set_line_width(28); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(.55, .6, .63, 1)
    c.move_to(-110, 20); c.line_to(-300, -170); c.stroke()
    c.set_source_rgba(.45, .5, .53, 1); c.save(); c.translate(-305, -175); c.rotate(-.8); c.scale(1.6, 1); c.arc(0, 0, 26, 0, 2*math.pi); c.restore(); c.fill()
    c.set_line_width(20); c.set_source_rgba(.40, .45, .48, 1); c.arc(30, -170, 90, math.pi*1.05, math.pi*1.95); c.stroke()
    c.set_source_rgba(.3, .34, .37, 1); c.rectangle(-130, -60, 260, 10); c.fill()
    text(c, etiquette, 0, 20, 64, INK, fnt='Archivo Black')
    c.restore()
    if verse > .3:
        c.set_source_rgba(.75, .88, 1, .55*verse); c.set_line_width(4)
        bx, by = x - 330*s, y - 60*s
        for i in range(7):
            ox = (i - 3)*9*s
            c.move_to(bx + ox, by); c.curve_to(bx + ox - 20*s, by + 120*s, bx + ox - 30*s, by + 260*s, bx + ox - 34*s, by + 420*s); c.stroke()

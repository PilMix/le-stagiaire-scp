"""SCP-939 « Aux mille voix » / « With Many Voices » (style v2, 13/12/2026).
Dessin ORIGINAL d'apres la description ecrite de l'article (CC BY-SA 3.0, « SCP-939 » par « Adam Smascher » et
« EchoFourDelta ») : predateur d'environ 2,2 m debout, peau rouge translucide, AUCUN oeil (des taches sensibles a la
lumiere le long d'une crete dorsale epineuse), longues machoires aux dents rouges, fines et faiblement lumineuses,
quatre membres termines par trois griffes et un doigt opposable. Aucun fan art ni image de jeu reprise.
Rien de gore : on montre peu (silhouette, dents qui luisent dans le noir, griffes au bord d'une porte).
  debout(c, cx, fy, s, t, rim, bouche)   : de face, dresse (~1000 px a s = 1), fy = sol ; bouche 0 -> 1 (ouverte)
  rampe(c, cx, fy, s, t, rim, sens)      : de profil, a quatre pattes (~1000 px de long), sens = 1 (vers la droite) ou -1
  dents(c, x, y, s, t, a)                : seulement les dents qui luisent dans le noir (machoires entrouvertes)
  griffes(c, x, y, s, t, sens)           : trois griffes + le doigt oppose, accrochees au bord d'une porte
  bracelet(c, x, y, s, t, bpm, plat)     : bracelet moniteur de pouls (poignet) avec trace ECG
  moniteur(c, x, y, w, h, t, t_plat, ...) : ecran de suivi : deux traces ECG d'une collegue, qui s'aplatissent a t_plat
  dessiner(c, cx, fy, s, t)              : la creature de profil (roulette, miniatures)
"""
import math, random, cairo
from scp_lib import hexc, rrect, text, INK, YEL, RED, BLANC, GRN
from scp import v2 as SV2

PEAU, PEAU2, PEAU3, CLAIR = hexc('8e1a22'), hexc('5c0e15'), hexc('3a080d'), hexc('d0545a')
DENT = (1.0, .42, .38)
TACHE = (1.0, .86, .62)

def _k(c, mode, col, rim, a=.45):
    if mode == 'ombre': c.set_source_rgba(0, 0, 0, a)
    elif mode == 'rim': c.set_source_rgba(*rim)
    else: c.set_source_rgba(*col)

def _membre(c, pts, w0, w1):
    """Membre en segments qui s'affinent (pts : liste de points)."""
    n = len(pts) - 1
    for i in range(n):
        w = w0 + (w1 - w0)*i/max(1, n - 1)
        c.set_line_width(w); c.move_to(*pts[i]); c.line_to(*pts[i + 1]); c.stroke()
        c.arc(pts[i + 1][0], pts[i + 1][1], w*.5, 0, 2*math.pi); c.fill()

def _griffe(c, x, y, ang, l, w):
    """Griffe courbe (triangle effile)."""
    dx, dy = math.sin(ang), math.cos(ang)
    nx, ny = dy, -dx
    c.move_to(x + nx*w, y + ny*w); c.curve_to(x + dx*l*.6 + nx*w*.6, y + dy*l*.6 + ny*w*.6, x + dx*l + nx*l*.15, y + dy*l + ny*l*.15,
                                              x + dx*l + nx*l*.2, y + dy*l + ny*l*.2)
    c.curve_to(x + dx*l*.5, y + dy*l*.5, x + dx*l*.2 - nx*w, y + dy*l*.2 - ny*w, x - nx*w, y - ny*w); c.close_path(); c.fill()

def _main(c, x, y, ang, s=1.0):
    """Trois griffes longues + un doigt oppose (ang : direction de la main, 0 = vers le bas)."""
    for i, da in enumerate((-.28, 0, .28)): _griffe(c, x, y, ang + da, 120*s, 13*s)
    _griffe(c, x, y, ang - 1.2, 70*s, 11*s)

def _epines(c, pts, l, w, sens=1, t=0.0):
    """Epines le long d'une crete (pts : (x, y, angle))."""
    for i, (x, y, a) in enumerate(pts):
        ll = l*(.7 + .3*math.sin(i*2.1)) + 3*math.sin(t*3 + i)
        dx, dy = math.sin(a), -math.cos(a)
        c.move_to(x - w*dy, y + w*dx); c.line_to(x + dx*ll, y + dy*ll); c.line_to(x + w*dy, y - w*dx); c.close_path(); c.fill()

def _taches(c, pts, s, t):
    """Taches sensibles a la lumiere (pas des yeux) : petits points pales a la base des epines."""
    for i, (x, y, a) in enumerate(pts):
        lu = .55 + .45*math.sin(t*2 + i*1.3)
        c.set_source_rgba(*TACHE, .75*lu); c.arc(x, y, 7*s, 0, 2*math.pi); c.fill()

def _lueur_dents(c, x, y, r, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 1, .3, .25, .45*a); g.add_color_stop_rgba(1, 1, .2, .2, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

# --------------------------------------------------------------------------- de face, dresse
def _debout_pts(t):
    b = 6*math.sin(t*1.4)
    return dict(b=b, tete=(0, -900 + b), cou=(0, -800 + b))

def debout(c, cx, fy, s=1.0, t=0.0, rim=None, bouche=1.0, lueur=1.0):
    P = _debout_pts(t); b = P['b']
    ouv = 60*bouche
    def f(c, mode):
        k = lambda col: _k(c, mode, col, rim)
        c.save(); c.translate(cx, fy); c.scale(s, s)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        # jambes digitigrades
        k(PEAU2)
        for sd in (-1, 1):
            _membre(c, [(sd*55, -470), (sd*105, -290), (sd*72, -110), (sd*88, -14)], 46, 26)
            for i, da in enumerate((-.5, 0, .5)): _griffe(c, sd*88, -10, math.pi/2*sd*0 + da*.6 + (sd*.25), 60, 9)
        # torse long et etroit
        k(PEAU)
        c.move_to(-60, -460); c.curve_to(-100, -560, -70, -640, -125, -790 + b); c.curve_to(-60, -840 + b, 60, -840 + b, 125, -790 + b)
        c.curve_to(70, -640, 100, -560, 60, -460); c.curve_to(30, -430, -30, -430, -60, -460); c.close_path(); c.fill()
        # bras tres longs
        k(PEAU2)
        for sd in (-1, 1):
            _membre(c, [(sd*118, -785 + b), (sd*185, -620 + b*.6), (sd*165, -430)], 36, 24)
            _main(c, sd*165, -425, -sd*.12, 1.0)
        # cou + tete allongee, penchee (aucun oeil)
        k(PEAU)
        c.move_to(-34, -790 + b); c.line_to(-30, -850 + b); c.line_to(30, -850 + b); c.line_to(34, -790 + b); c.close_path(); c.fill()
        tx, ty = P['tete']
        c.move_to(tx - 70, ty + 20); c.curve_to(tx - 80, ty - 60, tx - 40, ty - 110, tx, ty - 112); c.curve_to(tx + 40, ty - 110, tx + 80, ty - 60, tx + 70, ty + 20)
        c.curve_to(tx + 60, ty + 60, tx + 40, ty + 70, tx, ty + 72); c.curve_to(tx - 40, ty + 70, tx - 60, ty + 60, tx - 70, ty + 20); c.close_path(); c.fill()
        # machoire inferieure (s'abaisse)
        k(PEAU2)
        c.move_to(tx - 56, ty + 40); c.curve_to(tx - 50, ty + 80 + ouv, tx + 50, ty + 80 + ouv, tx + 56, ty + 40)
        c.curve_to(tx + 40, ty + 100 + ouv, tx - 40, ty + 100 + ouv, tx - 56, ty + 40); c.close_path(); c.fill()
        if mode == 'normal':
            # interieur de la gueule
            c.set_source_rgba(.08, .0, .02, 1)
            c.move_to(tx - 48, ty + 44); c.curve_to(tx - 30, ty + 60, tx + 30, ty + 60, tx + 48, ty + 44)
            c.curve_to(tx + 40, ty + 75 + ouv, tx - 40, ty + 75 + ouv, tx - 48, ty + 44); c.close_path(); c.fill()
            # veines sous la peau translucide
            c.set_source_rgba(*CLAIR[:3], .35); c.set_line_width(4)
            for i in range(5):
                y0 = -760 + i*60 + b
                c.move_to(-50 + i*6, y0); c.curve_to(-20, y0 + 20, 20, y0 - 10, 50 - i*5, y0 + 18); c.stroke()
            c.move_to(tx - 30, ty - 80); c.curve_to(tx - 10, ty - 40, tx + 20, ty - 60, tx + 25, ty); c.stroke()
            # cotes en relief
            c.set_source_rgba(0, 0, 0, .22); c.set_line_width(7)
            for i in range(5):
                y0 = -740 + i*42 + b*.5
                for sd in (-1, 1): c.move_to(sd*15, y0); c.curve_to(sd*60, y0 - 6, sd*85, y0 + 10, sd*95, y0 + 30); c.stroke()
        # epines : crane, epaules
        k(PEAU3)
        cr = [(tx + i*22, ty - 108 + abs(i)*12, i*.35) for i in range(-3, 4)]
        ep = [(sd*(70 + i*22), -812 + i*6 + b, sd*(.9 + i*.18)) for sd in (-1, 1) for i in range(4)]
        _epines(c, cr, 52, 10, t=t); _epines(c, ep, 46, 9, t=t)
        c.restore()
    SV2._passes(c, f, s, rim, 'peau', fy, 1000)
    # taches pales et dents luisantes (par-dessus)
    c.save(); c.translate(cx, fy); c.scale(s, s)
    tx, ty = P['tete']
    _taches(c, [(sd*(76 + i*44), -808 + i*12 + b, 0) for sd in (-1, 1) for i in range(2)], 1, t)
    if bouche > 0:
        _lueur_dents(c, tx, ty + 60, 140, lueur)
        c.set_source_rgba(*DENT, .95*lueur)
        for i in range(7):
            x = tx - 42 + i*14
            c.move_to(x - 5, ty + 48); c.line_to(x, ty + 48 + 26 + 10*(i % 2)); c.line_to(x + 5, ty + 48); c.close_path(); c.fill()
            c.move_to(x - 5, ty + 70 + ouv); c.line_to(x + 2, ty + 70 + ouv - 22 - 8*(i % 2)); c.line_to(x + 6, ty + 70 + ouv); c.close_path(); c.fill()
    c.restore()

# --------------------------------------------------------------------------- de profil, a quatre pattes
def rampe(c, cx, fy, s=1.0, t=0.0, rim=None, sens=1, bouche=.8, lueur=1.0, pas=0.0):
    w_ = math.sin(t*6)*18*pas
    def f(c, mode):
        k = lambda col: _k(c, mode, col, rim)
        c.save(); c.translate(cx, fy); c.scale(s*sens, s)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        # pattes du fond
        k(PEAU3)
        _membre(c, [(-250, -380), (-330, -230), (-280, -90), (-300 - w_, -10)], 40, 22)
        _membre(c, [(140, -470), (190, -300), (170, -120), (200 + w_, -10)], 34, 22)
        for x in (-300 - w_, 200 + w_): _main(c, x, -14, 1.35, .6)
        # corps voute
        k(PEAU)
        c.move_to(-360, -360); c.curve_to(-360, -470, -200, -560, -40, -560); c.curve_to(80, -560, 180, -560, 240, -500)
        c.curve_to(250, -440, 200, -380, 120, -370); c.curve_to(0, -340, -150, -300, -280, -300); c.curve_to(-340, -300, -360, -320, -360, -360)
        c.close_path(); c.fill()
        # cou + tete longue (aucun oeil)
        c.move_to(200, -520); c.curve_to(260, -560, 320, -560, 360, -545); c.line_to(560, -490); c.curve_to(575, -480, 570, -462, 552, -460)
        c.line_to(360, -455); c.curve_to(300, -430, 250, -420, 210, -430); c.close_path(); c.fill()
        # machoire inferieure ouverte
        k(PEAU2)
        a = .22*bouche
        c.save(); c.translate(365, -458); c.rotate(a)
        c.move_to(0, 0); c.line_to(180, -2); c.curve_to(192, 4, 188, 18, 176, 20); c.line_to(10, 40); c.close_path(); c.fill()
        c.restore()
        # pattes avant (premier plan)
        k(PEAU2)
        _membre(c, [(-200, -360), (-250, -220), (-190, -90), (-210 + w_, -10)], 46, 26)
        _membre(c, [(100, -440), (150, -290), (110, -120), (140 - w_, -10)], 38, 24)
        for x in (-210 + w_, 140 - w_): _main(c, x, -14, 1.35, .7)
        if mode == 'normal':
            c.set_source_rgba(*CLAIR[:3], .35); c.set_line_width(4)
            for i in range(6):
                x0 = -300 + i*90
                c.move_to(x0, -520 + abs(i - 3)*10); c.curve_to(x0 + 30, -470, x0 - 10, -420, x0 + 20, -360); c.stroke()
            c.set_source_rgba(0, 0, 0, .22); c.set_line_width(8)
            for i in range(5):
                x0 = -120 + i*50; c.move_to(x0, -540); c.curve_to(x0 + 20, -480, x0 + 10, -420, x0 + 26, -380); c.stroke()
        # crete d'epines le long du dos et de la tete
        k(PEAU3)
        cr = []
        for i in range(11):
            u = i/13; x = -340 + 690*u
            y = -560 + 110*(2*u - 1)**2 - (10 if u > .8 else 0)
            if u > .82: y = -548 + (x - 330)*.25
            cr.append((x, y, -.25 + .5*u))
        _epines(c, cr, 58, 11, t=t)
        c.restore()
    SV2._passes(c, f, s, rim, 'peau', fy, 600)
    c.save(); c.translate(cx, fy); c.scale(s*sens, s)
    _taches(c, [(-340 + 690*i/12, -560 + 110*(2*i/12 - 1)**2 + 6, 0) for i in range(1, 10, 2)], 1, t)
    if bouche > 0:
        _lueur_dents(c, 460, -455, 150, lueur)
        c.set_source_rgba(*DENT, .95*lueur)
        for i in range(9):
            x = 380 + i*19
            c.move_to(x - 5, -462); c.line_to(x + 2, -462 + 30 + 12*(i % 2)); c.line_to(x + 6, -462); c.close_path(); c.fill()
        c.save(); c.translate(365, -458); c.rotate(.22*bouche)
        for i in range(8):
            x = 20 + i*19
            c.move_to(x - 5, 22 - i*2); c.line_to(x, -8 - 10*(i % 2) - i*2); c.line_to(x + 6, 20 - i*2); c.close_path(); c.fill()
        c.restore()
    c.restore()

def dessiner(c, cx, fy, s=1.0, t=0.0):
    rampe(c, cx, fy, s*.62, t, sens=1, bouche=.8)

# --------------------------------------------------------------------------- details
def dents(c, x, y, s=1.0, t=0.0, a=1.0, ouv=1.0):
    """Seulement les dents rouges qui luisent dans le noir (machoires vues de face, entrouvertes)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    _lueur_dents(c, 0, 0, 260, a)
    c.set_source_rgba(*DENT, .95*a)
    o = 40*ouv
    for i in range(11):
        u = (i - 5)/5; xx = u*150; yy = 20*u*u
        h = 60 + 30*(i % 2) - 20*abs(u)
        c.move_to(xx - 8, yy - o); c.line_to(xx, yy - o + h); c.line_to(xx + 8, yy - o); c.close_path(); c.fill()
        c.move_to(xx - 7, yy + o); c.line_to(xx + 2, yy + o - h*.8); c.line_to(xx + 8, yy + o); c.close_path(); c.fill()
    c.restore()

def griffes(c, x, y, s=1.0, t=0.0, sens=1):
    """Trois griffes + doigt oppose, accrochees au bord d'une porte (x, y = bord)."""
    def f(c, mode):
        _k(c, mode, PEAU2, None)
        c.save(); c.translate(x, y); c.scale(s*sens, s)
        for i in range(3):
            yy = -60 + i*60 + 4*math.sin(t*2 + i)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(26); c.move_to(-60, yy); c.line_to(10, yy); c.stroke()
            _griffe(c, 10, yy, 1.9, 90, 12)
        c.set_line_width(24); c.move_to(-60, 110); c.line_to(0, 140); c.stroke(); _griffe(c, 0, 140, 1.2, 60, 10)
        c.restore()
    SV2._passes(c, f, s, None, 'peau', None)

def _ecg(c, x, y, w, h, t, plat=0.0, vitesse=1.0, coul=GRN):
    """Trace ECG qui defile (plat : 0 = battements, 1 = ligne plate)."""
    c.set_source_rgba(*coul); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND)
    n = 80
    for i in range(n + 1):
        u = i/n; ph = (u*3 - t*vitesse) % 1.0
        v = 0
        if plat < 1:
            if .40 < ph < .44: v = -.25
            elif .46 < ph < .48: v = .9
            elif .48 < ph < .50: v = -.5
            elif .56 < ph < .62: v = .2
            v *= (1 - plat)
        px, py = x + u*w, y - v*h/2
        (c.move_to if i == 0 else c.line_to)(px, py)
    c.stroke()

def bracelet(c, x, y, s=1.0, t=0.0, bpm=92, plat=0.0):
    """Bracelet moniteur de pouls (etanche) sur un poignet, petit ecran ECG + chiffre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, .45); rrect(c, -150, -70, 320, 160, 30); c.fill()
    c.set_source_rgba(*hexc('2a2f38')); rrect(c, -160, -80, 320, 160, 30); c.fill()
    c.set_source_rgba(*hexc('0a1410')); rrect(c, -130, -55, 260, 110, 14); c.fill()
    _ecg(c, -120, 5, 150, 70, t, plat, 1.0, GRN if plat < 1 else RED)
    text(c, str(int(bpm)) if plat < 1 else "0", 85, 22, 46, GRN if plat < 1 else RED, fnt='DejaVu Sans Mono', bold=True)
    c.restore()

def moniteur(c, x, y, w, h, t, t_plat, nom="L. 2", titre="PULS"):
    """Ecran de suivi : deux traces ECG (deux bracelets) ; a t_plat elles s'aplatissent et passent au rouge."""
    p = 0 if t < t_plat else min(1, (t - t_plat)/.25)
    c.set_source_rgba(0, 0, 0, .5); rrect(c, x + 14, y + 18, w, h, 18); c.fill()
    c.set_source_rgba(*hexc('2b313b')); rrect(c, x, y, w, h, 18); c.fill()
    c.set_source_rgba(*hexc('07100c')); rrect(c, x + 24, y + 24, w - 48, h - 48, 10); c.fill()
    text(c, f"{titre} · {nom}", x + 50, y + 80, 40, BLANC, fnt='DejaVu Sans Mono', bold=True, align='l')
    for i in range(2):
        yy = y + 190 + i*(h - 260)/2
        coul = RED if p >= 1 else GRN
        _ecg(c, x + 50, yy, w - 260, 120, t + i*.37, p, 1.1, coul)
        v = 0 if p >= 1 else int(96 + 6*math.sin(t*3 + i))
        text(c, str(v), x + w - 110, yy + 22, 70, coul, fnt='DejaVu Sans Mono', bold=True)
    if p >= 1 and int(t*4) % 2 == 0:
        c.set_source_rgba(*RED); c.set_line_width(10); rrect(c, x + 6, y + 6, w - 12, h - 12, 16); c.stroke()

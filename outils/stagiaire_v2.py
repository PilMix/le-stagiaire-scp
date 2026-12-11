"""Stagiaire v2 (style du 11/12/2026) : en pied, articule, poses, expressions (teinte violette de peur, sueur sur les tempes),
contre-jour. Garde l identite v1 : cheveux en bataille + epi, lunettes rondes, blouse trop grande, badge NIV. 0, gobelet."""
import math, cairo
from scp_lib import hexc, text, rrect, INK, YEL, RED, SKIN, HAIR, COAT, COATSH

PANT, SHOE, SHIRT = hexc('2a3140'), hexc('15181f'), hexc('2b5d63')

# poses : angles en radians depuis la verticale (vers le bas), + = vers la droite de l'ecran
POSES = {
    # bras : (angle haut du bras, angle avant-bras) ABSOLUS ; bg = bras cote gauche ecran (arriere), bd = droite ecran (avant)
    'neutre':  dict(torse=0.0, tete=0.0, bas=0, bg=(-0.12, -0.02), bd=(0.18, -2.3), jg=(0.13, -0.13), jd=(-0.13, 0.13), gob=True),
    'terreur': dict(torse=-0.08, tete=-0.10, bas=10, bg=(-2.45, -2.95), bd=(2.45, 2.95), jg=(0.25, -0.15), jd=(-0.15, 0.2), gob=False),
    'recule':  dict(torse=-0.20, tete=-0.16, bas=30, bg=(-0.5, -1.6), bd=(1.2, 2.3), jg=(0.45, 0.10), jd=(-0.30, 0.25), gob=False),
    'court':   dict(torse=0.25, tete=0.12, bas=25, bg=(1.0, 2.2), bd=(-0.8, 0.4), jg=(-0.85, 0.35), jd=(0.75, 1.55), gob=False),
    'cache':   dict(torse=0.30, tete=0.25, bas=170, bg=(0.4, 1.7), bd=(-0.3, -1.5), jg=(-1.2, 0.9), jd=(1.0, -0.6), gob=False),
    'chut':       dict(torse=0.0, tete=0.06, bas=0, bg=(-0.15, -0.05), bd=(2.95, -1.18), jg=(0.10, -0.10), jd=(-0.10, 0.10), gob=False),
    'mains_tete': dict(torse=-0.04, tete=0.0, bas=8, bg=(-2.8, -3.55), bd=(2.8, 3.55), jg=(0.22, -0.12), jd=(-0.22, 0.12), gob=False),
    'pointe':     dict(torse=0.06, tete=0.10, bas=0, bg=(-0.3, -0.6), bd=(1.62, 1.55), jg=(0.18, -0.10), jd=(-0.10, 0.10), gob=False),
    'fige':       dict(torse=0.0, tete=0.0, bas=0, bg=(-0.28, -0.22), bd=(0.28, 0.22), jg=(0.05, -0.05), jd=(-0.05, 0.05), gob=False),
    'regarde':    dict(torse=-0.10, tete=-0.30, bas=12, bg=(-0.2, -0.6), bd=(-0.5, -1.4), jg=(0.30, -0.05), jd=(-0.12, 0.18), gob=True),
    'soulage': dict(torse=0.03, tete=0.08, bas=5, bg=(-0.1, 0.0), bd=(0.1, -2.5), jg=(0.13, -0.13), jd=(-0.13, 0.13), gob=True),
}

def _pt(x, y, a, l): return x + l*math.sin(a), y + l*math.cos(a)

def dessiner(c, x, y, s=1.0, pose='neutre', expr='neutre', regard=(0, 0), t=0.0, rim=None, sueur=False, tremble=0.0,
             lampe=False):
    """(x, y) = sol entre les pieds ; s = 1 : ~760 px de haut. rim : couleur du contre-jour (bord lumineux) ou None.
    expr : neutre, peur, terreur, nerveux, soulage, choc. lampe : tient une lampe torche (main droite ecran)."""
    P = POSES[pose]
    tr = math.sin(t*47)*6*tremble
    def corps(c, mode, a):
        def k(col):
            if mode == 'ombre': c.set_source_rgba(0, 0, 0, a)
            elif mode == 'rim': c.set_source_rgba(*rim)
            else: c.set_source_rgba(*col)
        c.save(); c.translate(x + tr, y); c.scale(s, s)
        hip = (0, -300 + P['bas'])
        # jambes (pantalon + chaussure)
        for (a1, a2), dx in ((P['jg'], -50), (P['jd'], 50)):      # deux hanches ecartees : les jambes ne se confondent jamais
            hx = (hip[0] + dx, hip[1])
            kx, ky = _pt(*hx, a1, 150); fx, fy = _pt(kx, ky, a1 + a2, 145)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(58); k(PANT)
            c.move_to(*hx); c.line_to(kx, ky); c.line_to(fx, fy); c.stroke()
            k(SHOE); c.save(); c.translate(fx, fy); c.rotate(a1 + a2); rrect(c, -34, -10, 96, 44, 18); c.fill(); c.restore()
        # torse : pivot aux hanches
        c.save(); c.translate(*hip); c.rotate(P['torse'])
        sh = (0, -230)
        # bras arriere (gauche ecran) dessine avant la blouse
        def bras(a1, a2, avant):
            ex, ey = (-118 if not avant else 118), sh[1] + 20
            ax, ay = _pt(ex, ey, a1, 140); hx, hy = _pt(ax, ay, a2, 130)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
            if mode == 'normal':
                c.set_line_width(80); c.set_source_rgba(*hexc('9ea3a6'))
                c.move_to(ex, ey); c.line_to(ax, ay); c.line_to(hx, hy); c.stroke()
            c.set_line_width(66); k(COAT)
            c.move_to(ex, ey); c.line_to(ax, ay); c.line_to(hx, hy); c.stroke()
            k(SKIN); c.arc(hx, hy, 33, 0, 2*math.pi); c.fill()
            if avant and pose in ('pointe', 'chut'):
                c.set_line_width(16); fx, fy = _pt(hx, hy, a2, 52); c.move_to(hx, hy); c.line_to(fx, fy); c.stroke()
            return hx, hy
        hb = bras(*P['bg'], False)
        # blouse trop grande : trapeze jusqu'aux genoux
        k(COAT); c.move_to(-130, sh[1] - 10); c.curve_to(-170, -120, -175, 20, -168, 120)
        c.line_to(168, 120); c.curve_to(175, 20, 170, -120, 130, sh[1] - 10); c.close_path(); c.fill()
        if mode == 'normal':
            c.set_source_rgba(*SHIRT); c.move_to(-60, sh[1] - 12); c.line_to(0, sh[1] + 120); c.line_to(60, sh[1] - 12); c.close_path(); c.fill()
            c.set_source_rgba(*COATSH); c.set_line_width(7)
            c.move_to(-60, sh[1] - 12); c.line_to(-8, 110); c.stroke(); c.move_to(60, sh[1] - 12); c.line_to(8, 110); c.stroke()
            c.set_source_rgba(*RED); c.set_line_width(8)          # cordon du badge
            c.move_to(-42, sh[1] - 8); c.line_to(-6, -40); c.stroke(); c.move_to(42, sh[1] - 8); c.line_to(6, -40); c.stroke()
            c.save(); c.translate(0, -10); c.rotate(math.sin(t*3)*0.06 + (math.sin(t*40)*0.08*tremble))
            c.set_source_rgba(0, 0, 0, .3); rrect(c, -66, -36, 140, 88, 10); c.fill()
            c.set_source_rgba(*YEL); rrect(c, -70, -42, 140, 88, 10); c.fill()
            c.set_source_rgba(*hexc('d9d2bd')); c.rectangle(-60, -32, 36, 44); c.fill()
            text(c, "STAGIAIRE", 18, -2, 20, INK, fnt='Archivo Black'); text(c, "NIV. 0", 18, 26, 18, INK, fnt='DejaVu Sans Mono', bold=True)
            c.restore()
            c.set_source_rgba(*COATSH); c.rectangle(80, 0, 52, 8); c.fill()     # poche
            text(c, "✎", 106, -6, 30, hexc('2a2a8a'))
        # cou + tete
        k(hexc('d9a882') if mode == 'normal' else SKIN); c.rectangle(-30, sh[1] - 60, 60, 60); c.fill()
        c.save(); c.translate(0, sh[1] - 150); c.rotate(P['tete'] + (math.sin(t*41)*0.03*tremble))
        tete(c, mode, k, expr, regard, t, sueur)
        c.restore()
        hd = bras(*P['bd'], True)
        # gobelet / lampe dans la main avant
        if P['gob'] and mode != 'rim':
            c.save(); c.translate(hd[0], hd[1] - 30)
            k(hexc('fbfbf7')); c.move_to(-36, -52); c.line_to(36, -52); c.line_to(28, 52); c.line_to(-28, 52); c.close_path(); c.fill()
            if mode == 'normal':
                c.set_source_rgba(*hexc('7a4a2a')); c.rectangle(-33, -12, 66, 28); c.fill()
                c.set_source_rgba(1, 1, 1, .5); c.set_line_width(5)
                for i in (-12, 10):
                    c.move_to(i, -64); c.curve_to(i + 14, -84, i - 14, -98, i + 4, -120); c.stroke()
            c.restore()
        if lampe and mode != 'rim':
            c.save(); c.translate(hd[0], hd[1]); c.rotate(-1.2)
            k(hexc('30343c')); rrect(c, -18, -20, 120, 40, 8); c.fill(); rrect(c, 90, -30, 36, 60, 6); c.fill()
            c.restore()
        c.restore()
        c.restore()
    c.save(); c.translate(9*s, 12*s); corps(c, 'ombre', 0.42); c.restore()
    if rim:
        c.save(); c.translate(-7*s, -5*s); corps(c, 'rim', 1); c.restore()
    corps(c, 'normal', 1)

def tete(c, mode, k, expr, regard, t, sueur=False):
    """Tete de rayon 120, centre (0, 0). Meme design que v1, expressions plus fortes."""
    k(SKIN); c.arc(0, 0, 120, 0, 2*math.pi); c.fill()
    for sx in (-1, 1): c.arc(sx*118, 14, 22, 0, 2*math.pi); c.fill()
    peur = dict(peur=.7, terreur=1.0, choc=.85, nerveux=.25).get(expr, 0)
    if peur and mode == 'normal':   # voile violet sur le haut du visage + traits verticaux sous la frange (code manga de la peur)
        c.save(); c.arc(0, 0, 120, 0, 2*math.pi); c.clip()
        g = cairo.LinearGradient(0, -50, 0, 40)
        g.add_color_stop_rgba(0, .42, .20, .62, .75*peur); g.add_color_stop_rgba(1, .42, .20, .62, 0)
        c.set_source(g); c.paint()
        c.set_source_rgba(.33, .14, .50, .85*peur); c.set_line_width(5)
        for i, xx in enumerate((-60, -40, -20, 0, 20, 40, 60)):
            l = 26 + (i % 2)*14; c.move_to(xx, -60 + abs(xx)*.1); c.line_to(xx, -60 + abs(xx)*.1 + l + 14); c.stroke()
        c.restore()
    # cheveux en bataille + epi
    k(HAIR); c.move_to(-124, -4); c.curve_to(-140, -178, 140, -178, 124, -4)
    for p in [(108, -44), (92, -24), (74, -60), (50, -36), (24, -68), (0, -42), (-26, -72), (-52, -44), (-80, -70), (-100, -36)]: c.line_to(*p)
    c.close_path(); c.fill()
    c.move_to(10, -124); c.curve_to(4, -182, 42, -194, 48, -166); c.curve_to(36, -168, 30, -156, 30, -124); c.close_path(); c.fill()
    if mode != 'normal': return
    E = dict(neutre=(1.0, 0.0, 'ligne'), peur=(0.7, 0.6, 'zigzag'), terreur=(0.42, 1.0, 'cri'), nerveux=(0.85, 0.45, 'sourire'),
             soulage=(1.0, -0.3, 'souffle'), choc=(0.35, 0.9, 'o'))[expr]
    pup, inq, bouche = E
    ex, ey = regard
    blanc = 40 if expr in ('terreur', 'choc') else 34
    for sx in (-46, 46):
        c.save(); c.translate(sx, 8)
        c.arc(0, 0, blanc, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.arc(ex*13, ey*12, 15*pup, 0, 2*math.pi); c.set_source_rgba(.05, .05, .07, 1); c.fill()
        c.arc(ex*13 - 4, ey*12 - 5, 4.5*max(pup, .6), 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.restore()
    c.save(); c.rotate(0.04); c.set_source_rgba(.12, .12, .14, 1); c.set_line_width(6)
    for sx in (-48, 48): c.arc(sx, 8, 46, 0, 2*math.pi); c.stroke()
    c.move_to(-6, 2); c.curve_to(-2, -6, 2, -6, 6, 2); c.stroke(); c.restore()
    # sourcils : inq 1 = releves au centre (peur), -0.3 = detendus
    c.set_source_rgba(*HAIR); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (-1, 1):
        c.move_to(sx*78, -40 + 6*inq); c.line_to(sx*24, -46 - 16*inq); c.stroke()
    peur = dict(peur=.7, terreur=1.0, choc=.85, nerveux=.25).get(expr, 0)
    if peur < .6:
        c.set_source_rgba(1, .45, .45, .18)
        for sx in (-78, 78): c.arc(sx, 60, 20, 0, 2*math.pi); c.fill()
    c.set_source_rgba(.25, .08, .08, 1); c.set_line_width(6)
    if bouche == 'cri':
        c.save(); c.translate(0, 78); c.scale(1, 1.5); c.arc(0, 0, 24, 0, 2*math.pi); c.restore(); c.fill()
        c.set_source_rgba(1, 1, 1, 1); c.rectangle(-16, 48, 32, 8); c.fill()
    elif bouche == 'o':
        c.save(); c.translate(0, 80); c.scale(1, 1.3); c.arc(0, 0, 14, 0, 2*math.pi); c.restore(); c.fill()
    elif bouche == 'zigzag':
        c.move_to(-30, 76)
        for i in range(1, 7): c.line_to(-30 + i*10, 76 + (5 if i % 2 else -5))
        c.stroke()
    elif bouche == 'sourire':
        c.move_to(-34, 70); c.curve_to(-14, 88, 0, 66, 10, 80); c.curve_to(18, 90, 28, 78, 34, 70); c.stroke()
    elif bouche == 'souffle':
        c.move_to(-30, 70); c.curve_to(-10, 92, 10, 92, 30, 70); c.stroke()
    else:
        c.move_to(-20, 74); c.curve_to(-6, 80, 6, 80, 20, 74); c.stroke()
    if sueur:   # gouttes qui suivent la tete : une sur la tempe droite qui coule, une plus petite qui tombe du front a gauche
        for (gx, gy, r, v) in ((104, -30, 1.0, 0), (-106, -14, .75, 1)):
            yy = gy + ((t*50 + v*20) % 36)
            rr = 15*r
            c.move_to(gx, yy - rr*1.9); c.curve_to(gx + rr, yy - rr*.2, gx + rr, yy + rr, gx, yy + rr)
            c.curve_to(gx - rr, yy + rr, gx - rr, yy - rr*.2, gx, yy - rr*1.9)
            c.set_source_rgba(.62, .85, 1, .95); c.fill_preserve(); c.set_source_rgba(.25, .45, .7, .9); c.set_line_width(3); c.stroke()
            c.set_source_rgba(1, 1, 1, .9); c.arc(gx - rr*.3, yy - rr*.1, rr*.22, 0, 2*math.pi); c.fill()

"""SCP-106 « Le Vieil Homme » / « The Old Man », dessine d'apres la description ecrite de l'article : humanoide age,
d'aspect tres use (peau sombre et ridee, voute), qui corrode ce qu'il touche (taches noires, rouille) et traverse la
matiere solide. Rendu volontairement sobre et non gore : silhouette voutee gris-noir, deux petits yeux pales, flaque
noire a ses pieds. Aucune image existante n'est reprise (ni fan art, ni jeu).
Source : https://scp-wiki.wikidot.com/scp-106 (« Dr Gears », CC BY-SA 3.0)."""
import math, random, cairo
from scp_lib import hexc, shadowed, fillc, clamp

PEAU, PEAU2, NOIR = hexc('3b3833'), hexc('2a2723'), (0.03, 0.025, 0.02, 1)

def tache(c, x, y, r, a=1.0, graine=1, coulure=0.0):
    """Tache noire visqueuse (corrosion) : bord irregulier, halo rouille, coulures vers le bas (coulure 0 -> 1)."""
    rnd = random.Random(graine)
    pts = [(r*(0.75 + 0.35*rnd.random()), k*2*math.pi/24) for k in range(24)]
    def forme(rr):
        for i, (d, ang) in enumerate(pts):
            px, py = x + rr*d/r*math.cos(ang), y + rr*d/r*math.sin(ang)
            (c.move_to if i == 0 else c.line_to)(px, py)
        c.close_path()
    forme(r*1.35); c.set_source_rgba(0.45, 0.2, 0.06, 0.45*a); c.fill()       # halo de rouille
    forme(r); c.set_source_rgba(0.03, 0.025, 0.02, 0.95*a); c.fill()
    if coulure > 0:
        for k in range(3):
            dx = (k - 1)*r*0.45 + rnd.uniform(-8, 8); L = r*(0.8 + rnd.random())*coulure
            c.set_source_rgba(0.03, 0.025, 0.02, 0.95*a); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_line_width(max(4, r*0.16)); c.move_to(x + dx, y); c.line_to(x + dx, y + r*0.6 + L); c.stroke()
            c.arc(x + dx, y + r*0.6 + L, max(4, r*0.12), 0, 2*math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.10*a); c.arc(x - r*0.3, y - r*0.3, r*0.15, 0, 2*math.pi); c.fill()   # reflet humide

def yeux(c, x, y, s=1.0, ouverture=1.0, lueur=0.0, ecart=34):
    """Deux petits yeux pales dans le noir (ouverture 0 = fentes)."""
    for sx in (-1, 1):
        cx = x + sx*ecart*s
        if lueur > 0:
            g = cairo.RadialGradient(cx, y, 2, cx, y, 60*s)
            g.add_color_stop_rgba(0, 0.95, 0.9, 0.7, 0.45*lueur); g.add_color_stop_rgba(1, 0.95, 0.9, 0.7, 0)
            c.set_source(g); c.arc(cx, y, 60*s, 0, 2*math.pi); c.fill()
        c.save(); c.translate(cx, y); c.scale(1, max(0.08, 0.55*ouverture))
        c.arc(0, 0, 13*s, 0, 2*math.pi); c.restore(); c.set_source_rgba(0.93, 0.9, 0.78, 1); c.fill()
        c.arc(cx, y, 3.5*s, 0, 2*math.pi); c.set_source_rgba(0.05, 0.04, 0.03, 1); c.fill()

def dessiner(c, cx, fy, s=1.0, t=0.0, ouverture=1.0, enfonce=0.0, flaque=True, sourire=0.0):
    """Pieds au sol en (cx, fy) ; s = echelle (1 = ~700 px de haut). enfonce 0 -> 1 : il s'enfonce dans le sol."""
    if flaque:
        c.save(); c.translate(cx, fy); c.scale(1, 0.22)
        tache(c, 0, 0, 230*s, 1.0, graine=7); c.restore()
    c.save()
    if enfonce > 0:                        # tout ce qui est sous le sol disparait
        c.rectangle(cx - 600*s, fy - 2000*s, 1200*s, 2000*s); c.clip()
    def corps(c, sh, a):
        c.save(); c.translate(cx, fy + 700*s*clamp(enfonce)); c.scale(s, s)
        k = lambda co: fillc(c, sh, co, a)
        resp = 0.0 if ouverture < 0.2 else 3*math.sin(t*2)
        for side in (-1, 1):            # jambes maigres, genoux plies
            c.move_to(side*20, -330); c.line_to(side*58, -170); c.line_to(side*40, -6)
            c.line_to(side*78, 0); c.line_to(side*74, 10); c.line_to(side*18, 10)
            c.line_to(side*24, -170); c.line_to(side*2, -320); c.close_path(); k(PEAU); c.fill()
        # torse voute vers l'avant (vetement en lambeaux sombre)
        c.move_to(-62, -330); c.curve_to(-80, -420, -70, -520, -30, -585 + resp)
        c.line_to(70, -560 + resp); c.curve_to(90, -470, 74, -390, 62, -330)
        c.line_to(40, -300); c.line_to(18, -325); c.line_to(-6, -296); c.line_to(-30, -322); c.line_to(-48, -298); c.close_path()
        k(PEAU2); c.fill()
        for side in (-1, 1):            # bras longs qui pendent, doigts longs
            c.move_to(side*58, -560); c.curve_to(side*110, -470, side*112, -360, side*104, -250)
            c.line_to(side*84, -252); c.curve_to(side*90, -360, side*80, -460, side*36, -540); c.close_path(); k(PEAU); c.fill()
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(9)
            for i in range(4):
                c.move_to(side*(86 + i*6), -252); c.line_to(side*(80 + i*9), -195 + abs(i - 1.5)*8); k(PEAU); c.stroke()
        # tete chauve penchee en avant, ridee
        c.save(); c.translate(30, -625 + resp); c.rotate(0.25); c.scale(1, 1.18)
        c.arc(0, 0, 58, 0, 2*math.pi); c.restore(); k(PEAU); c.fill()
        c.restore()
    shadowed(c, corps, 10, 12, 0.5)
    c.save(); c.translate(cx, fy + 700*s*clamp(enfonce)); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(3)          # rides du front
    for i in range(3):
        y = -668 + i*12; c.move_to(4, y); c.curve_to(24, y - 6, 44, y - 4, 62, y + 4); c.stroke()
    for (x, y, r) in ((-30, -460, 22), (40, -400, 16), (-50, -220, 14), (70, -300, 12), (20, -620, 10)):   # taches sombres
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(0.02, 0.02, 0.015, 0.7); c.fill()
    yeux(c, 34, -632, 0.9, ouverture, lueur=0.6*ouverture, ecart=26)
    if sourire > 0:                     # sourire fin, sans dents visibles
        c.set_source_rgba(0.02, 0.02, 0.015, 1); c.set_line_width(5)
        c.move_to(10, -592); c.curve_to(30, -585 + 10*sourire, 50, -585 + 10*sourire, 66, -596); c.stroke()
    c.restore()
    c.restore()

def emerge(c, x, y, s=1.0, u=1.0, t=0.0):
    """Sortie d'une flaque noire : le haut du crane et les yeux remontent (u 0 -> 1). Rien d'autre."""
    c.save(); c.translate(x, y); c.scale(1, 0.3); tache(c, 0, 0, 260*s, 1.0, graine=3); c.restore()
    if u <= 0: return
    c.save(); c.rectangle(x - 400*s, y - 600*s, 800*s, 600*s); c.clip()
    h = 120*s*clamp(u)
    c.save(); c.translate(x, y + 70*s - h); c.scale(1, 0.95)
    c.arc(0, 0, 80*s, math.pi, 2*math.pi); c.line_to(80*s, 90*s); c.line_to(-80*s, 90*s); c.close_path()
    c.set_source_rgba(*PEAU2); c.fill(); c.restore()
    yeux(c, x, y + 70*s - h + 12*s, s*1.1, ouverture=clamp(u*1.5 - 0.3), lueur=0.8, ecart=30)
    c.restore()

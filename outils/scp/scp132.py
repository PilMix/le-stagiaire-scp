"""SCP-132 « Le Desert brise » / « The Broken Desert », dessine d'apres la description ecrite de l'article : une serie de
tetraedres de verre (arete 10,3 cm) qui semblent chacun contenir un morceau de vrai desert (sable, parfois un scorpion) ; les
morceaux qui se suivent forment un seul desert continu, et certains montrent le sol de Mars.
Aucune image existante n'est reprise. Source : https://scp-wiki.wikidot.com/scp-132 (CC BY-SA 3.0, auteur Robert Sandler)."""
import math, random, cairo
from scp_lib import hexc, clamp

def _grad(c, y0, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for p, h in stops: g.add_color_stop_rgba(p, *hexc(h))
    c.set_source(g)

def _dune(c, y, amp, per, ph, stops, bas=1700):
    c.move_to(-1100, bas)
    for x in range(-1100, 2101, 25):
        c.line_to(x, y + amp*math.sin(x/per + ph) + amp*0.4*math.sin(x/per*2.3 + ph*1.7))
    c.line_to(2100, bas); c.close_path(); _grad(c, y - amp, y + amp + 260, stops); c.fill()

def paysage(c, t, mars=False):
    """Desert vu dans un carre 0..1000 x 0..1000 (horizon a y = 500), deborde largement a gauche, a droite et en bas."""
    if mars: _grad(c, -600, 540, [(0, '1c0f14'), (0.45, '5e3226'), (0.85, 'b9744a'), (1, 'd9a071')])
    else: _grad(c, -600, 540, [(0, '2f6fb5'), (0.5, '5fa4d8'), (0.85, 'bfdcec'), (1, 'f6e3bd')])
    c.rectangle(-1100, -1200, 3200, 1800); c.fill()
    if mars:
        r = random.Random(8)
        for _ in range(70):                                   # etoiles
            x, y = r.uniform(-900, 1900), r.uniform(-900, 150)
            c.set_source_rgba(1, 0.95, 0.9, r.uniform(0.3, 0.9)); c.arc(x, y, r.uniform(1.5, 4), 0, 2*math.pi); c.fill()
        for x, y, rr in ((290, 90, 34), (690, -20, 18)):      # les deux lunes de Mars
            c.set_source_rgba(*hexc('e8d8c8')); c.arc(x, y, rr, 0, 2*math.pi); c.fill()
            c.set_source_rgba(*hexc('b9a594')); c.arc(x + rr*.3, y + rr*.2, rr*.28, 0, 2*math.pi); c.fill()
            c.arc(x - rr*.35, y - rr*.3, rr*.18, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*hexc('7d3a2a'))                    # mesas a l'horizon
        for x, w, h in ((-500, 260, 120), (60, 170, 70), (800, 260, 130), (1400, 300, 90)):
            c.move_to(x, 520); c.line_to(x + 40, 500 - h); c.line_to(x + w - 40, 500 - h); c.line_to(x + w, 520); c.close_path(); c.fill()
        _dune(c, 500, 12, 260, 0.6, [(0, 'a94a30'), (1, '8a3522')])
        _dune(c, 590, 26, 210, 2.0, [(0, 'c25a38'), (1, '93391f')])
        _dune(c, 720, 22, 300, 4.1, [(0, 'cf6a42'), (1, '8c3620')])
        r = random.Random(5)
        for _ in range(26):                                   # cailloux
            y = r.uniform(560, 1300); x = r.uniform(-900, 1900); s = (y - 480)/520*26
            if abs(x - 500) < 190: continue
            c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.translate(x + 5, y + s*.5); c.scale(1.2, .35); c.arc(0, 0, s, 0, 2*math.pi); c.restore(); c.fill()
            c.set_source_rgba(*hexc('6e2c1e')); c.move_to(x - s, y + s*.5); c.line_to(x - s*.6, y - s*.5); c.line_to(x + s*.3, y - s*.7); c.line_to(x + s, y + s*.5); c.close_path(); c.fill()
    else:
        g = cairo.RadialGradient(700, 150, 10, 700, 150, 420); g.add_color_stop_rgba(0, 1, .97, .8, 1); g.add_color_stop_rgba(.16, 1, .95, .7, .95)
        g.add_color_stop_rgba(.2, 1, .9, .6, .35); g.add_color_stop_rgba(1, 1, .9, .6, 0); c.set_source(g); c.rectangle(-1100, -1200, 3200, 1800); c.fill()
        _dune(c, 500, 22, 190, 0.3, [(0, 'e8b878'), (1, 'd39a58')])
        _dune(c, 570, 44, 260, 2.2, [(0, 'f0c07a'), (1, 'c98a45')])
        _dune(c, 700, 38, 330, 4.4, [(0, 'f3c987'), (1, 'b97b3a')])
    c.set_line_width(4)                                       # rides du sable
    for j in range(13):
        y = 740 + j*42
        c.set_source_rgba(*(hexc('5c2012', .28) if mars else hexc('8a5a24', .28)))
        for x in range(-1100, 2101, 30):
            yy = y + 9*math.sin(x/70 + j*1.3) + 5*math.sin(x/31 + j)
            c.move_to(x, yy) if x == -1100 else c.line_to(x, yy)
        c.stroke()
    r = random.Random(3)                                      # grains portes par un vent leger
    for k in range(40):
        x = (r.uniform(0, 3000) + t*r.uniform(60, 160)) % 3000 - 1000; y = r.uniform(440, 1100)
        c.set_source_rgba(*(hexc('ffb08a', .5) if mars else hexc('fff0c8', .6))); c.rectangle(x, y, r.uniform(8, 26), 3); c.fill()

def scorpion(c, x, y, s, t, sens=1):
    """Petit scorpion (silhouette papier), pattes qui bougent."""
    c.save(); c.translate(x, y); c.scale(s*sens, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.save(); c.scale(1, .2); c.arc(0, 230, 110, 0, 2*math.pi); c.restore(); c.set_source_rgba(0, 0, 0, .25); c.fill()
    c.set_source_rgba(*hexc('3a2012')); c.set_line_width(9)
    for k in range(4):
        x0 = -45 + k*28; d = 9*math.sin(t*14 + k*1.7)
        c.move_to(x0, 0); c.line_to(x0 - 12 + d, -18); c.line_to(x0 - 18 + d*1.5, 44); c.stroke()
    c.set_line_width(26); c.move_to(-60, -8); c.curve_to(-150, -10, -165, -110, -70, -118); c.stroke()      # queue
    c.set_line_width(12); c.move_to(-70, -118); c.curve_to(-45, -118, -35, -105, -38, -84); c.stroke()
    c.save(); c.scale(1, .48); c.arc(0, -10, 78, 0, 2*math.pi); c.restore(); c.fill()
    c.set_line_width(13); p = 8*math.sin(t*3)
    c.move_to(60, 0); c.line_to(105, -26 + p); c.line_to(140, -14 + p); c.stroke()
    c.set_line_width(10); c.arc(156, -14 + p, 19, .5, 5.6); c.stroke()
    c.set_source_rgba(*hexc('6b3d20')); c.set_line_width(5)
    for k in range(3): c.move_to(-34 + k*28, -32); c.line_to(-34 + k*28, 24); c.stroke()
    c.set_source_rgba(1, 1, 1, 1); c.arc(52, -16, 7, 0, 2*math.pi); c.fill(); c.set_source_rgba(0, 0, 0, 1); c.arc(54, -16, 3.5, 0, 2*math.pi); c.fill()
    c.restore()

def pied(c, x, y, s, a=1.0, coul='4a160c', cote=1, dy=1):
    """Empreinte de pied nu, trop longue, orteils vers le bas (elle vient vers nous). s = 1 : ~200 px de long."""
    c.save(); c.translate(x, y); c.scale(s*cote, s*.62); c.set_source_rgba(*hexc(coul, a))
    c.move_to(-34, -120); c.curve_to(-34, -170, 34, -170, 36, -120); c.curve_to(36, -60, 20, -40, 30, 10); c.curve_to(56, 40, 62, 90, 40, 104)
    c.curve_to(0, 118, -50, 112, -58, 70); c.curve_to(-62, 20, -32, -40, -34, -120); c.close_path(); c.fill()
    for ox, oy, rx, ry in ((-46, 148, 21, 30), (-12, 158, 15, 25), (14, 152, 13, 22), (36, 140, 12, 19), (55, 122, 10, 16)):
        c.save(); c.translate(ox, oy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2*math.pi); c.restore(); c.fill()
    c.restore()

def traces(c, n, coul='4a160c'):
    """n empreintes (0..9, fractionnaire) dans le repere de paysage(), de l'horizon (500, 530) jusqu'au premier plan (vers nous)."""
    for k in range(9):
        u = k/8; p = u**1.9; y = 535 + 425*p; s = .07 + .62*p
        x = 500 + 40*math.sin(u*5)*(1 - u) + (1 if k % 2 else -1)*(6 + 78*p)
        a = clamp(n - k)
        if a > 0: pied(c, x, y, s, .85*a, coul, 1 if k % 2 else -1)

def main_vitre(c, x, y, s, a=1.0, coul='ffd2a6'):
    """Empreinte de main (doigts trop longs) laissee dans la poussiere, de l'autre cote du verre : paumes et phalanges
    separees, comme une vraie trace sur une vitre, puis quatre trainees qui glissent vers le bas."""
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.RadialGradient(0, -40, 60, 0, -40, 420); g.add_color_stop_rgba(0, .12, .02, .01, .75*a); g.add_color_stop_rgba(1, .12, .02, .01, 0)
    c.set_source(g); c.arc(0, -40, 420, 0, 2*math.pi); c.fill()
    def tache(px, py, rx, ry, rot, k=1.0):
        c.save(); c.translate(px, py); c.rotate(rot); c.scale(rx, ry)
        g = cairo.RadialGradient(0, 0, .1, 0, 0, 1); g.add_color_stop_rgba(0, *hexc(coul)[:3], .95*a*k); g.add_color_stop_rgba(.8, *hexc(coul)[:3], .88*a*k); g.add_color_stop_rgba(1, *hexc(coul)[:3], 0)
        c.set_source(g); c.arc(0, 0, 1, 0, 2*math.pi); c.fill(); c.restore()
    c.move_to(-88, -6); c.curve_to(-40, -44, 40, -44, 84, -4); c.curve_to(100, 60, 118, 70, 96, 130)       # paume pleine, creusee au milieu
    c.curve_to(70, 190, -40, 196, -70, 150); c.curve_to(-96, 100, -92, 60, -88, -6); c.close_path()
    g = cairo.RadialGradient(4, 62, 8, 4, 62, 130); g.add_color_stop_rgba(0, *hexc(coul)[:3], .10*a); g.add_color_stop_rgba(.35, *hexc(coul)[:3], .35*a); g.add_color_stop_rgba(.7, *hexc(coul)[:3], .92*a); g.add_color_stop_rgba(1, *hexc(coul)[:3], .85*a)
    c.set_source(g); c.fill()
    for px, py in ((-66, 0), (-24, -18), (20, -18), (62, 0)): tache(px, py, 25, 28, 0)
    for (px, py, an, L) in ((-74, -28, -.32, 300), (-28, -52, -.08, 395), (22, -50, .10, 385), (68, -24, .34, 285), (92, 92, 1.02, 225)):
        for u, rx, ry in ((.16, 24, .17), (.50, 20, .16), (.86, 17, .17)):           # phalanges, de plus en plus fines
            tache(px + math.sin(an)*L*u, py - math.cos(an)*L*u, rx, ry*L, an)
    r = random.Random(2)
    for px in (-70, -26, 24, 66):                                                    # trainees
        h = r.uniform(120, 210); g = cairo.LinearGradient(0, 40, 0, 40 + h); g.add_color_stop_rgba(0, *hexc(coul)[:3], .35*a); g.add_color_stop_rgba(1, *hexc(coul)[:3], 0)
        c.set_source(g); c.rectangle(px - 9, 40, 18, h); c.fill()
    for _ in range(90):                                                              # poussiere
        an, rr = r.uniform(0, 6.28), r.uniform(60, 330); c.set_source_rgba(*hexc(coul, .55*a*r.random()))
        c.arc(rr*math.cos(an), -40 + rr*math.sin(an), r.uniform(2, 5), 0, 2*math.pi); c.fill()
    c.restore()

def _sil(c):
    c.move_to(0, -560); c.line_to(-320, -90); c.line_to(70, 0); c.line_to(320, -120); c.close_path()

def dessiner(c, cx, fy, s=1.0, t=0.0, mars=False, angle=0.0, ombre=True, contenu=None, eclat=0.0):
    """Tetraedre de verre, pose en (cx, fy) ; s = 1 : ~560 px de haut. contenu(c, t) : dessin en plus dans le desert
    (repere de paysage) ; angle : rotation autour du centre ; eclat : lueur (doree, ou rouge si mars)."""
    if eclat > 0:
        g = cairo.RadialGradient(cx, fy - 260*s, 20, cx, fy - 260*s, 620*s); cc = (1, .35, .2) if mars else (1, .8, .45)
        g.add_color_stop_rgba(0, *cc, .6*eclat); g.add_color_stop_rgba(1, *cc, 0); c.set_source(g); c.paint()
    if ombre:
        c.save(); c.translate(cx + 14*s, fy - 45*s); c.scale(1, .2); c.arc(0, 0, 330*s, 0, 2*math.pi); c.restore(); c.set_source_rgba(0, 0, 0, .45); c.fill()
    c.save(); c.translate(cx, fy - 260*s); c.rotate(angle); c.translate(0, 260*s); c.scale(s, s)
    c.save(); c.translate(9, 12); _sil(c); c.set_source_rgba(0, 0, 0, .4); c.fill(); c.restore()
    faces = (((0, -560), (-320, -90), (70, 0)), ((0, -560), (70, 0), (320, -120)))
    for i, f in enumerate(faces):                             # chaque face montre le meme desert, un peu decale (refraction)
        c.save(); c.move_to(*f[0]); c.line_to(*f[1]); c.line_to(*f[2]); c.close_path(); c.clip()
        c.save(); c.translate(-330 + (0 if i == 0 else 16), -560 + (0 if i == 0 else 12)); c.scale(.66, .58 if i == 0 else .56)
        paysage(c, t, mars)
        if contenu: contenu(c, t)
        c.restore()
        c.set_source_rgba(*((1, 1, 1, .07) if i == 0 else (0, 0, .05, .24))); c.paint(); c.restore()
    c.save(); _sil(c); c.clip()                               # reflets
    c.set_source_rgba(1, 1, 1, .20); c.move_to(-40, -560); c.line_to(-300, -100); c.line_to(-215, -80); c.line_to(0, -470); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, .12); c.move_to(120, -400); c.line_to(210, -60); c.line_to(250, -90); c.line_to(150, -380); c.close_path(); c.fill()
    c.restore()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    _sil(c); c.set_source_rgba(.85, .95, 1, .95); c.set_line_width(7); c.stroke()
    c.move_to(0, -560); c.line_to(70, 0); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(6); c.stroke()
    c.move_to(-320, -90); c.line_to(320, -120); c.set_source_rgba(1, 1, 1, .16); c.set_line_width(4); c.stroke()
    c.restore()

# ------------------------------------------------------------- le puzzle vu de face : 13 triangles qui forment un seul desert
def grille(a=350, cx=540, y0=490):
    """13 triangles contigus (3 + 5 + 5) de cote a : liste de 3 points ; le bloc tient dans 3a x 2,6a."""
    h = a*math.sqrt(3)/2; out = []
    for row, (n, w) in enumerate(((3, 2), (5, 3))):           # rangees « pointe en haut d'abord »
        x = cx - w*a/2; y = y0 + row*h
        for k in range(n):
            xx = x + k*a/2
            out.append([(xx + a/2, y), (xx + a, y + h), (xx, y + h)] if k % 2 == 0 else [(xx, y), (xx + a, y), (xx + a/2, y + h)])
    x = cx - 1.5*a; y = y0 + 2*h
    for k in range(5):
        xx = x + k*a/2
        out.append([(xx, y), (xx + a, y), (xx + a/2, y + h)] if k % 2 == 0 else [(xx + a/2, y), (xx + a, y + h), (xx, y + h)])
    return out

def piece(c, tri, t, mars, dx=0, dy=0, rot=0, contenu=None, boite=(15, 490, 1050), bord=1.0):
    """Un triangle du puzzle : fenetre sur le grand paysage ; (dx, dy, rot) = decalage tant qu'il n'est pas emboite."""
    gx = sum(p[0] for p in tri)/3; gy = sum(p[1] for p in tri)/3
    c.save(); c.translate(gx + dx, gy + dy); c.rotate(rot); c.translate(-gx, -gy)
    def ch(c): c.move_to(*tri[0]); c.line_to(*tri[1]); c.line_to(*tri[2]); c.close_path()
    if dx or dy or rot:
        c.save(); c.translate(12, 16); ch(c); c.set_source_rgba(0, 0, 0, .45); c.fill(); c.restore()
    c.save(); ch(c); c.clip(); c.save(); c.translate(boite[0], boite[1]); c.scale(boite[2]/1000, boite[2]/1150)
    paysage(c, t, mars)
    if contenu: contenu(c, t)
    c.restore()
    c.set_source_rgba(1, 1, 1, .13); c.move_to(*tri[0]); c.line_to(gx, gy); c.line_to(*tri[2]); c.close_path(); c.fill()
    c.restore()
    ch(c); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.9, .97, 1, .35 + .6*bord); c.set_line_width(3 + 5*bord); c.stroke()
    c.restore()

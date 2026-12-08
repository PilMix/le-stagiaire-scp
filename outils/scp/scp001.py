"""SCP-001 « Le Gardien de la Porte » / « The Gate Guardian » (proposition de Dr Clef), dessine d'apres la description
ecrite de l'article : humanoide immense, appendices lumineux en forme d'ailes (4 en moyenne), une epee qui emet des
flammes, tete baissee, l'arme pointee vers le sol, debout devant une porte. Rendu papier decoupe sobre : longue robe
pale, visage dans l'ombre de la capuche (deux fentes de lumiere quand il releve la tete), ailes de lumiere translucides.
Aucune image existante n'est reprise (ni fan art, ni video, ni jeu).
Source : https://scp-wiki.wikidot.com/dr-clef-s-proposal (« DrClef », CC BY-SA 3.0)."""
import math, random, cairo
from scp_lib import hexc, shadowed, fillc, clamp, rrect

ROBE, ROBE2, OMBRE = hexc('d9d2bf'), hexc('b3aa93'), hexc('2b2620')
LUM = (1.0, 0.93, 0.68)

def halo(c, x, y, r, a=0.5):
    g = cairo.RadialGradient(x, y, r*0.05, x, y, r)
    g.add_color_stop_rgba(0, *LUM, a); g.add_color_stop_rgba(1, *LUM, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def _aile(c, side, haut, ouv, t, eclat):
    """Une aile de lumiere : eventail de plumes translucides. haut = 1 (paire du haut) / -1 (paire du bas)."""
    if haut > 0: base, span, L0 = -math.pi/2 + 0.2 - 0.1*ouv, 0.75 + 0.55*ouv, 520
    else: base, span, L0 = -0.2, 0.45 + 0.35*ouv, 380
    n = 7
    for i in range(n):
        u = i/(n - 1)
        L = L0*(0.65 + 0.35*math.sin(math.pi*(0.3 + 0.7*u)))*(0.8 + 0.2*ouv)
        a = base + span*u + 0.04*math.sin(t*2.2 + i*0.7)
        dx, dy = math.cos(a)*side, math.sin(a)
        px, py = -dy, dx                                      # perpendiculaire
        w = 34
        x0, y0 = side*70, -640 + (0 if haut > 0 else 60)
        c.move_to(x0, y0)
        c.curve_to(x0 + dx*L*0.4 + px*w, y0 + dy*L*0.4 + py*w, x0 + dx*L*0.9 + px*w*0.6, y0 + dy*L*0.9 + py*w*0.6,
                   x0 + dx*L, y0 + dy*L)
        c.curve_to(x0 + dx*L*0.9 - px*w*0.6, y0 + dy*L*0.9 - py*w*0.6, x0 + dx*L*0.4 - px*w, y0 + dy*L*0.4 - py*w, x0, y0)
        c.close_path()
        c.set_source_rgba(*LUM, (0.22 + 0.18*eclat)*(1 - 0.3*u)); c.fill_preserve()
        c.set_source_rgba(1, 1, 0.92, 0.35 + 0.4*eclat); c.set_line_width(3); c.stroke()

def flammes(c, x, y0, y1, t, force=1.0):
    """Flammes le long de la lame (triangles qui ondulent), y0 haut -> y1 bas."""
    r = random.Random(int(t*12))
    n = 9
    for i in range(n):
        y = y0 + (y1 - y0)*i/(n - 1)
        h = (60 + 60*r.random())*force; w = 26 + 14*r.random()
        for side, colr in ((-1, (1, 0.45, 0.08, 0.8)), (1, (1, 0.62, 0.12, 0.8))):
            c.move_to(x + side*10, y + 20); c.curve_to(x + side*(w + 12), y, x + side*w*0.6, y - h*0.6, x + side*(4 + 6*r.random()), y - h)
            c.curve_to(x + side*4, y - h*0.4, x, y - 10, x, y + 20); c.close_path(); c.set_source_rgba(*colr); c.fill()
    c.set_source_rgba(1, 0.9, 0.5, 0.9); c.rectangle(x - 5, y0, 10, y1 - y0); c.fill()

def dessiner(c, cx, fy, s=1.0, t=0.0, tete=0.0, ailes=0.0, eclat=0.5, yeux=None, ombre=True):
    """Pieds au sol en (cx, fy) ; s = echelle (1 = ~800 px du sol au sommet de la tete, ailes en plus).
    tete 0 = baissee (visage cache), 1 = relevee ; ailes 0 = repliees, 1 = deployees ; eclat = intensite de la lumiere ;
    yeux = lueur des yeux (par defaut = tete)."""
    yeux = tete if yeux is None else yeux
    c.save(); c.translate(cx, fy); c.scale(s, s)
    halo(c, 0, -560, 700, 0.18 + 0.3*eclat)
    for side in (-1, 1):                                       # ailes derriere le corps
        _aile(c, side, 1, ailes, t, eclat); _aile(c, side, -1, ailes, t, eclat)
    def corps(c, sh, a):
        k = lambda co: fillc(c, sh, co, a)
        c.move_to(-95, -650); c.curve_to(-120, -420, -150, -200, -190, 0); c.line_to(190, 0)
        c.curve_to(150, -200, 120, -420, 95, -650); c.close_path(); k(ROBE); c.fill()      # longue robe
        c.move_to(-95, -650); c.curve_to(-60, -680, 60, -680, 95, -650); c.line_to(80, -600); c.line_to(-80, -600)
        c.close_path(); k(ROBE2); c.fill()                                                   # epaules
        hy = -735 + 55*(1 - tete)                               # tete : baissee = plus bas, vers l'avant
        c.save(); c.translate(0, hy); c.scale(1, 1.15 - 0.15*(1 - tete))
        c.move_to(-70, 40); c.curve_to(-80, -60, -40, -95, 0, -95); c.curve_to(40, -95, 80, -60, 70, 40); c.close_path()
        k(ROBE2); c.fill(); c.restore()                         # capuche
    if ombre: shadowed(c, corps, 10, 12, 0.45)
    else: corps(c, False, 1.0)
    c.set_source_rgba(*ROBE2); c.set_line_width(6)             # plis de la robe
    for x0, x1 in ((-40, -90), (0, 0), (40, 90)):
        c.move_to(x0, -560); c.curve_to(x0, -380, x1*0.8, -200, x1, -10); c.stroke()
    hy = -735 + 55*(1 - tete)
    if tete > 0.25:                                            # visage : ovale noir dans la capuche
        v = clamp((tete - 0.25)/0.75)
        c.save(); c.translate(0, hy + 8); c.scale(1, 0.3 + 0.7*v)
        c.arc(0, 0, 50, 0, 2*math.pi); c.restore(); c.set_source_rgba(0.06, 0.05, 0.04, 1); c.fill()
    else:                                                      # tete baissee : seulement l'ombre sous la capuche
        g = cairo.LinearGradient(0, hy - 10, 0, hy + 50); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
        c.set_source(g); c.rectangle(-72, hy - 10, 144, 56); c.fill()
    if yeux > 0:
        for sx in (-1, 1):
            halo(c, sx*20, hy + 2, 45, 0.5*yeux)
            c.save(); c.translate(sx*20, hy + 2); c.scale(1, 0.25)
            c.arc(0, 0, 14, 0, 2*math.pi); c.restore(); c.set_source_rgba(1, 0.97, 0.8, yeux); c.fill()
    # epee : garde au niveau de la poitrine, lame vers le sol
    lame_y0, lame_y1 = -420, -20
    flammes(c, 0, lame_y0 + 30, lame_y1 - 10, t, 0.6 + 0.6*eclat)
    c.set_source_rgba(0.85, 0.86, 0.9, 1)
    c.move_to(-14, lame_y0); c.line_to(14, lame_y0); c.line_to(6, lame_y1); c.line_to(0, lame_y1 + 20); c.line_to(-6, lame_y1)
    c.close_path(); c.fill()
    c.set_source_rgba(*hexc('8a7a52')); c.rectangle(-80, lame_y0 - 18, 160, 22); c.fill()            # garde
    c.rectangle(-10, lame_y0 - 90, 20, 72); c.fill()                                                   # poignee
    def mains(c, sh, a):
        rrect(c, -34, lame_y0 - 95, 68, 76, 26); fillc(c, sh, ROBE2, a); c.fill()
    shadowed(c, mains, 4, 5, 0.35)
    c.set_source_rgba(0, 0, 0, 0.2); c.set_line_width(3)
    for k in range(3): c.move_to(-30, lame_y0 - 75 + k*20); c.line_to(30, lame_y0 - 75 + k*20); c.stroke()
    c.restore()

def porte(c, cx, fy, s=1.0, ouverture=0.0, f=1.0):
    """La porte qu'il garde : deux piliers de pierre, linteau, battants sombres (une lueur verte derriere si ouverte)."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    if ouverture > 0:
        g = cairo.RadialGradient(0, -400, 20, 0, -400, 500); g.add_color_stop_rgba(0, 0.6, 1, 0.6, 0.6*ouverture)
        g.add_color_stop_rgba(1, 0.6, 1, 0.6, 0); c.set_source(g); c.paint()
    pierre = (0.33*f, 0.3*f, 0.26*f, 1)
    for x in (-330, 230):
        c.set_source_rgba(*pierre); c.rectangle(x, -900, 100, 900); c.fill()
        c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(x + 70, -900, 30, 900); c.fill()
    c.set_source_rgba(*pierre); c.rectangle(-380, -990, 760, 110); c.fill()
    w = 230*(1 - 0.8*clamp(ouverture))
    c.set_source_rgba(0.12*f, 0.1*f, 0.08*f, 1); c.rectangle(-230, -880, w, 880); c.rectangle(230 - w, -880, w, 880); c.fill()
    c.restore()

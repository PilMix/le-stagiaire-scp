"""SCP-292 « Le Sablier » / « The Hourglass », dessine d'apres la description ecrite de l'article : un sablier de soixante
secondes en laiton, d'environ 10 cm de haut (deux plateaux de laiton, colonnes tournees, ampoule de verre, sable).
Aucune image existante n'est reprise. Source : https://scp-wiki.wikidot.com/scp-292 (CC BY-SA 3.0, auteur « Quikngruvn »)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc

LAITON, LAITON_F, LAITON_C = hexc('b8893a'), hexc('7d5a22'), hexc('e9c46e')
SABLE, SABLE_F = hexc('e2bf7a'), hexc('b58f4c')

def _verre(c):
    c.move_to(-125, -258); c.curve_to(-140, -120, -22, -48, -13, 0); c.curve_to(-22, 48, -140, 120, -125, 258)
    c.line_to(125, 258); c.curve_to(140, 120, 22, 48, 13, 0); c.curve_to(22, -48, 140, -120, 125, -258); c.close_path()

def _colonne(c, x, k=1.0, sh=False, a=0.4):
    if sh: c.set_source_rgba(0, 0, 0, a)
    else:
        g = cairo.LinearGradient(x - 14, 0, x + 14, 0)
        g.add_color_stop_rgba(0, *LAITON_F[:3], 1); g.add_color_stop_rgba(0.45, *LAITON_C[:3], 1); g.add_color_stop_rgba(1, *LAITON_F[:3], 1)
        c.set_source(g)
    c.rectangle(x - 11*k, -262, 22*k, 524); c.fill()
    for y in (-235, -120, 0, 120, 235):                     # bagues tournees
        c.save(); c.translate(x, y); c.scale(1, 0.55); c.arc(0, 0, 19*k, 0, 2*math.pi); c.restore(); c.fill()

def _plateau(c, y, sh=False, a=0.4):
    def p(c, shh, aa):
        c.rectangle(-200, y - 22, 400, 44); fillc(c, shh, LAITON, aa); c.fill()
    if sh: p(c, True, a); return
    p(c, False, 1)
    g = cairo.LinearGradient(0, y - 22, 0, y + 22)
    g.add_color_stop_rgba(0, *LAITON_C[:3], 1); g.add_color_stop_rgba(0.5, *LAITON[:3], 1); g.add_color_stop_rgba(1, *LAITON_F[:3], 1)
    c.set_source(g); c.rectangle(-200, y - 22, 400, 44); c.fill()
    c.set_source_rgba(*LAITON_F[:3], 1); c.set_line_width(3)
    c.move_to(-200, y - 8); c.line_to(200, y - 8); c.stroke(); c.move_to(-200, y + 8); c.line_to(200, y + 8); c.stroke()

def halo(c, x, y, r, a=0.6, couleur=(1.0, 0.82, 0.4)):
    g = cairo.RadialGradient(x, y, 10, x, y, r)
    g.add_color_stop_rgba(0, *couleur, a); g.add_color_stop_rgba(1, *couleur, 0); c.set_source(g); c.paint()

def dessiner(c, cx, fy, s=1.0, t=0.0, bas=0.45, coule=True, angle=0.0, eclat=0.0, ombre=True, remonte=False):
    """Base au sol en (cx, fy) ; s = 1 : ~600 px de haut. bas : part du sable dans l'ampoule du bas (0 -> 1) ;
    coule : filet de sable qui tombe ; angle : rotation autour du centre (radians, pi = retourne) ;
    eclat : lueur doree (le temps qui recule) ; remonte : le filet de sable monte au lieu de descendre."""
    cy = fy - 300*s
    if eclat > 0: halo(c, cx, cy, 520*s*(0.8 + 0.4*eclat), 0.55*eclat)
    if ombre and abs(math.sin(angle)) < 0.2:
        c.save(); c.translate(cx, fy); c.scale(1, 0.16); c.arc(0, 0, 230*s, 0, 2*math.pi); c.restore()
        c.set_source_rgba(0, 0, 0, 0.4); c.fill()
    c.save(); c.translate(cx, cy); c.scale(s, s); c.rotate(angle)
    c.save(); c.translate(9, 12)                              # ombre portee (papier decoupe)
    _colonne(c, -165, sh=True); _colonne(c, 165, sh=True); _plateau(c, -280, True); _plateau(c, 280, True); c.restore()
    _colonne(c, 0, 0.7)                                       # colonne arriere (vue a travers le verre)
    # verre
    _verre(c); c.set_source_rgba(0.78, 0.9, 1.0, 0.16); c.fill()
    # sable
    c.save(); _verre(c); c.clip()
    haut = max(0.0, 1 - bas)
    if haut > 0.01:                                           # sable du haut : pose sur le col, surface creusee au centre
        yt = -10 - 235*haut**0.75
        c.move_to(-160, 0); c.line_to(-160, yt); c.curve_to(-60, yt, -30, yt + 30*haut, 0, yt + 42*haut)
        c.curve_to(30, yt + 30*haut, 60, yt, 160, yt); c.line_to(160, 0); c.close_path()
        c.set_source_rgba(*SABLE[:3], 1); c.fill()
    if bas > 0.01:                                            # tas du bas : cone
        yb = 258 - 230*bas**0.75; pic = 60*min(1, bas*3)
        c.move_to(-160, 260); c.line_to(-160, yb + 10); c.curve_to(-80, yb + 8, -30, yb - pic*0.6, 0, yb - pic)
        c.curve_to(30, yb - pic*0.6, 80, yb + 8, 160, yb + 10); c.line_to(160, 260); c.close_path()
        g = cairo.LinearGradient(0, yb - pic, 0, 260)
        g.add_color_stop_rgba(0, *SABLE[:3], 1); g.add_color_stop_rgba(1, *SABLE_F[:3], 1); c.set_source(g); c.fill()
    if coule and 0.01 < bas < 0.99:                           # filet de sable (grains qui defilent)
        yb = 258 - 230*bas**0.75 - 60*min(1, bas*3)
        c.set_source_rgba(*SABLE[:3], 1); c.set_line_width(5); c.move_to(0, 0); c.line_to(0, yb); c.stroke()
        c.set_source_rgba(*SABLE_F[:3], 1)
        for k in range(8):
            u = ((t*2.2*(-1 if remonte else 1) + k/8) % 1.0)
            c.arc(0, u*yb, 4, 0, 2*math.pi); c.fill()
    c.restore()
    # reflets du verre
    _verre(c); c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(10)
    c.move_to(-95, -225); c.curve_to(-108, -140, -70, -90, -45, -60); c.stroke()
    c.move_to(-95, 225); c.curve_to(-108, 150, -80, 110, -60, 90); c.stroke()
    _colonne(c, -165); _colonne(c, 165)
    _plateau(c, -280); _plateau(c, 280)
    if eclat > 0:
        c.set_source_rgba(1, 0.9, 0.55, 0.35*eclat); _verre(c); c.fill()
    c.restore()

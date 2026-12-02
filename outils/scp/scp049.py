"""SCP-049 « Le Docteur Peste » / « The Plague Doctor », dessine d'apres la description ecrite de l'article :
humanoide d'environ 1,9 m a l'apparence d'un medecin de peste medieval ; ses robes et ses gants sont une peau epaisse
qui a pousse de son corps ; son masque a bec est en chitine, issue des os du visage (donc couleur os, pas noir) ;
il porte en permanence une sacoche noire de medecin. L'article ne decrit pas de chapeau : il n'en a pas ici
(capuche de peau a la place). Aucune image existante (fan art, jeu) n'est reprise.
Source : https://scp-wiki.wikidot.com/scp-049 (Gabriel Jade, reecrit par djkaktus & Gabriel Jade, CC BY-SA 3.0)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc

ROBE, ROBE2, GANT = hexc('231c1f'), hexc('3a2e31'), hexc('2c2224')
OS, OS2, SAC = hexc('d9cfb2'), hexc('a89d80'), hexc('0e0d10')

def _bras(c, k, epaule, a1, a2, l1=200, l2=190, w=54, couleur=ROBE2):
    """Bras en deux segments (manche de robe) depuis epaule ; renvoie la position de la main."""
    x0, y0 = epaule
    x1, y1 = x0 + l1*math.sin(a1), y0 + l1*math.cos(a1)
    x2, y2 = x1 + l2*math.sin(a2), y1 + l2*math.cos(a2)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w)
    c.move_to(x0, y0); c.line_to(x1, y1); c.line_to(x2, y2); k(couleur); c.stroke()
    return x2, y2, a2

def dessiner(c, cx, fy, s=1.0, t=0.0, main=0.0, sac=True, penche=0.0, yeux=0.0):
    """Pieds au sol en (cx, fy) ; s = 1 : ~700 px de haut. main : 0 (le long du corps) -> 1 (bras droit tendu vers
    l'avant/le haut, main gantee ouverte vers le spectateur). penche : inclinaison de la tete (renifle).
    yeux : 0 -> 1 reflet pale dans les orbites du masque."""
    def corps(c, sh, a):
        c.save(); c.translate(cx, fy); c.scale(s, s)
        k = lambda col_: fillc(c, sh, col_, a)
        resp = 3*math.sin(t*1.7)
        # robe longue, evasee jusqu'au sol (peau epaisse)
        c.move_to(-70, -560 + resp); c.curve_to(-120, -400, -170, -150, -190, 0)
        c.curve_to(-90, 14, 90, 14, 190, 0); c.curve_to(170, -150, 120, -400, 70, -560 + resp); c.close_path(); k(ROBE); c.fill()
        # pelerine sur les epaules
        c.move_to(-60, -600 + resp); c.curve_to(-150, -560, -170, -480, -160, -430)
        c.curve_to(-60, -400, 60, -400, 160, -430); c.curve_to(170, -480, 150, -560, 60, -600 + resp); c.close_path(); k(ROBE2); c.fill()
        if not sh:   # plis de la robe (lignes sombres)
            c.set_source_rgba(0, 0, 0, 0.35*a); c.set_line_width(5)
            for x in (-90, -30, 40, 100):
                c.move_to(x*0.5, -400); c.curve_to(x*0.8, -250, x*1.1, -120, x*1.3, -8); c.stroke()
        # bras gauche (ecran droite) : tient la sacoche
        hx, hy, _ = _bras(c, k, (120, -520 + resp), -0.12, 0.05)
        if sac:
            c.save(); c.translate(hx + 10, hy + 40)
            rrect_(c, -70, -10, 140, 110, 18); k(SAC); c.fill()
            c.set_line_width(10); c.arc(0, -10, 34, math.pi, 2*math.pi); k(SAC); c.stroke()
            if not sh:
                c.set_source_rgba(0.7, 0.65, 0.5, 0.8*a); c.rectangle(-8, 20, 16, 14); c.fill()
            c.restore()
        c.set_source_rgba(*(GANT[:3] if not sh else (0, 0, 0)), a if not sh else 0.38); c.arc(hx, hy, 30, 0, 2*math.pi); c.fill()
        # bras droit (ecran gauche) : se leve vers l'avant
        m = max(0.0, min(1.0, main))
        hx, hy, ang = _bras(c, k, (-120, -520 + resp), -0.12 - m*1.6, -0.05 - m*2.1)
        # main gantee : longs doigts
        c.save(); c.translate(hx, hy)
        c.set_source_rgba(*(GANT[:3] if not sh else (0, 0, 0)), a if not sh else 0.38)
        c.arc(0, 0, 34 + 10*m, 0, 2*math.pi); c.fill()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(14 + 3*m)
        for i in range(4):
            ang_d = -math.pi/2 - 0.6 + i*0.4 + (1 - m)*math.pi
            L = 62 + 14*m + (10 if i in (1, 2) else 0)
            c.move_to(0, 0); c.line_to(L*math.cos(ang_d), L*math.sin(ang_d)); c.stroke()
        c.restore()
        # tete : capuche de peau + masque a bec couleur os
        c.save(); c.translate(0, -650 + resp); c.rotate(penche)
        c.move_to(-95, 90); c.curve_to(-115, -60, -70, -140, 0, -145); c.curve_to(70, -140, 115, -60, 95, 90)
        c.close_path(); k(ROBE2); c.fill()
        c.save(); c.scale(1, 1.15); c.arc(0, -40, 62, 0, 2*math.pi); c.restore(); k(OS); c.fill()
        # bec long et recourbe vers le bas
        c.move_to(-34, -20); c.curve_to(-30, 60, -10, 150, 18, 210); c.curve_to(26, 150, 36, 60, 34, -20); c.close_path(); k(OS); c.fill()
        if not sh:
            c.set_source_rgba(*OS2[:3], a); c.set_line_width(5)
            c.move_to(0, -10); c.curve_to(2, 70, 8, 140, 16, 200); c.stroke()            # arete du bec
            for yy in (20, 70, 120): c.move_to(-26 + yy*0.08, yy); c.line_to(28 - yy*0.05, yy + 4); c.stroke()   # stries de chitine
            for sx in (-1, 1):                                                             # orbites
                c.set_source_rgba(0.03, 0.02, 0.03, a); c.save(); c.translate(sx*28, -52); c.scale(1, 0.85)
                c.arc(0, 0, 20, 0, 2*math.pi); c.restore(); c.fill()
                if yeux > 0:
                    c.set_source_rgba(0.85, 0.95, 0.9, 0.85*yeux*a); c.arc(sx*28 + 5, -56, 5, 0, 2*math.pi); c.fill()
        c.restore()
        c.restore()
    shadowed(c, corps)

def rrect_(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi/2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi/2)
    c.arc(x + r, y + h - r, r, math.pi/2, math.pi); c.arc(x + r, y + r, r, math.pi, 3*math.pi/2); c.close_path()

def masque(c, cx, cy, s=1.0, yeux=1.0, a=1.0):
    """Le masque seul, en gros plan dans le noir (pour la coupure de lumiere)."""
    c.save(); c.translate(cx, cy); c.scale(s, s)
    c.set_source_rgba(*OS[:3], a); c.save(); c.scale(1, 1.15); c.arc(0, -40, 62, 0, 2*math.pi); c.restore(); c.fill()
    c.move_to(-34, -20); c.curve_to(-30, 60, -10, 150, 18, 210); c.curve_to(26, 150, 36, 60, 34, -20); c.close_path(); c.fill()
    c.set_source_rgba(*OS2[:3], a); c.set_line_width(5); c.move_to(0, -10); c.curve_to(2, 70, 8, 140, 16, 200); c.stroke()
    for sx in (-1, 1):
        c.set_source_rgba(0.03, 0.02, 0.03, a); c.save(); c.translate(sx*28, -52); c.scale(1, 0.85); c.arc(0, 0, 20, 0, 2*math.pi); c.restore(); c.fill()
        c.set_source_rgba(0.85, 0.95, 0.9, 0.85*yeux*a); c.arc(sx*28 + 5, -56, 5, 0, 2*math.pi); c.fill()
    c.restore()

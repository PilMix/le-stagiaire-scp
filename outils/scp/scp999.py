"""SCP-999 « Le Chatouilleur » dessine d'apres la description ecrite de l'article : grosse masse gelatineuse
orange translucide (~54 kg), en forme de dome d'environ 2 m de large et 1 m de haut au repos, membrane elastique,
pseudopodes pour « faire des calins ». L'article ne lui donne pas de visage : il n'en a pas ici.
Aucune image existante n'est reprise. Source : https://scp-wiki.wikidot.com/scp-999 (CC BY-SA 3.0)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc

ORANGE, ORANGE2, CLAIR = hexc('f28c1e'), hexc('d9670f'), hexc('ffc46b')

def dessiner(c, cx, fy, s=1.0, t=0.0, etire=0.0, bras=0.0, vibre=0.0, alpha=0.9):
    """Base au sol en (cx, fy). s = 1 : ~440 px de large, ~220 px de haut.
    etire : -0.5 (ecrase) a 1 (etire vers le haut, saut) ; bras : 0 -> 1 deux pseudopodes qui se levent (calin) ;
    vibre : 0 -> 1 tremblement d'hyperactivite."""
    def corps(c, sh, a):
        c.save(); c.translate(cx, fy); c.scale(s, s)
        w = 220*(1 - 0.25*etire) + 6*math.sin(t*6)
        h = 210*(1 + 0.9*etire) + 6*math.cos(t*6)
        if vibre: c.translate(math.sin(t*90)*12*vibre, 0)
        c.move_to(-w, 0)
        c.curve_to(-w, -h*0.75, -w*0.55, -h, 0, -h)
        c.curve_to(w*0.55, -h, w, -h*0.75, w, 0); c.close_path()
        if sh: c.set_source_rgba(0, 0, 0, a*0.8)
        else:
            g = cairo.LinearGradient(0, -h, 0, 0)
            g.add_color_stop_rgba(0, *ORANGE[:3], alpha); g.add_color_stop_rgba(1, *ORANGE2[:3], alpha)
            c.set_source(g)
        c.fill()
        if bras > 0:   # pseudopodes
            for side in (-1, 1):
                ang = -0.3 - 1.1*bras
                bx, by = side*w*0.55, -h*0.6
                ex, ey = bx + side*190*bras*math.cos(ang), by + 190*bras*math.sin(ang) - 40*bras
                c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(70)
                if sh: c.set_source_rgba(0, 0, 0, a*0.8)
                else: c.set_source_rgba(*ORANGE[:3], alpha)
                c.move_to(bx, by); c.curve_to(bx + side*60, by - 60*bras, ex - side*30, ey + 40, ex, ey); c.stroke()
        if not sh:   # interieur plus clair, reflets, petites bulles
            c.save(); c.translate(-w*0.1, -h*0.45); c.scale(1, 0.6); c.arc(0, 0, w*0.5, 0, 2*math.pi); c.restore()
            c.set_source_rgba(*CLAIR[:3], 0.35); c.fill()
            c.save(); c.translate(-w*0.45, -h*0.72); c.rotate(-0.6); c.scale(1, 0.4); c.arc(0, 0, 46, 0, 2*math.pi); c.restore()
            c.set_source_rgba(1, 1, 1, 0.55); c.fill()
            for k, (bx, by, r) in enumerate(((0.3, 0.5, 14), (0.1, 0.25, 9), (-0.25, 0.3, 11), (0.5, 0.3, 7))):
                c.arc(w*bx, -h*by - 6*math.sin(t*2 + k), r, 0, 2*math.pi); c.set_source_rgba(1, 0.9, 0.7, 0.45); c.fill()
        c.restore()
    shadowed(c, corps)

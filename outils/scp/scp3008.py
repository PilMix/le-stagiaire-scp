"""SCP-3008-2, les « employés » du magasin infini (SCP-3008), dessinés d'après la description écrite de l'article :
humanoïdes SANS visage, proportions incohérentes et exagérées (trop grands), chemise jaune et pantalon bleu ;
passifs le jour, hostiles la nuit. Aucune marque, aucun logo, aucune image existante n'est reprise
(badge vierge, chemise unie). Source : https://scp-wiki.wikidot.com/scp-3008 (« Mortos », CC BY-SA 3.0)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc

PEAU, PEAU2 = hexc('d9d2c6'), hexc('aaa293')
CHEMISE, CHEMISE2 = hexc('e8c23a'), hexc('b8951f')
PANTALON, PANTALON2 = hexc('2f4f8f'), hexc('203766')


def dessiner(c, cx, fy, s=1.0, t=0.0, salut=0.0, nuit=0.0, penche=0.0, a=1.0):
    """Pieds au sol en (cx, fy) ; s = échelle (1 = ~900 px de haut, il est beaucoup trop grand).
    salut : 0 -> 1 lève la main (le jour, « gentil ») ; nuit : 0 -> 1 bras longs tendus vers l'avant, tête penchée ;
    penche : inclinaison de la tête vers la caméra (il regarde par une fente)."""
    def corps(c, sh, al):
        al *= a
        c.save(); c.translate(cx, fy); c.scale(s, s)
        k = lambda co: fillc(c, sh, co, al)
        sway = 6*math.sin(t*1.3)
        # jambes tres longues, trop fines
        for side in (-1, 1):
            c.move_to(side*10, -470); c.line_to(side*44, -470); c.line_to(side*40, -8); c.line_to(side*70, 0)
            c.line_to(side*70, 10); c.line_to(side*10, 10); c.line_to(side*14, -8); c.close_path(); k(PANTALON); c.fill()
            if not sh:
                c.set_source_rgba(*PANTALON2[:3], al); c.set_line_width(4); c.move_to(side*27, -440); c.line_to(side*27, -40); c.stroke()
        c.translate(sway*0.3, 0)
        # torse long et etroit, chemise jaune unie
        c.move_to(-58, -470); c.line_to(58, -470); c.line_to(66, -800); c.curve_to(40, -830, -40, -830, -66, -800)
        c.close_path(); k(CHEMISE); c.fill()
        if not sh:
            c.set_source_rgba(*CHEMISE2[:3], al); c.set_line_width(5)
            c.move_to(0, -812); c.line_to(0, -480); c.stroke()                                   # boutonniere
            for y in (-760, -690, -620, -550): c.arc(0, y, 5, 0, 2*math.pi); c.fill()
            c.set_source_rgba(0.97, 0.97, 0.95, al); c.rectangle(18, -760, 38, 22); c.fill()     # badge VIERGE
        # cou trop long
        c.rectangle(-14, -880, 28, 70); k(PEAU); c.fill()
        # bras : demi-longueurs (epaule -> coude -> main), trop longs
        for side in (-1, 1):
            ex, ey = side*62, -790
            if nuit > 0:      # bras tendus vers l'avant/le haut
                a1 = side*(0.25 + 1.6*nuit); a2 = a1 - side*0.2*nuit
            else:
                a1 = side*0.18; a2 = side*0.05
                if side == 1 and salut > 0:
                    a1 = side*(0.18 + 2.4*salut); a2 = a1 + side*(0.6*salut + 0.25*math.sin(t*9)*salut)
            l1, l2 = 230, 250
            mx, my = ex + l1*math.sin(a1), ey + l1*math.cos(a1)
            hx, hy = mx + l2*math.sin(a2), my + l2*math.cos(a2)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(34)
            c.move_to(ex, ey); c.line_to(mx, my); k(CHEMISE); c.stroke()
            c.set_line_width(24); c.move_to(mx, my); c.line_to(hx, hy); k(PEAU); c.stroke()
            c.arc(hx, hy, 24, 0, 2*math.pi); k(PEAU); c.fill()
            c.set_line_width(9)
            for d in (-0.5, -0.15, 0.2, 0.55):          # doigts trop longs
                ang = math.atan2(hy - my, hx - mx) + d
                c.move_to(hx, hy); c.line_to(hx + 62*math.cos(ang), hy + 62*math.sin(ang)); k(PEAU); c.stroke()
        # tete : ovale lisse, SANS visage
        c.save(); c.translate(0, -935); c.rotate(0.35*nuit*math.sin(t*0.7 + 1) + penche)
        c.save(); c.scale(0.82, 1.12); c.arc(0, 0, 62, 0, 2*math.pi); c.restore(); k(PEAU); c.fill()
        if not sh:
            c.set_source_rgba(*PEAU2[:3], 0.55*al)
            c.save(); c.scale(0.82, 1.12); c.arc(14, 10, 52, -0.6, 1.4); c.restore(); c.set_line_width(10); c.stroke()
        c.restore()
        c.restore()
    shadowed(c, corps, 8, 10, 0.4*a)


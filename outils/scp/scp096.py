"""SCP-096 « Le Timide » dessine d'apres la description ecrite de l'article (humanoide pale ~2,38 m, tres maigre,
bras disproportionnes, sans cheveux) ; mains plaquees sur le visage. Aucune image existante n'est reprise.
Source : https://scp-wiki.wikidot.com/scp-096 (CC BY-SA 3.0)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc
SKIN096, SH096 = hexc('d8d4cb'), hexc('a9a397')

def dessiner(c, cx, fy, s=1.0, covered=True):
    """Pieds au sol en (cx, fy) ; s = echelle (1 = ~760 px de haut)."""
    def body(c, sh, a):
        c.save(); c.translate(cx, fy); c.scale(s, s)
        k = lambda col_: fillc(c, sh, col_, a)
        # jambes longues et maigres, genoux un peu plies
        for side in (-1, 1):
            c.move_to(side*22, -390); c.line_to(side*46, -200); c.line_to(side*30, -10)
            c.line_to(side*62, 0); c.line_to(side*58, 8); c.line_to(side*14, 8)
            c.line_to(side*18, -200); c.line_to(side*4, -380); c.close_path(); k(SKIN096); c.fill()
        # torse tres fin, voute
        c.move_to(-40, -390); c.curve_to(-58, -480, -70, -580, -48, -650)
        c.line_to(52, -660); c.curve_to(66, -580, 52, -470, 40, -390); c.close_path(); k(SKIN096); c.fill()
        if not sh:  # cotes
            c.set_source_rgba(*SH096); c.set_line_width(5)
            for i in range(4):
                y = -600 + i*34; c.move_to(-34, y); c.curve_to(-10, y+12, 10, y+12, 34, y); c.stroke()
        # tete chauve, penchee en avant
        c.save(); c.translate(6, -712); c.rotate(0.12); c.scale(1, 1.25)
        c.arc(0, 0, 50, 0, 2*math.pi); c.restore(); k(SKIN096); c.fill()
        # bras disproportionnes : epaule -> coude bas -> mains sur le visage
        for side in (-1, 1):
            c.move_to(side*50, -650); c.line_to(side*96, -420); c.line_to(side*80, -414)
            c.line_to(side*36, -620); c.close_path(); k(SKIN096); c.fill()
            c.move_to(side*96, -420); c.line_to(side*30, -690); c.line_to(side*14, -684)
            c.line_to(side*78, -412); c.close_path(); k(SH096 if not sh else SKIN096); c.fill()
            if covered:  # paumes plaquees sur le visage, longs doigts vers le haut
                c.save(); c.translate(side*22, -712)
                c.save(); c.scale(1, 1.3); c.arc(0, 0, 28, 0, 2*math.pi); c.restore(); k(SKIN096); c.fill()
                c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(12)
                for i in range(4):
                    bx = side*(-14 + i*10)
                    c.move_to(bx, -20); c.line_to(bx - side*4, -88 + abs(i-1.5)*10); k(SKIN096); c.stroke()
                if not sh:
                    c.set_source_rgba(*SH096); c.set_line_width(4)
                    for i in range(3):
                        bx = side*(-9 + i*10); c.move_to(bx, -18); c.line_to(bx - side*3, -70); c.stroke()
                c.restore()
        c.restore()
    shadowed(c, body)


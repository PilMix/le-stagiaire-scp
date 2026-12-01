"""SCP-914 « La Raffineuse » dessinee d'apres la description ecrite de l'article : enorme mecanisme d'horlogerie
(etain et cuivre, un peu de bois), deux cabines (« Entree » et « Sortie ») reliees au corps par des tubes de cuivre,
panneau de cuivre entre les deux avec un gros bouton a fleche (BRUT, GROSSIER, 1:1, FIN, TRES FIN) et une grande cle
de remontage dessous. Aucune image existante n'est reprise. Source : https://scp-wiki.wikidot.com/scp-914 (CC BY-SA 3.0)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc, text, rrect, INK

CUIVRE, CUIVRE2, ETAIN, ETAIN2, BOIS = hexc('c27a3e'), hexc('8e5326'), hexc('9aa3a8'), hexc('6b7378'), hexc('6e4a2c')
REGLAGES_FR = ["BRUT", "GROSSIER", "1:1", "FIN", "TRÈS FIN"]
REGLAGES_EN = ["ROUGH", "COARSE", "1:1", "FINE", "VERY FINE"]
def _l():
    import scp_lib; return scp_lib.LANGUE

def engrenage(c, x, y, r, dents, ang, couleur):
    c.save(); c.translate(x, y); c.rotate(ang)
    for k in range(dents):
        a = 2*math.pi*k/dents
        c.save(); c.rotate(a); c.rectangle(-r*0.12, -r - r*0.16, r*0.24, r*0.3); c.restore()
    c.arc(0, 0, r, 0, 2*math.pi); c.set_source_rgba(*couleur); c.fill()
    c.arc(0, 0, r*0.35, 0, 2*math.pi); c.set_source_rgba(0.1, 0.08, 0.06, 1); c.fill()
    c.restore()

def angle_reglage(i):
    return math.radians(-165 + 37.5*i)   # BRUT a gauche ... TRES FIN a droite (en haut du bouton)

def dessiner(c, cx, fy, s=1.0, t=0.0, reglage=2.0, cle=0.0, porte_g=0.0, porte_d=0.0, tourne=False, lumiere_g=None):
    """Sol en (cx, fy). s = 1 : ~920 px de large, ~720 px de haut.
    reglage : position du bouton (0 BRUT ... 4 TRES FIN, valeurs intermediaires possibles) ; cle : angle de la cle ;
    porte_g / porte_d : ouverture des cabines (0 fermee, 1 ouverte) ; tourne : engrenages en mouvement."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    def tubes(c, sh, a):
        c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            c.move_to(side*330, -470); c.curve_to(side*330, -600, side*240, -620, side*180, -560)
            c.set_source_rgba(0, 0, 0, a) if sh else c.set_source_rgba(*CUIVRE); c.stroke()
    shadowed(c, tubes)
    def corps(c, sh, a):
        rrect(c, -200, -680, 400, 680, 18); fillc(c, sh, ETAIN, a); c.fill()
        for side in (-1, 1):
            rrect(c, side*340 - 120, -480, 240, 480, 10); fillc(c, sh, ETAIN2, a); c.fill()
    shadowed(c, corps, 10, 12)
    # engrenages visibles en haut du corps
    ang = t*1.5 if tourne else 0.3
    c.save(); rrect(c, -180, -660, 360, 300, 12); c.clip()
    c.set_source_rgba(0.12, 0.1, 0.08, 1); c.paint()
    engrenage(c, -70, -540, 90, 14, ang, CUIVRE); engrenage(c, 70, -460, 70, 11, -ang*1.3 + 0.2, ETAIN)
    engrenage(c, 110, -610, 46, 9, ang*2, CUIVRE2); engrenage(c, -140, -410, 50, 9, -ang*1.8, ETAIN2)
    c.restore()
    # panneau de cuivre + bouton + cle
    def panneau(c, sh, a): rrect(c, -170, -340, 340, 300, 14); fillc(c, sh, CUIVRE, a); c.fill()
    shadowed(c, panneau, 5, 6)
    for i, nom in enumerate(REGLAGES_FR if _l() == "fr" else REGLAGES_EN):
        an = angle_reglage(i); x, y = 118*math.cos(an), -215 + 118*math.sin(an)
        c.save(); c.translate(x, y); c.rotate(an + math.pi/2)
        text(c, nom, 0, 0, 20 if len(nom) < 6 else 15, INK, fnt='DejaVu Sans Mono', bold=True); c.restore()
    c.arc(0, -215, 62, 0, 2*math.pi); c.set_source_rgba(*CUIVRE2); c.fill()
    c.arc(0, -215, 52, 0, 2*math.pi); c.set_source_rgba(*hexc('a8652f')); c.fill()
    an = angle_reglage(reglage)
    c.save(); c.translate(0, -215); c.rotate(an)
    c.move_to(70, 0); c.line_to(30, -14); c.line_to(30, 14); c.close_path(); c.set_source_rgba(*INK); c.fill()
    c.set_line_width(8); c.move_to(-30, 0); c.line_to(40, 0); c.stroke(); c.restore()
    c.save(); c.translate(0, -95); c.rotate(cle)
    c.set_source_rgba(*BOIS); c.rectangle(-10, -10, 20, 40); c.fill()
    c.set_source_rgba(*CUIVRE2); c.set_line_width(14); c.move_to(-50, 0); c.line_to(50, 0); c.stroke()
    for sx in (-50, 50): c.arc(sx, 0, 18, 0, 2*math.pi); c.fill()
    c.restore()
    # cabines : interieur sombre et portes
    for side, ouv, nom in ((-1, porte_g, "ENTRÉE" if _l() == "fr" else "INTAKE"), (1, porte_d, "SORTIE" if _l() == "fr" else "OUTPUT")):
        x0 = side*340 - 100
        c.set_source_rgba(0.05, 0.05, 0.06, 1); c.rectangle(x0, -420, 200, 400); c.fill()
        if side == -1 and lumiere_g is not None:
            c.set_source_rgba(1, 0.9, 0.6, lumiere_g); c.rectangle(x0, -420, 200, 400); c.fill()
        w = 200*(1 - ouv)
        if w > 1:
            c.set_source_rgba(*ETAIN); c.rectangle(x0, -420, w, 400); c.fill()
            c.set_source_rgba(*ETAIN2); c.set_line_width(4)
            for yy in (-320, -220, -120): c.move_to(x0 + 10, yy); c.line_to(x0 + w - 10, yy); c.stroke()
        c.set_source_rgba(0.08, 0.08, 0.09, 1); rrect(c, side*340 - 80, -470, 160, 40, 6); c.fill()
        text(c, nom, side*340, -440, 26, hexc('e8e0cc'), fnt='DejaVu Sans Mono', bold=True)
    c.restore()

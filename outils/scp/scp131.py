"""SCP-131 « Les Yeux sur Roues » / « The Eye Pods », dessines d'apres la description ecrite de l'article : deux creatures
en forme de goutte d'environ 30 cm, un seul grand oeil bleu au milieu du corps, une protuberance en forme de roue a la
base (ils roulent, sans freins). SCP-131-A est orange brule, SCP-131-B jaune moutarde. Ils ne clignent jamais.
Aucune image existante n'est reprise. Source : https://scp-wiki.wikidot.com/scp-131 (CC BY-SA 3.0)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc

COULEURS = {'A': (hexc('c9581c'), hexc('9a3f12'), hexc('e98a4c')),     # orange brule
            'B': (hexc('d6a52a'), hexc('a67c16'), hexc('f0cb63'))}     # jaune moutarde
BLEU, BLEU2 = hexc('2f86e0'), hexc('0f3f7a')

def dessiner(c, cx, fy, s=1.0, t=0.0, qui='A', regard=(0.0, 0.0), panique=0.0, roule=0.0, penche=0.0, oeil=1.0, alpha=1.0):
    """Base (sol) en (cx, fy). s = 1 : ~300 px de haut. regard (dx, dy) entre -1 et 1 ; panique 0 -> 1 : tremblement,
    oeil grand ouvert ; roule : angle de la roue (radians) ; penche : inclinaison (radians, course) ; oeil : 0 -> 1 (taille)."""
    c0, c1, c2 = COULEURS[qui]
    c.save(); c.translate(cx, fy); c.scale(s, s)
    if panique: c.translate(math.sin(t*95)*7*panique, math.cos(t*80)*3*panique)
    # ombre au sol
    c.save(); c.scale(1, 0.2); c.arc(0, 0, 95, 0, 2*math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35*alpha); c.fill()
    # roue
    c.save(); c.translate(0, -34)
    c.set_source_rgba(*hexc('2a2d33')[:3], alpha); c.arc(0, 0, 34, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('5c626d')[:3], alpha); c.arc(0, 0, 18, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('1a1c20')[:3], alpha); c.set_line_width(5)
    for k in range(4):
        a = roule + k*math.pi/2; c.move_to(0, 0); c.line_to(30*math.cos(a), 30*math.sin(a)); c.stroke()
    c.restore()
    c.rotate(penche)
    # corps en goutte (pointe en haut)
    def corps(c, sh, a):
        c.move_to(0, -300)
        c.curve_to(30, -230, 105, -170, 105, -110)
        c.curve_to(105, -50, 60, -40, 0, -40)
        c.curve_to(-60, -40, -105, -50, -105, -110)
        c.curve_to(-105, -170, -30, -230, 0, -300); c.close_path()
        if sh: c.set_source_rgba(0, 0, 0, a*0.8*alpha)
        else:
            g = cairo.LinearGradient(-100, -260, 100, -40)
            g.add_color_stop_rgba(0, *c2[:3], alpha); g.add_color_stop_rgba(0.45, *c0[:3], alpha); g.add_color_stop_rgba(1, *c1[:3], alpha)
            c.set_source(g)
        c.fill()
    shadowed(c, corps, 5, 7)
    c.set_source_rgba(1, 1, 1, 0.35*alpha); c.save(); c.translate(-55, -190); c.rotate(-0.5); c.scale(1, 0.45)
    c.arc(0, 0, 22, 0, 2*math.pi); c.restore(); c.fill()                              # reflet
    # oeil unique (ne cligne jamais)
    R = 58*(1 + 0.12*panique)*oeil
    c.set_source_rgba(0.97, 0.97, 0.95, alpha); c.arc(0, -118, R, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25*alpha); c.set_line_width(4); c.arc(0, -118, R, 0, 2*math.pi); c.stroke()
    dx, dy = regard[0]*R*0.38, regard[1]*R*0.3
    g = cairo.RadialGradient(dx, -118 + dy, 4, dx, -118 + dy, R*0.6)
    g.add_color_stop_rgba(0, *BLEU[:3], alpha); g.add_color_stop_rgba(1, *BLEU2[:3], alpha)
    c.set_source(g); c.arc(dx, -118 + dy, R*0.58, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0.02, 0.02, 0.04, alpha); c.arc(dx, -118 + dy, R*(0.26 - 0.1*panique), 0, 2*math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.9*alpha); c.arc(dx - R*0.18, -118 + dy - R*0.2, R*0.11, 0, 2*math.pi); c.fill()
    c.restore()

def paire(c, cx, fy, s=1.0, t=0.0, ecart=170, **k):
    """Les deux : A (orange) a gauche, B (moutarde) a droite, legerement decales."""
    dessiner(c, cx - ecart*s/2, fy, s, t, 'A', **k)
    dessiner(c, cx + ecart*s/2, fy + 8*s, s*0.94, t + 0.7, 'B', **k)

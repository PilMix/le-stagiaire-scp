"""Planche 5 : maquettes du format DUEL (roue bleue PROTECTEUR vs roue rouge CAUCHEMAR)."""
import sys, os, math, random, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from duel import *
from style_v2 import sous_titre, vignette
from assets import cellule
from PIL import Image

OUT = os.path.dirname(os.path.abspath(__file__))
BL = (['SCP-131', 'SCP-914', 'SCP-999', 'SCP-049'], 2)          # pool protecteurs, cible = 999
RG = (['SCP-173', 'SCP-106', 'SCP-096', 'SCP-3008', 'SCP-049'], 2)  # pool cauchemars, cible = 096

def a1(c, t):  # les deux roues tournent
    ecran_double(c, t, BL, RG, 2 - 3.4, 2 - 5.6, False, False)
def a2(c, t):  # bleue arretee sur 999, rouge tourne encore
    ecran_double(c, t, BL, RG, 2.0, 2 - 1.45, True, False)
def a3(c, t):  # les deux arretees
    ecran_double(c, t, BL, RG, 2.0, 2.0, True, True)
def b(c, t):
    ecran_versus(c, t, 'SCP-999', 'SCP-096', (4, 9)); sous_titre(c, L("SURVIVRAS-TU ?", "WILL YOU SURVIVE?"), ("SURVIVRAS", "SURVIVE"))
def cl(c, t):
    horloge(c, t); sous_titre(c, L("IL EST 3H12.", "IT'S 3:12 AM."), ("3H12.", "3:12"))
def d(c, t):
    couloir_nuit(c, t); brume(c, t, 1150, a=.12)
    SV2.scp096(c, 600, 1080, .36, t=t, rim=hexc('ff6070'))       # tout au fond, devant la porte
    S2.dessiner(c, 330, 1390, .88, pose='fige', expr='peur', regard=(0, -1), t=t, sueur=True, rim=(.75, .85, 1, .9))
    brume(c, t, 1330, a=.10); poussiere(c, t); vignette(c, 540, 900, 1100, .8)
    sous_titre(c, L("TU L'ENTENDS PLEURER.", "YOU HEAR IT CRYING."), ("PLEURER.", "CRYING."))
def e(c, t):
    c.set_source_rgba(*hexc('120a10')); c.paint()
    g = cairo.RadialGradient(540, 700, 50, 540, 700, 1000); g.add_color_stop_rgba(0, .55, .06, .12, .6); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()
    SV2.scp096(c, 560, 3350, 3.0, t=t, rim=hexc('ff4058'))
    poussiere(c, t, 40, 9); vignette(c, 540, 800, 1000, .85)
    sous_titre(c, L("IL T'A VU.", "IT SAW YOU."), ("VU.", "SAW"))
def f(c, t):
    couloir_nuit(c, t, lampe=.4, fond_rouge=.25); brume(c, t, 1200, a=.12)
    SV2.scp096(c, 850, 1330, .58, t=t, rim=hexc('ff4058'))
    S2.dessiner(c, 150, 1330, .55, pose='recule', expr='terreur', t=t, sueur=True, rim=(.6, .85, 1, .9))
    aura(c, 450, 1130, 400, BLEU['acc'], t, .9)
    eclair(c, 520, 1060, 790, 800, BLEU['acc'], t, 1); eclair(c, 540, 1120, 800, 980, BLEU['acc'], t, 2, 7)
    scp999.dessiner(c, 450, 1300, 1.0, t=t, bras=1, etire=.25)
    poussiere(c, t, 60, 4); vignette(c, 540, 900, 1100, .7)
    sous_titre(c, L("TON PROTECTEUR ARRIVE.", "YOUR PROTECTOR ARRIVES."), ("PROTECTEUR", "PROTECTOR"))
def g(c, t):
    def scene(cs, tq):
        cellule(cs, tq, nom="SCP-999")
        scp999.dessiner(cs, 540, 1330, 1.0, t=0, etire=-.3)
        text(cs, "z", 700, 1060, 70, BLANC, fnt='Archivo Black'); text(cs, "z", 750, 990, 54, BLANC, fnt='Archivo Black')
    surf = c.get_target().create_similar(cairo.CONTENT_COLOR_ALPHA, W, H); cs = cairo.Context(surf); scene(cs, t)
    c.set_source_surface(surf, 0, 0); c.paint()
    c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.set_source_rgba(.5, .5, .5, 1); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
    c.set_source_rgba(.15, .6, .3, .22); c.paint()
    for yy in range(0, H, 5): c.set_source_rgba(0, 0, 0, .16); c.rectangle(0, yy, W, 2); c.fill()
    text(c, "CAM-07 · " + L("CELLULE 999", "CELL 999"), 60, 200, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='l', bold=True)
    text(c, "03:12:07", 1020, 200, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='r', bold=True)
    c.set_source_rgba(*RED); c.arc(80, 260, 14, 0, 2*math.pi); c.fill()
    text(c, "REC", 105, 274, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='l', bold=True)
    sous_titre(c, L("ALORS… QUI ÉTAIT-CE ?", "THEN… WHO WAS IT?"), ("QUI", "WHO"))

PLANS = [('1 roues', a1, .3), ('2 bleue', a2, .5), ('3 rouge', a3, .5), ('4 duel', b, .5), ('5 heure', cl, .2),
         ('6 couloir', d, 1.0), ('7 096', e, .4), ('8 protecteur', f, .6), ('9 chute', g, .3)]

ims = []
for nom, fn, t in PLANS:
    a = image(fn, t); im = Image.fromarray(a[..., [2, 1, 0]]); im.save(f"{OUT}/p5_{nom.split()[0]}.png"); ims.append(im)
pl = Image.new('RGB', (3*360 + 40, 3*640 + 40), (20, 20, 20))
for i, im in enumerate(ims):
    pl.paste(im.resize((360, 640)), (10 + (i % 3)*370, 10 + (i // 3)*650))
pl.save(f"{OUT}/planche5_duel.png"); print("ok")

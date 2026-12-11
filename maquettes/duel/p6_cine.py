"""Planche 6 : format DUEL, scenes du recit en rendu « cinema » (lumieres, brume, halo, etalonnage)."""
import sys, os, math, random, cairo, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from duel import *
from cine import rendu, point, cone, poussiere_eclairee
from style_v2 import sous_titre, cafe
from assets import cellule
from PIL import Image

OUT = os.path.dirname(os.path.abspath(__file__))
R_ = (1, .12, .15); FROID = (.72, .84, 1); BLEU_L = (.25, .62, 1); VERT = (.3, 1, .55)
BL = (['SCP-131', 'SCP-914', 'SCP-999', 'SCP-049'], 2)
RG = (['SCP-173', 'SCP-106', 'SCP-096', 'SCP-3008', 'SCP-049'], 2)
rien = lambda c, t: None

def st(txt, rouges, t0=-9.0):
    """Sous-titre qui apparait a t0 avec un petit « pop »."""
    def f(c, t):
        if t < t0: return
        k = clamp((t - t0)/.09); sous_titre(c, txt, rouges, sc=1.18 - .18*k)
    return f

def plat(fn, ui=None):
    """Ecrans graphiques (roues, duel) : pas d'eclairage, juste halo + etalonnage."""
    return lambda t: rendu(t, [(fn, 0, False)], rien, ambiance=(1, 1, 1), gain=1.0, bloom=.55, seuil=.62,
                           teinte_ombres=(.0, .01, .04), aberr=1, ui=ui)

# ====================================================================== decors (albedo)
def couloir_alb(c, t, fond=True):
    c.set_source_rgba(*hexc('4a5262')); c.paint()                                         # plafond
    c.set_source_rgba(*hexc('707a8c')); c.move_to(0, 0); c.line_to(400, 560); c.line_to(400, 1080); c.line_to(0, 1920); c.fill()
    c.set_source_rgba(*hexc('66708a')); c.move_to(W, 0); c.line_to(680, 560); c.line_to(680, 1080); c.line_to(W, 1920); c.fill()
    c.set_source_rgba(*hexc('3c4250')); c.move_to(0, 1920); c.line_to(400, 1080); c.line_to(680, 1080); c.line_to(W, 1920); c.fill()
    c.set_source_rgba(0, 0, 0, .35); c.set_line_width(3)
    for k in range(1, 12):                                                                # carrelage du sol
        u = (k/12)**1.8; y = 1080 + (1920 - 1080)*u; xl = 400 - 400*u; xr = 680 + 400*u
        c.move_to(xl, y); c.line_to(xr, y); c.stroke()
    for k in range(-6, 7):
        c.move_to(540 + k*23, 1080); c.line_to(540 + k*190, 1920); c.stroke()
    for sd in (-1, 1):                                                                    # plinthes rayees + portes laterales
        for k, u in enumerate((.12, .38, .62)):
            z = 1 - u; x0 = 540 + sd*(140 + 400*z); x1 = 540 + sd*(140 + 400*(z - .16))
            ytop0, ybot0 = 560*(1 - z) + 0*z, 1080 + 840*z
            yt0 = 560 - 560*z + 120*z; yb0 = 1080 + 840*z - 40*z
            yt1 = 560 - 560*(z - .16) + 120*(z - .16); yb1 = 1080 + 840*(z - .16) - 40*(z - .16)
            c.set_source_rgba(*hexc('2a303c')); c.move_to(x0, yt0 + 200*z); c.line_to(x1, yt1 + 200*(z - .16)); c.line_to(x1, yb1); c.line_to(x0, yb0); c.fill()
            c.set_source_rgba(*hexc('d8dce4')); px = (x0 + x1)/2; py = yt0 + 200*z - 50*z
            c.rectangle(px - 40*z, py, 80*z, 26*z); c.fill()
    c.set_source_rgba(*hexc('59606e')); c.set_line_width(14)                              # tuyaux au plafond
    for dx in (-60, -30):
        c.move_to(0, 120 + dx); c.line_to(400, 560 + dx*.25); c.stroke()
    c.set_source_rgba(*hexc('1c2028')); c.rectangle(440, 700, 200, 380); c.fill()        # porte du fond
    hazard(c, 440, 700, 22, 380); hazard(c, 618, 700, 22, 380)
    if fond:
        c.set_source_rgba(*hexc('e9ecf0')); c.rectangle(470, 300, 140, 26); c.fill()     # boitier du neon

def neon_flick(t): return 1 if (int(t*9) % 11) else .3

def scene_horloge(zoom=None, t_st=-9.0):
    def mur(c, t):
        c.set_source_rgba(*hexc('5d6678')); c.paint()
        c.set_source_rgba(0, 0, 0, .25); c.set_line_width(4)
        for x in range(0, W, 180): c.move_to(x, 0); c.line_to(x, 1150); c.stroke()
        c.set_source_rgba(*hexc('22262e')); rrect(c, 70, 380, 380, 260, 16); c.fill(); rrect(c, 90, 680, 300, 200, 14); c.fill()   # ecrans
        c.save(); c.translate(800, 560); c.rotate(.03)                                        # affiche de la Fondation
        c.set_source_rgba(*YEL); c.rectangle(-130, -170, 260, 340); c.fill()
        c.set_source_rgba(*INK); c.rectangle(-130, -170, 260, 60); c.fill()
        text(c, L("CONSIGNE", "NOTICE"), 0, -128, 36, YEL, fnt='Archivo Black')
        for i in range(5): c.set_source_rgba(*INK); c.rectangle(-100, -70 + i*44, 200 - (i % 2)*60, 16); c.fill()
        c.restore()
    def bureau(c, t):
        c.set_source_rgba(*hexc('6a5444')); c.move_to(-200, 1920); c.line_to(140, 1130); c.line_to(940, 1130); c.line_to(1280, 1920); c.fill()
        c.set_source_rgba(*hexc('8b7260')); c.rectangle(0, 1120, W, 18); c.fill()
        for (x, y, a) in ((230, 1500, -.2), (300, 1560, .1)):
            c.save(); c.translate(x, y); c.rotate(a); c.set_source_rgba(*hexc('e9e4d8')); c.rectangle(-150, -100, 300, 200); c.fill()
            c.set_source_rgba(.3, .3, .3, 1)
            for i in range(6): c.rectangle(-120, -70 + i*26, 220, 6); c.fill()
            c.restore()
        cafe(c, 860, 1480, .42)
        c.set_source_rgba(*hexc('3a4152')); rrect(c, 230, 830, 620, 380, 40); c.fill()          # reveil
        c.set_source_rgba(*hexc('4c5568')); rrect(c, 230, 830, 620, 46, 22); c.fill()
        c.set_source_rgba(*hexc('07080b')); rrect(c, 280, 900, 520, 240, 24); c.fill()
    def lum(c, t):
        point(c, 540, 1010, 760, R_, .55)
        point(c, 240, 520, 420, (.3, .8, .9), .55)
        for i in range(5):                                                       # lumiere de lune a travers des stores
            c.save(); c.translate(980, 160 + i*90); c.rotate(.45)
            c.set_source_rgba(.45, .55, 1, .45); c.rectangle(-520, 0, 640, 38); c.fill(); c.restore()
    def vol(c, t):
        point(c, 540, 1010, 520, R_, .28)
        cone(c, 1080, 200, 120, 640, 1100, 600, (.5, .6, 1), .10, 0)
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - math.hypot(x - 540, y - 1000)/600), (1, .5, .5), 90, 6, .8)
    def emi(c, t):
        on = int(t*2) % 2 == 0; h = "03:12" if on else "03 12"
        text(c, h, 540, 1080, 190, hexc('ff2a3a'), fnt='DejaVu Sans Mono', bold=True)
        c.set_source_rgba(.08, .3, .34, .95); rrect(c, 90, 400, 340, 220, 10); c.fill()
        c.set_source_rgba(.5, 1, .9, .25)
        for y in range(410, 620, 8): c.rectangle(95, y, 330, 2); c.fill()
        text(c, "CAM-07", 130, 450, 30, hexc('a0ffe0'), fnt='DejaVu Sans Mono', align='l', bold=True)
    ui = st(L("IL EST 3H12.", "IT'S 3:12 AM."), ("3H12.", "3:12"), t_st)
    return lambda t: rendu(t, [(mur, 8), (bureau, 0)], lum, ambiance=(.03, .035, .06), volumes=vol, emissif=emi, ui=ui,
                           teinte_ombres=(.02, .05, .12), seuil=.65, zoom=zoom)

def scene_couloir(zoom=None, t_st=-9.0):
    def fond(c, t):
        couloir_alb(c, t); point(c, 600, 1082, 80, (0, 0, 0), .7, ry=14); SV2.scp096(c, 600, 1080, .36, t=t, rim=hexc('ff6070'))
    def avant(c, t):
        point(c, 340, 1392, 230, (0, 0, 0), .8, ry=34)
        S2.dessiner(c, 330, 1390, .88, pose='fige', expr='peur', regard=(1, -1), t=t, sueur=True, rim=(.8, .9, 1, 1))
    def lum(c, t):
        f = neon_flick(t); pul = .65 + .35*math.sin(t*5)
        cone(c, 540, 320, 160, 540, 1800, 1200, FROID, .42*f, .12*f)
        point(c, 330, 1050, 560, FROID, .22*f)
        point(c, 540, 700, 560, R_, .95*pul); point(c, 560, 1090, 420, R_, .8*pul, ry=110)
        point(c, 120, 640, 300, VERT, .55)
    def vol(c, t):
        f = neon_flick(t); pul = .65 + .35*math.sin(t*5)
        cone(c, 540, 325, 130, 540, 1700, 900, FROID, .16*f, 0)
        point(c, 560, 760, 380, R_, .35*pul)
        cone(c, 560, 1085, 70, 560, 1500, 160, R_, .22*pul, 0)           # reflet du gyrophare sur le sol mouille
        cone(c, 540, 1400, 300, 540, 1900, 700, FROID, .10*f, 0)
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - abs(x - 540)/(80 + (y - 320)*.38)) if y > 320 else 0, FROID, 110, 3, .9*f)
    def emi(c, t):
        f = neon_flick(t)
        c.set_source_rgba(.9, .96, 1, f); c.rectangle(474, 304, 132, 18); c.fill()
        c.set_source_rgba(1, .15, .2, .7 + .3*math.sin(t*5)); c.arc(540, 680, 13, 0, 2*math.pi); c.fill()
        c.set_source_rgba(.1, .5, .25, 1); rrect(c, 60, 610, 130, 50, 6); c.fill()
        text(c, L("SORTIE", "EXIT"), 125, 648, 32, hexc('c8ffd8'), fnt='Archivo Black')
    ui = st(L("TU L'ENTENDS PLEURER.", "YOU HEAR IT CRYING."), ("PLEURER.", "CRYING."), t_st)
    return lambda t: rendu(t, [(fond, 3), (avant, 0, False)], lum, ambiance=(.04, .045, .07), volumes=vol, emissif=emi, ui=ui, bloom=.6, seuil=.72, zoom=zoom)

def scene_096(zoom=None, t_st=-9.0):
    def fond(c, t):
        c.set_source_rgba(*hexc('4a4650')); c.paint()
    def bete(c, t):
        SV2.scp096(c, 560, 3350, 3.0, t=t, rim=hexc('ff4058'))
    def lum(c, t):
        point(c, 1000, 1800, 1100, R_, .62); point(c, 80, 300, 1100, (.55, .65, 1), .55)
    def vol(c, t):
        point(c, 900, 1600, 800, R_, .18)
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - math.hypot(x - 960, y - 1750)/1300), (1, .45, .45), 80, 9, .7)
    ui = st(L("IL T'A VU.", "IT SAW YOU."), ("VU.", "SAW"), t_st)
    return lambda t: rendu(t, [(fond, 10), (bete, 0, False)], lum, ambiance=(.02, .015, .025), volumes=vol, ui=ui,
                           aberr=5, secousse=6, teinte_ombres=(.06, .0, .02), seuil=.7, zoom=zoom)

def scene_protecteur(zoom=None, t_st=-9.0):
    def fond(c, t):
        couloir_alb(c, t)
    def persos(c, t):
        for (x, w_) in ((850, 110), (150, 120), (450, 260)): point(c, x, 1332, w_, (0, 0, 0), .75, ry=26)
        SV2.scp096(c, 850, 1330, .58, t=t, rim=hexc('ff4058'))
        S2.dessiner(c, 150, 1330, .55, pose='recule', expr='terreur', t=t, sueur=True, rim=(.6, .85, 1, 1))
        scp999.dessiner(c, 450, 1300, 1.0, t=t, bras=1, etire=.25)
    def lum(c, t):
        pul = .85 + .15*math.sin(t*9)
        point(c, 450, 1050, 950, BLEU_L, .5*pul); point(c, 450, 1310, 600, BLEU_L, .45, ry=160)
        point(c, 870, 950, 650, R_, .75 + .2*math.sin(t*5))
    def vol(c, t):
        point(c, 450, 1080, 560, BLEU_L, .32)
        point(c, 870, 950, 420, R_, .25)
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - math.hypot(x - 450, y - 1150)/700), (.6, .85, 1), 140, 8, 1)
    def emi(c, t):
        eclair(c, 540, 1060, 800, 800, BLEU['acc'], t, 1); eclair(c, 560, 1120, 820, 980, BLEU['acc'], t, 2, 7)
        r = random.Random(int(t*15))
        for _ in range(25):
            a = r.uniform(0, 2*math.pi); d = r.uniform(150, 330)
            c.set_source_rgba(.7, .9, 1, r.uniform(.4, 1)); c.arc(450 + d*math.cos(a), 1150 + d*math.sin(a)*.8, r.uniform(2, 5), 0, 2*math.pi); c.fill()
    ui = st(L("TON PROTECTEUR ARRIVE.", "YOUR PROTECTOR ARRIVES."), ("PROTECTEUR", "PROTECTOR"), t_st)
    return lambda t: rendu(t, [(fond, 4), (persos, 0, False)], lum, ambiance=(.03, .03, .05), volumes=vol, emissif=emi, ui=ui,
                           bloom=.9, seuil=.68, zoom=zoom)

def scene_chute(zoom=None, t_st=-9.0):
    def sc(c, t):
        cellule(c, t, nom="SCP-999"); scp999.dessiner(c, 540, 1330, 1.0, t=0, etire=-.3)
    def lum(c, t):
        point(c, 540, 700, 1100, (.85, 1, .85), .9); point(c, 540, 1300, 500, (.9, 1, .9), .5, ry=140)
    def ui(c, t):
        c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.set_source_rgba(.5, .5, .5, 1); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
        c.set_source_rgba(.15, .6, .3, .25); c.paint()
        for yy in range(0, H, 5): c.set_source_rgba(0, 0, 0, .18); c.rectangle(0, yy, W, 2); c.fill()
        r = random.Random(int(t*8)); yb = r.randint(0, H); c.set_source_rgba(1, 1, 1, .07); c.rectangle(0, yb, W, 50); c.fill()
        for zz, s in ((700, 70), (750, 54)): text(c, "z", zz, 1060 - (zz - 700)*1.4, s, hexc('e8ffe8'), fnt='Archivo Black')
        text(c, "CAM-07 · " + L("CELLULE 999", "CELL 999"), 60, 200, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='l', bold=True)
        text(c, "03:12:07", 1020, 200, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='r', bold=True)
        c.set_source_rgba(*RED); c.arc(80, 260, 14, 0, 2*math.pi); c.fill()
        text(c, "REC", 105, 274, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='l', bold=True)
        st(L("ALORS… QUI ÉTAIT-CE ?", "THEN… WHO WAS IT?"), ("QUI", "WHO"), t_st)(c, t)
    return lambda t: rendu(t, [(sc, 0)], lum, ambiance=(.08, .1, .08), ui=ui, bloom=.5, aberr=3, zoom=zoom)

def a1(c, t): ecran_double(c, t, BL, RG, 2 - 3.4, 2 - 5.6, False, False)
def a2(c, t): ecran_double(c, t, BL, RG, 2.0, 2 - 1.45, True, False)
def a3(c, t): ecran_double(c, t, BL, RG, 2.0, 2.0, True, True)
def vs(c, t): ecran_versus(c, t, 'SCP-999', 'SCP-096', (4, 9))
ui_vs = lambda c, t: sous_titre(c, L("SURVIVRAS-TU ?", "WILL YOU SURVIVE?"), ("SURVIVRAS", "SURVIVE"))

PLANS = [('1', plat(a1), .3), ('2', plat(a2), .5), ('3', plat(a3), .5), ('4', plat(vs, ui_vs), .5), ('5', scene_horloge(), .2),
         ('6', scene_couloir(), 1.0), ('7', scene_096(), .4), ('8', scene_protecteur(), .6), ('9', scene_chute(), .3)]

if __name__ == '__main__':
    ims = []
    for nom, fn, t in PLANS:
        t0 = time.time(); a = fn(t); print(nom, f"{time.time() - t0:.2f}s")
        im = Image.fromarray(a[..., [2, 1, 0]]); im.save(f"{OUT}/p6_{nom}.png"); ims.append(im)
    pl = Image.new('RGB', (3*360 + 40, 3*640 + 40), (20, 20, 20))
    for i, im in enumerate(ims): pl.paste(im.resize((360, 640), Image.LANCZOS), (10 + (i % 3)*370, 10 + (i // 3)*650))
    pl.save(f"{OUT}/planche6_cine.png"); print("ok")

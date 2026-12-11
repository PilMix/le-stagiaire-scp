"""Style « duel » (maquette du 11/12/2026) : roue bleue PROTECTEUR contre roue rouge CAUCHEMAR, carte face-a-face,
recit a la 2e personne dans une ambiance nuit (brume, particules, lumiere de bord), chute finale.
Reference de structure : @nightmarespin / @curseroulette (aucun dessin, nom ou decor repris)."""
import sys, math, random, cairo, numpy as np
sys.path.insert(0, '/home/depinfo/le-stagiaire-scp/outils')
from scp_lib import *
import scp_lib as _sl
import stagiaire_v2 as S2
from scp import v2 as SV2
from scp import scp999, scp049, scp914, scp3008, scp131

BLEU = dict(fond0=hexc('050b1c'), fond1=hexc('0f2f6e'), acc=hexc('4fb3ff'), clair=hexc('bfe4ff'), sombre=hexc('0a1838'))
ROUGE = dict(fond0=hexc('1a0306'), fond1=hexc('6e0f1c'), acc=hexc('ff3d55'), clair=hexc('ffc2c9'), sombre=hexc('2a060c'))

# ===================================================================== portraits (rendus une fois, recadres)
_PORTRAITS = {}
FIGS = {
    'SCP-999':  (lambda c, x, y: scp999.dessiner(c, x, y, 1.6), 'SUR'),
    'SCP-131':  (lambda c, x, y: scp131.dessiner(c, x, y, 2.2), 'SUR'),
    'SCP-914':  (lambda c, x, y: scp914.dessiner(c, x, y, 1.0), 'SUR'),
    'SCP-049':  (lambda c, x, y: scp049.dessiner(c, x, y, 1.0), 'EUCLIDE'),
    'SCP-096':  (lambda c, x, y: SV2.scp096(c, x, y, 1.0, rim=hexc('ffb3bd')), 'EUCLIDE'),
    'SCP-173':  (lambda c, x, y: SV2.scp173(c, x, y, 1.0, rim=hexc('ffb3bd')), 'EUCLIDE'),
    'SCP-106':  (lambda c, x, y: SV2.scp106(c, x, y, 1.1), 'KETER'),
    'SCP-3008': (lambda c, x, y: scp3008.dessiner(c, x, y, 1.0), 'EUCLIDE'),
}
SURNOMS = {'SCP-999': L("LA GELÉE CHATOUILLEUSE", "THE TICKLE MONSTER"), 'SCP-096': L("LE TIMIDE", "THE SHY GUY"),
           'SCP-173': L("LA SCULPTURE", "THE SCULPTURE"), 'SCP-106': L("LE VIEIL HOMME", "THE OLD MAN"),
           'SCP-049': L("LE DOCTEUR PESTE", "THE PLAGUE DOCTOR"), 'SCP-131': L("LES YEUX-GOUTTES", "THE EYE PODS"),
           'SCP-914': L("LA MACHINE", "THE CLOCKWORKS"), 'SCP-3008': L("LE MAGASIN SANS FIN", "THE ENDLESS STORE")}

def portrait(nom):
    """(surface, bbox) du SCP dessine en pied sur fond transparent ; bbox = (x0, y0, x1, y1) de l'encre."""
    if nom in _PORTRAITS: return _PORTRAITS[nom]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1400, 1500); c = cairo.Context(s)
    FIGS[nom][0](c, 700, 1400); s.flush()
    a = np.ndarray((1500, 1400, 4), np.uint8, s.get_data())[..., 3]
    ys, xs = np.nonzero(a > 20)
    _PORTRAITS[nom] = (s, (xs.min(), ys.min(), xs.max(), ys.max())); return _PORTRAITS[nom]

def _arche(c, x, y, w, h):
    r = w/2
    c.new_sub_path(); c.move_to(x, y + h - 14); c.line_to(x, y + r); c.arc(x + r, y + r, r, math.pi, 2*math.pi)
    c.line_to(x + w, y + h - 14); c.arc(x + w - 14, y + h - 14, 14, 0, math.pi/2); c.arc(x + 14, y + h - 14, 14, math.pi/2, math.pi)
    c.close_path()

def carte(c, cx, cy, nom, th, w=270, h=390, lit=1.0, mystere=False, num=None, etoiles=None):
    """Carte en arche : cadre metal, fond eclaire, portrait recadre (haut du corps), plaque du nom."""
    x, y = cx - w/2, cy - h/2
    c.save()
    # cadre
    g = cairo.LinearGradient(x, y, x + w, y + h)
    g.add_color_stop_rgba(0, *col(th['clair'], a=1)[:3], 1); g.add_color_stop_rgba(.5, *col(th['acc'], k=.55)[:3], 1)
    g.add_color_stop_rgba(1, *col(th['clair'], k=.8)[:3], 1)
    _arche(c, x - 9, y - 9, w + 18, h + 18); c.set_source(g); c.fill()
    # fond
    _arche(c, x, y, w, h); c.save(); c.clip()
    g = cairo.RadialGradient(cx, cy - h*.12, 10, cx, cy, h*.75)
    g.add_color_stop_rgba(0, *col(th['acc'], k=.75)[:3], 1); g.add_color_stop_rgba(1, *th['sombre'][:3], 1)
    c.set_source(g); c.paint()
    for i in range(-6, 7):                                       # rayons derriere le portrait
        c.set_source_rgba(1, 1, 1, .035); c.move_to(cx, cy - h*.15)
        c.line_to(cx + i*80 - 30, y + h + 40); c.line_to(cx + i*80 + 30, y + h + 40); c.close_path(); c.fill()
    if mystere:
        c.set_source_rgba(.01, .01, .02, 1); c.arc(cx, cy - 20, w*.24, 0, 2*math.pi); c.fill()
        c.move_to(cx - w*.42, y + h); c.curve_to(cx - w*.35, cy + 40, cx + w*.35, cy + 40, cx + w*.42, y + h); c.fill()
        text(c, "?", cx, cy + 10, 140, col(th['clair'], a=.85), fnt='Anton')
    else:
        s, (bx0, by0, bx1, by1) = portrait(nom)
        bw, bh = bx1 - bx0, by1 - by0
        k = min(h*1.25/bh, w*1.05/bw)
        top = y + h*.16 if bh*k > h*.8 else y + h*.80 - bh*k
        c.translate(cx, top); c.scale(k, k); c.translate(-(bx0 + bx1)/2, -by0)
        c.set_source_surface(s, 0, 0); c.paint()
    c.restore()
    # plaque
    c.set_source_rgba(.02, .02, .04, .92); c.rectangle(x, y + h - 64, w, 64); c.fill()
    c.set_source_rgba(*th['acc']); c.rectangle(x, y + h - 66, w, 4); c.fill()
    lab = "SCP-???" if mystere else nom
    text(c, lab, cx, y + h - 18, 40, BLANC, fnt='Archivo Black')
    if num is not None:                                             # pastille du numero en haut
        c.set_source_rgba(.02, .02, .04, .9); c.arc(cx, y + 34, 26, 0, 2*math.pi); c.fill()
        text(c, str(num), cx, y + 46, 30, th['clair'], fnt='Anton')
    if etoiles is not None:
        c.set_source_rgba(.02, .02, .04, .85); rrect(c, cx - 70, y + 14, 140, 48, 24); c.fill()
        etoile(c, cx - 34, y + 38, 15); text(c, str(etoiles), cx + 22, y + 51, 36, YEL, fnt='Archivo Black')
    if lit < 1: c.set_source_rgba(.01, .015, .03, 1 - lit); _arche(c, x - 10, y - 10, w + 20, h + 20); c.fill()
    c.restore()

def etoile(c, x, y, r, coul=YEL):
    c.move_to(x, y - r)
    for k in range(1, 10):
        a = -math.pi/2 + k*math.pi/5; rr = r if k % 2 == 0 else r*.45; c.line_to(x + rr*math.cos(a), y + rr*math.sin(a))
    c.close_path(); c.set_source_rgba(*coul); c.fill()

# ===================================================================== decors
def fond_radar(c, y0, y1, th, cx=540, cy=None, t=0.0):
    cy = cy if cy is not None else (y0 + y1)/2
    c.save(); c.rectangle(0, y0, W, y1 - y0); c.clip()
    g = cairo.RadialGradient(cx, cy, 30, cx, cy, 900)
    g.add_color_stop_rgba(0, *th['fond1'][:3], 1); g.add_color_stop_rgba(1, *th['fond0'][:3], 1); c.set_source(g); c.paint()
    c.set_line_width(2)
    for r in (180, 330, 480, 650, 850):
        c.set_source_rgba(*th['acc'][:3], .10); c.arc(cx, cy, r, 0, 2*math.pi); c.stroke()
    for i in range(24):
        a = i*math.pi/12 + t*.05
        c.set_source_rgba(*th['acc'][:3], .06); c.move_to(cx + 120*math.cos(a), cy + 120*math.sin(a))
        c.line_to(cx + 1400*math.cos(a), cy + 1400*math.sin(a)); c.stroke()
    rnd = random.Random(int(y0))                                     # poussieres lumineuses
    for _ in range(40):
        px, py = rnd.uniform(0, W), rnd.uniform(y0, y1); py = y0 + (py - y0 - t*30*rnd.uniform(.5, 1.5)) % (y1 - y0)
        c.set_source_rgba(*th['clair'][:3], rnd.uniform(.1, .45)); c.arc(px, py, rnd.uniform(1.5, 4), 0, 2*math.pi); c.fill()
    c.restore()

def neon(c, s, x, y, size, th, fnt='Anton', coeur=BLANC):
    """Titre neon : halo de la couleur du theme + coeur blanc."""
    font(c, fnt, size); e = c.text_extents(s); xx = x - (e.width/2 + e.x_bearing)
    for lw, a in ((46, .07), (30, .10), (18, .16), (10, .35)):
        c.move_to(xx, y); c.text_path(s); c.set_source_rgba(*th['acc'][:3], a); c.set_line_width(lw)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(xx, y); c.text_path(s); c.set_source_rgba(*th['acc']); c.set_line_width(6); c.stroke_preserve()
    c.set_source_rgba(*coeur); c.fill()

def bouclier(c, x, y, th, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_width(4); c.set_source_rgba(*th['acc'][:3], .7)
    c.move_to(0, -26); c.line_to(22, -18); c.line_to(20, 6); c.curve_to(16, 18, 6, 24, 0, 28); c.curve_to(-6, 24, -16, 18, -20, 6)
    c.line_to(-22, -18); c.close_path(); c.stroke(); c.arc(0, 0, 7, 0, 2*math.pi); c.stroke(); c.restore()

def titre_roue(c, y, petit, grand, th):
    text(c, petit, 540, y, 34, th['clair'], fnt='Archivo Black')
    neon(c, grand, 540, y + 118, 112, th)
    bouclier(c, 220, y + 70, th); bouclier(c, 860, y + 70, th)

def badge_vs(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for r, a in ((90, .10), (74, .2)):
        c.set_source_rgba(1, 1, 1, a); c.arc(0, 0, r, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*INK); c.arc(0, 0, 60, 0, 2*math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(7); c.arc(0, 0, 60, 0, 2*math.pi); c.stroke()
    text(c, "VS", 0, 24, 66, BLANC, fnt='Anton'); c.restore()

# ===================================================================== roue
ESP = 300
def roue(c, cy, th, noms, cible, p, arrete=False, t=0.0, fleche=1):
    """Bande sans fin de cartes ; la carte la plus proche du centre est devant (profondeur). cible : indice gagnant."""
    base = int(math.floor(p)); items = []
    for i in range(base - 3, base + 5): items.append((abs(i - p), i))
    for d, i in sorted(items, reverse=True):
        autres = [n for n in noms if n != noms[cible]]
        nom = noms[cible] if i == cible else autres[i % len(autres)]
        sc = 1 - .17*min(d, 2.2); x = 540 + (i - p)*ESP*(1 - .05*min(d, 2))
        c.save(); c.translate(x, cy); c.scale(sc, sc)
        if d < 1:
            c.set_source_rgba(0, 0, 0, .55*(1 - d)); _arche(c, -135 + 16, -195 + 22, 270, 390); c.fill()
        carte(c, 0, 0, nom, th, lit=1 - .55*min(d, 1.4)/1.4, mystere=(i == cible and not arrete), num=(i*7) % 40 + 1)
        c.restore()
    # cadre de selection fixe + triangles
    c.set_source_rgba(*th['acc']); c.set_line_width(8)
    x0, x1, y0, y1, Lg = 540 - 160, 540 + 160, cy - 222, cy + 222, 54
    for (x, y, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        c.move_to(x, y + dy*Lg); c.line_to(x, y); c.line_to(x + dx*Lg, y); c.stroke()
    for sd in (fleche,):
        yy = cy + sd*248; c.move_to(540, yy - sd*14); c.line_to(526, yy + sd*6); c.line_to(554, yy + sd*6); c.close_path(); c.fill()

def pos_roue(t, t0, t1, cible, tours=14):
    """Position de la bande : demarre a cible - tours, ralentit et s'arrete sur cible a t1."""
    u = seg(t, t0, t1); return cible - tours*(1 - u)**3

# ===================================================================== ecrans
SEP = 800
def ecran_double(c, t, bleu, rouge, pb, pr, stop_b, stop_r, legende=None):
    fond_radar(c, 0, SEP, BLEU, cy=430, t=t); fond_radar(c, SEP, H, ROUGE, cy=1170, t=t)
    g = cairo.LinearGradient(0, SEP - 30, 0, SEP + 30)                 # liseré de separation
    g.add_color_stop_rgba(0, *BLEU['acc'][:3], 0); g.add_color_stop_rgba(.5, 1, 1, 1, .8); g.add_color_stop_rgba(1, *ROUGE['acc'][:3], 0)
    c.set_source(g); c.rectangle(0, SEP - 30, W, 60); c.fill()
    titre_roue(c, 170, L("LA ROUE BLEUE", "THE BLUE WHEEL"), L("PROTECTEUR", "PROTECTOR"), BLEU)
    c.save(); c.translate(540, 532); c.scale(.86, .86); c.translate(-540, -532)
    roue(c, 532, BLEU, bleu[0], bleu[1], pb, stop_b, t, fleche=-1); c.restore()
    titre_roue(c, 892, L("LA ROUE ROUGE", "THE RED WHEEL"), L("CAUCHEMAR", "NIGHTMARE"), ROUGE)
    roue(c, 1268, ROUGE, rouge[0], rouge[1], pr, stop_r, t, fleche=1)
    badge_vs(c, 540, SEP, .72)
    if legende: from_style_sous_titre(c, *legende)

def ecran_versus(c, t, prot, cauch, etoiles=(4, 9), u=1.0):
    """Les deux cartes face a face ; u 0 -> 1 : entree des cartes."""
    c.set_source_rgba(*BLEU['fond0']); c.paint()
    c.save(); c.move_to(0, 0); c.line_to(W, 0); c.line_to(W, 760); c.line_to(0, 1160); c.close_path(); c.clip()
    fond_radar(c, 0, H, BLEU, cx=260, cy=700, t=t); c.restore()
    c.save(); c.move_to(0, 1160); c.line_to(W, 760); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.clip()
    fond_radar(c, 0, H, ROUGE, cx=820, cy=1100, t=t); c.restore()
    c.set_source_rgba(1, 1, 1, .85); c.set_line_width(6); c.move_to(0, 1160); c.line_to(W, 760); c.stroke()
    neon(c, L("LE DUEL", "THE DUEL"), 540, 290, 130, dict(acc=YEL))
    e = eout(u)
    for (nom, th, x, lab, et, sd) in ((prot, BLEU, 280, L("PROTECTEUR", "PROTECTOR"), etoiles[0], -1),
                                      (cauch, ROUGE, 800, L("CAUCHEMAR", "NIGHTMARE"), etoiles[1], 1)):
        xx = x + sd*600*(1 - e)
        c.save(); c.translate(xx, 0)
        text(c, lab, 0, 470, 44, th['acc'], fnt='Archivo Black', stroke=8)
        g = cairo.RadialGradient(0, 800, 20, 0, 800, 330); g.add_color_stop_rgba(0, *th['acc'][:3], .45); g.add_color_stop_rgba(1, *th['acc'][:3], 0)
        c.set_source(g); c.arc(0, 800, 330, 0, 2*math.pi); c.fill()
        carte(c, 0, 790, nom, th, w=350, h=520, etoiles=et)
        s = SURNOMS[nom]; sz = 72; font(c, 'Anton', sz)
        while c.text_extents(s).width > 400: sz -= 2; font(c, 'Anton', sz)
        text(c, s, 0, 1170, sz, BLANC, fnt='Anton', stroke=10)
        c.restore()
    badge_vs(c, 540, 790, 1.1)

def from_style_sous_titre(c, mots, rouges=(), y=1420):
    sys.path.insert(0, '/home/depinfo/le-stagiaire-scp/outils')
    from style_v2 import sous_titre
    sous_titre(c, mots, rouges, y)

# ===================================================================== ambiance nuit (recit)
NUIT = dict(ciel=hexc('1b2233'), mur=hexc('262f42'), mur2=hexc('1e2636'), sol=hexc('151b27'), brume=(0.65, 0.72, 0.85))

def brume(c, t, y, ep=120, a=.10, v=20):
    for k in range(3):
        yy = y + k*ep*.6; dx = (t*v*(1 + k*.4) + k*300) % 1600 - 300
        for j in range(-1, 2):
            c.save(); c.translate(dx + j*1600 - 400, yy); c.scale(1, .18)
            g = cairo.RadialGradient(400, 0, 20, 400, 0, 700); g.add_color_stop_rgba(0, *NUIT['brume'], a); g.add_color_stop_rgba(1, *NUIT['brume'], 0)
            c.set_source(g); c.arc(400, 0, 700, 0, 2*math.pi); c.fill(); c.restore()

def poussiere(c, t, n=50, graine=3, a=.35):
    r = random.Random(graine)
    for _ in range(n):
        x0, y0, v = r.uniform(0, W), r.uniform(0, H), r.uniform(10, 40)
        x = (x0 + math.sin(t*.7 + x0)*20) % W; y = (y0 + t*v) % H
        c.set_source_rgba(1, 1, 1, r.uniform(.08, a)); c.arc(x, y, r.uniform(1.5, 3.5), 0, 2*math.pi); c.fill()

def couloir_nuit(c, t, lampe=1.0, fond_rouge=0.0):
    """Couloir du Site-19 la nuit : perspective, neon qui gresille, brume au sol, porte au fond."""
    c.set_source_rgba(*NUIT['ciel']); c.paint()
    vx, vy = 540, 820
    c.set_source_rgba(*NUIT['mur']); c.move_to(0, 0); c.line_to(400, 560); c.line_to(400, 1080); c.line_to(0, 1920); c.fill()
    c.move_to(W, 0); c.line_to(680, 560); c.line_to(680, 1080); c.line_to(W, 1920); c.fill()
    c.set_source_rgba(*NUIT['sol']); c.move_to(0, 1920); c.line_to(400, 1080); c.line_to(680, 1080); c.line_to(W, 1920); c.fill()
    c.set_source_rgba(*NUIT['mur2']); c.move_to(0, 0); c.line_to(400, 560); c.line_to(680, 560); c.line_to(W, 0); c.fill()
    for k in range(1, 6):                                          # joints muraux / portes laterales
        z = 1/(1 + k*.55); xl = 540 - 540*z - (140*(1 - z));
        c.set_source_rgba(0, 0, 0, .25); c.set_line_width(4)
        for sd in (-1, 1):
            xx = 540 + sd*(540*z + 140*(1 - z)); c.move_to(xx, 820 - 820*z + 260*(1 - z)*0); c.line_to(xx, 820 + 1100*z); c.stroke()
    c.set_source_rgba(*hexc('07090d')); c.rectangle(440, 700, 200, 380); c.fill()      # porte du fond
    c.set_source_rgba(*RED); c.arc(540, 680, 10, 0, 2*math.pi); c.fill()
    fl = 1 if (int(t*9) % 7) else .35                               # neon du plafond
    c.set_source_rgba(.85, .92, 1, .9*fl*lampe); c.move_to(470, 300); c.line_to(610, 300); c.line_to(600, 330); c.line_to(480, 330); c.fill()
    g = cairo.LinearGradient(0, 330, 0, 1500); g.add_color_stop_rgba(0, .8, .9, 1, .22*fl*lampe); g.add_color_stop_rgba(1, .8, .9, 1, 0)
    c.set_source(g); c.move_to(480, 330); c.line_to(600, 330); c.line_to(900, 1700); c.line_to(180, 1700); c.close_path(); c.fill()
    if fond_rouge: c.set_source_rgba(.9, .05, .12, fond_rouge*(.5 + .5*math.sin(t*10))); c.paint()

def horloge(c, t, h="03:12"):
    """Gros plan : reveil digital sur le bureau de garde, chiffres rouges lumineux."""
    c.set_source_rgba(*hexc('10141d')); c.paint()
    g = cairo.RadialGradient(540, 900, 50, 540, 900, 900); g.add_color_stop_rgba(0, .9, .1, .15, .22); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()
    c.set_source_rgba(*hexc('2b3242')); rrect(c, 120, 640, 840, 520, 60); c.fill()
    c.set_source_rgba(*hexc('1a1f2a')); rrect(c, 120, 640, 840, 70, 30); c.fill()
    c.set_source_rgba(*hexc('07080b')); rrect(c, 190, 740, 700, 330, 30); c.fill()
    on = (int(t*2) % 2 == 0)
    hh = h if on else h.replace(':', ' ')
    for lw, a in ((40, .08), (20, .18)):
        font(c, 'DejaVu Sans Mono', 250, True); e = c.text_extents(hh)
        c.move_to(540 - e.width/2 - e.x_bearing, 1000); c.text_path(hh); c.set_source_rgba(1, .1, .15, a); c.set_line_width(lw); c.stroke()
    text(c, hh, 540, 1000, 250, hexc('ff2a3a'), fnt='DejaVu Sans Mono', bold=True)
    for i, x in enumerate((360, 540, 720)):
        c.set_source_rgba(*hexc('3a4254')); c.arc(x, 1110, 22, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('0b0e14')); c.rectangle(0, 1160, W, H); c.fill()
    text(c, "SITE-19 · " + L("POSTE DE GARDE", "GUARD POST"), 540, 600, 40, hexc('8792a8'), fnt='DejaVu Sans Mono', bold=True)
    poussiere(c, t, 30, 5, .25)

def aura(c, x, y, r, coul, t, a=.6):
    for k in range(3):
        rr = r*(1 + .12*math.sin(t*3 + k*2))
        g = cairo.RadialGradient(x, y, rr*.2, x, y, rr); g.add_color_stop_rgba(0, *coul[:3], a*(.5 - k*.12)); g.add_color_stop_rgba(1, *coul[:3], 0)
        c.set_source(g); c.arc(x, y, rr, 0, 2*math.pi); c.fill()

def eclair(c, x0, y0, x1, y1, coul, t, graine=1, lw=10):
    r = random.Random(int(t*12)*31 + graine); n = 9
    pts = [(x0 + (x1 - x0)*i/n + (r.uniform(-40, 40) if 0 < i < n else 0), y0 + (y1 - y0)*i/n + (r.uniform(-40, 40) if 0 < i < n else 0)) for i in range(n + 1)]
    for w_, a in ((lw*4, .15), (lw*2, .35), (lw*.6, 1)):
        c.set_source_rgba(*(coul[:3] if a < 1 else (1, 1, 1)), a); c.set_line_width(w_); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()

# --- Casting v2 : un SEUL pool, chaque SCP peut sortir sur la roue bleue (protecteur) OU la rouge (cauchemar)
def tirage(pool, graine):
    """Deux SCP differents du meme pool : (protecteur, cauchemar). Deterministe par graine (numero d'episode)."""
    import random
    r = random.Random(graine); p = r.choice(pool); return p, r.choice([n for n in pool if n != p])

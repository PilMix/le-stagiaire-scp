"""Jour 10 : SCP-292 « Le Sablier » / « The Hourglass » — episode bilingue (SCP_LANGUE=fr|en), version longue (>= 61 s,
cible 65-75 s). SCP demande en commentaire (Instagram EN, @geof_rei).
Lecons appliquees (etat/lecons.md) : accroche = affirmation/menace directe au tutoiement (« TU AS DEJA VU CETTE VIDEO… »),
le SCP et sa menace montres tot (des la revelation, le sablier coule ; la regle est montree en action avant 20 s).
Decors differents des Jours 8-9 (ni desert, ni GPS, ni carte, ni salle de controle, ni hublot, ni telephone) :
Roulette « presque » -> le sablier sur son coussin de velours, sous un projecteur -> regle en action : une main le retourne,
puis le retourne encore -> l'horloge tourne a l'envers, image en rembobinage (coup) -> post-it du superviseur sur la porte
-> cellule capitonnee : il le souleve tout doucement -> il marche dessus : son gobelet de cafe (coup) -> le sablier vole au
ralenti -> il touche le sol (coup) -> TOUT SE REMBOBINE (l'image repart a l'envers) -> de nouveau devant la porte, cafe plein,
« DEJA VU » -> le post-it : une ligne ajoutee a la main, « ESSAI N° 47 » (coup) -> c'etait son ecriture (coup) -> le mur
capitonne couvert de batons (coup) -> le sablier seul : le sable remonte (coup) -> BRECHE -> ecran de fin -> boucle.
Rien de gore : personne n'est blesse, seulement du cafe renverse et des traits au mur.
Usage : SCP_LANGUE=fr python3 jour10_scp292.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json, random
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp292

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 10
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE SABLIER", taille="10 CM", duree="60 S", laiton="LAITON",
            regle1="POUR SURVIVRE :", regle2="JAMAIS 2 FOIS", regle2b="DANS LA MÊME MINUTE.", retour="RETOURNÉ ×2",
            postit=["SUPERVISEUR :", "CHANGE-LUI", "SON COUSSIN.", "NE LE RETOURNE PAS.", "NE LE FAIS PAS", "TOMBER."],
            ajout=["ESSAI N° 47 :", "ATTENTION AU CAFÉ !!"], hud="SITE-72 · JOUR {n} · {h}", rembob="REMBOBINAGE",
            dejavu="DÉJÀ VU", plein="PLEIN", porte="SCP-292", essai="ESSAI N° 47"),
 'en': dict(surnom="THE HOURGLASS", taille="10 CM", duree="60 S", laiton="BRASS",
            regle1="HOW TO SURVIVE:", regle2="NEVER FLIP IT TWICE", regle2b="IN THE SAME MINUTE.", retour="FLIPPED ×2",
            postit=["SUPERVISOR:", "MOVE IT TO", "A NEW CUSHION.", "DON'T FLIP IT.", "DON'T DROP IT.", ""],
            ajout=["ATTEMPT #47:", "WATCH THE COFFEE!!"], hud="SITE-72 · DAY {n} · {h}", rembob="REWIND",
            dejavu="DÉJÀ VU", plein="FULL", porte="SCP-292", essai="ATTEMPT #47"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.3)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.35)
TL['sablier'] = e + 0.25; e = dire('l3', TL['sablier'] + 0.3)
TL['classe'] = V['l3'] + D['l3']*0.1; TL['taille'] = V['l3'] + D['l3']*0.4; TL['duree'] = V['l3'] + D['l3']*0.75
TL['regle'] = e + 0.35; e = dire('l4', TL['regle'] + 0.2)
TL['flip1'] = V['l4'] + D['l4']*0.12; TL['flip2'] = V['l4'] + D['l4']*0.5; TL['recule'] = V['l4'] + D['l4']*0.78   # COUP 1
TL['panneau'] = e + 0.35; e = dire('l5', TL['panneau'] + 0.2)
TL['postit'] = e + 0.45; e = dire('m1', TL['postit'] + 0.3)
TL['souleve'] = e + 0.35; e = dire('m2', TL['souleve'] + 0.2)
TL['marche'] = e + 0.3; e = dire('m3', TL['marche'] + 0.2); TL['pied'] = V['m3'] + D['m3']*0.62               # COUP 2
TL['vol'] = e + 0.2                                                    # ralenti : le sablier vole (sans voix)
T_ACCROCHE = TL['vol'] + 0.8                                           # le sablier en l'air, sans sous-titre
TL['impact'] = TL['vol'] + 1.35; e = dire('m4', TL['impact'] + 0.25)                                        # COUP 3
TL['rembob'] = TL['impact'] + 0.15; TL['porte2'] = max(e + 0.3, TL['rembob'] + 2.6)
e = dire('m5', TL['porte2'] + 0.3); TL['dejavu'] = V['m5'] + D['m5']*0.2; TL['plein'] = V['m5'] + D['m5']*0.85
TL['note'] = e + 0.35; e = dire('m6', TL['note'] + 0.2); TL['ajout'] = V['m6'] + D['m6']*0.55               # COUP 4
TL['ecriture'] = e + 0.3; e = dire('m7', TL['ecriture'] + 0.15); TL['choc'] = V['m7'] + D['m7']*0.75       # COUP 5
TL['mur'] = e + 0.35; e = dire('m8', TL['mur'] + 0.2); TL['recul_mur'] = V['m8'] + D['m8']*0.55            # COUP 6
TL['seul'] = e + 0.35; e = dire('m9', TL['seul'] + 0.2); TL['remonte'] = V['m9'] + D['m9']*0.7             # COUP 7
TL['breche'] = e + 0.6; TL['fin'] = TL['breche'] + 1.3
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6

SURVIE = [(TL['postit'], 92), (TL['souleve'], 85), (TL['marche'], 70), (TL['pied'], 22), (TL['impact'], 4), (TL['porte2'], 95),
          (TL['ajout'], 47), (TL['choc'], 30), (TL['recul_mur'], 12), (TL['remonte'], 1)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['recule'], 0.9), (TL['pied'], 0.7), (TL['impact'], 1.0), (TL['ajout'], 0.9),
           (TL['choc'], 0.8), (TL['recul_mur'], 1.0), (TL['remonte'], 1.0), (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0), (TL['rembob'], TL['rembob'] + 0.3, 0.8),
                     (TL['porte2'] - 0.1, TL['porte2'] + 0.15, 0.7)])

roulette = RoulettePresque("SCP-292", TX['surnom'], "EUCLIDE", lambda c, cx, fy: scp292.dessiner(c, cx, fy, 0.62, 0.0, bas=0.4, ombre=False),
                           JOUR, t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("deux cent quatre-vingt-douze", "SCP-292"), ("two ninety-two", "SCP-292")]
st = SousTitres(surligner={"SCP", "SCP-292", "PRESQUE…", "ALMOST…", "EUCLIDE.", "EUCLID.", "SABLIER", "HOURGLASS", "HOURGLASS.",
                           "LAITON.", "BRASS", "SOIXANTE", "SIXTY", "DEUXIÈME", "SECOND", "RECULE.", "BACKWARDS.", "JAMAIS", "NEVER",
                           "MINUTE.", "COUSSIN.", "CUSHION.", "TOMBER.", "DROP", "DOUCEMENT.", "SLOWLY.", "CAFÉ.", "COFFEE", "CAFÉ.",
                           "SOL.", "FLOOR.", "RECULER.", "REWIND.", "PLEIN.", "FULL.", "LIGNE.", "LINE.", "ÉCRITURE.", "HANDWRITING.",
                           "MUR…", "WALL…", "MAIN.", "MINE.", "RECOMMENCE.", "OVER.", "COMMENTAIRE.", "COMMENTS.", "?", "!"})
_SP = {k: v for k, v in SPECS.items() if k != 'blocs'}
if 'p1' not in _SP: _SP['p1'] = {"texte": [L == 'fr' and "Ah non... presque..." or "Oh no... almost..."]}
sous_titres_auto(st, _SP, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    """Horloge du HUD : elle avance... puis recule pendant le rembobinage et repart de 14:02."""
    if t >= TL['porte2']: m = 14*60 + 2 + int((t - TL['porte2'])*0.9)
    elif t >= TL['rembob']: m = 14*60 + 3 - int(clamp((t - TL['rembob'])/(TL['porte2'] - TL['rembob']))*1.0)
    else: m = 14*60 + 2 + int(max(0, t - TL['postit'])*0.06)
    return f"{(m // 60) % 24:02d}:{m % 60:02d}"

def hud0(c, t):
    c.set_source_rgba(0, 0, 0, 0.55); rrect(c, 40, 60, 500, 64, 10); c.fill()
    if int(t*2) % 2 == 0: c.set_source_rgba(*RED); c.arc(76, 92, 12, 0, 2*math.pi); c.fill()
    text(c, TX['hud'].format(n=JOUR, h=heure(t)), 100, 104, 32, hexc('f2f2f2'), fnt='DejaVu Sans Mono', align='l', bold=True)

def ecoule(t, t0, b0=0.0):
    """Part du sable en bas : le sablier coule en 60 s a partir de t0 (b0 au depart)."""
    return clamp(b0 + max(0, t - t0)/60.0, 0, 0.98)

# ---------------------------------------------------------------- elements propres a l'episode
def capitonne(c, t, f=1.0, y_sol=1450, traits=0.0, graine=3):
    """Cellule capitonnee : mur blanc casse en losanges matelasses (boutons), sol gris ; traits = batons au mur (0 -> 1)."""
    c.set_source_rgba(*col(hexc('d9d3c4'), k=f)); c.rectangle(0, 0, 1080, y_sol); c.fill()
    pas = 150
    for i in range(-1, 9):
        for j in range(-1, 12):
            x = i*pas + (pas/2 if j % 2 else 0); y = j*pas*0.62
            if y > y_sol + 40: continue
            g = cairo.RadialGradient(x, y, 5, x, y, pas*0.6)
            g.add_color_stop_rgba(0, 1, 1, 1, 0.18*f); g.add_color_stop_rgba(1, 0, 0, 0, 0.10*f)
            c.set_source(g); c.move_to(x, y - pas*0.31); c.line_to(x + pas/2, y); c.line_to(x, y + pas*0.31); c.line_to(x - pas/2, y)
            c.close_path(); c.fill()
            c.set_source_rgba(*col(hexc('8f887a'), k=f)); c.arc(x, y - pas*0.31, 6, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12*f); c.set_line_width(2)
    for i in range(-8, 16):
        c.move_to(i*pas/2*2, 0); c.line_to(i*pas/2*2 + y_sol/0.62*0.5, y_sol); c.stroke()
        c.move_to(i*pas/2*2, 0); c.line_to(i*pas/2*2 - y_sol/0.62*0.5, y_sol); c.stroke()
    c.set_source_rgba(*col(hexc('4a4d52'), k=f)); c.rectangle(0, y_sol, 1080, 1920 - y_sol); c.fill()
    c.set_source_rgba(*col(hexc('2e3034'), k=f)); c.rectangle(0, y_sol, 1080, 14); c.fill()
    if traits > 0: batons(c, traits, y_sol - 60, graine, f)
    g = cairo.RadialGradient(540, 200, 30, 540, 900, 1100)                 # plafonnier
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, 0.25*f); g.add_color_stop_rgba(1, 0, 0, 0, 0.45); c.set_source(g); c.paint()

def batons(c, u, y_max, graine=3, f=1.0):
    """Groupes de 5 batons (4 traits + 1 barre) traces a la main sur le mur ; u = part visible (0 -> 1)."""
    r = random.Random(graine); n = 0; total = int(260*u)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(16):
        for i in range(9):
            if n >= total: return
            x0 = 40 + i*115 + r.uniform(-10, 10); y0 = 70 + j*88 + r.uniform(-8, 8)
            if y0 > y_max: return
            c.set_source_rgba(0.12*f, 0.16*f, 0.45*f, 0.9); c.set_line_width(6)
            for k in range(4):
                c.move_to(x0 + k*18 + r.uniform(-3, 3), y0); c.line_to(x0 + k*18 + r.uniform(-3, 3), y0 + 62); c.stroke()
            c.move_to(x0 - 10, y0 + 50); c.line_to(x0 + 66, y0 + 10); c.stroke()
            n += 1

def coussin(c, x, y, s=1.0):
    """Coussin de velours rouge sur un socle."""
    c.save(); c.translate(x, y); c.scale(s, s)
    def socle(c, sh, a):
        c.rectangle(-210, 0, 420, 520); fillc(c, sh, hexc('2b2f36'), a); c.fill()
    shadowed(c, socle, 10, 12, 0.45)
    c.set_source_rgba(*hexc('3a3f48')); c.rectangle(-230, -10, 460, 40); c.fill()
    def cous(c, sh, a):
        c.move_to(-250, -10); c.curve_to(-260, -90, -200, -110, 0, -100); c.curve_to(200, -110, 260, -90, 250, -10)
        c.curve_to(200, 10, -200, 10, -250, -10); c.close_path(); fillc(c, sh, hexc('8e1b2a'), a); c.fill()
    shadowed(c, cous, 6, 8, 0.4)
    c.set_source_rgba(*hexc('b8293c')); c.move_to(-200, -70); c.curve_to(-100, -95, 100, -95, 200, -70); c.set_line_width(10); c.stroke()
    c.set_source_rgba(*hexc('e2bf7a'))
    for sx in (-1, 1): c.arc(sx*250, -12, 12, 0, 2*math.pi); c.fill()
    c.restore()

def projecteur(c, x, a=0.35):
    g = cairo.LinearGradient(0, 0, 0, 1500)
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, a); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    c.move_to(x - 60, 0); c.line_to(x + 60, 0); c.line_to(x + 380, 1500); c.line_to(x - 380, 1500); c.close_path(); c.set_source(g); c.fill()

def horloge(c, x, y, r, minutes, a=1.0):
    """Horloge murale ; minutes = position de la grande aiguille (en minutes, peut reculer)."""
    def boite(c, sh, aa):
        c.arc(x, y, r + 16, 0, 2*math.pi); fillc(c, sh, hexc('2b2f36'), aa); c.fill()
    shadowed(c, boite, 6, 8, 0.4)
    c.set_source_rgba(0.96, 0.94, 0.88, a); c.arc(x, y, r, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0.1, 0.1, 0.12, a); c.set_line_width(5)
    for k in range(12):
        an = k*math.pi/6; c.move_to(x + 0.82*r*math.cos(an), y + 0.82*r*math.sin(an)); c.line_to(x + 0.95*r*math.cos(an), y + 0.95*r*math.sin(an)); c.stroke()
    am = minutes/60*2*math.pi - math.pi/2; ah = minutes/720*2*math.pi - math.pi/2
    c.set_line_width(10); c.move_to(x, y); c.line_to(x + 0.5*r*math.cos(ah), y + 0.5*r*math.sin(ah)); c.stroke()
    c.set_line_width(6); c.move_to(x, y); c.line_to(x + 0.8*r*math.cos(am), y + 0.8*r*math.sin(am)); c.stroke()
    c.set_source_rgba(*RED); c.arc(x, y, 9, 0, 2*math.pi); c.fill()

def main_gant(c, x, y, s=1.0, rot=0.0, cote=1):
    """Main gantee (gant de labo bleu) vue de cote, qui tient un objet."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s*cote, s)
    def m(c, sh, a):
        rrect(c, -40, -70, 200, 140, 60); fillc(c, sh, hexc('5d8fd6'), a); c.fill()
        rrect(c, 120, -90, 130, 180, 30); fillc(c, sh, COAT, a); c.fill()        # manche de la blouse
    shadowed(c, m, 6, 8, 0.4)
    c.set_source_rgba(*hexc('3f6db0')); c.set_line_width(4)
    for k in range(3): c.move_to(-20, -30 + k*30); c.line_to(40, -30 + k*30); c.stroke()
    c.restore()

def vhs(c, t, force=1.0):
    """Habillage « rembobinage » : bandes horizontales qui defilent, icone ◀◀, texte."""
    r = random.Random(int(t*FPS)*7)
    for k in range(6):
        y = (r.uniform(0, 1920) + t*2400*(k + 1)) % 1920
        c.set_source_rgba(1, 1, 1, 0.10*force); c.rectangle(0, y, 1080, r.uniform(6, 30)); c.fill()
    c.set_source_rgba(0.25, 0.1, 0.4, 0.22*force); c.paint()
    if int(t*4) % 2 == 0:
        c.set_source_rgba(1, 1, 1, 0.95*force)
        for dx in (0, 70):
            c.move_to(90 + dx, 1450); c.line_to(150 + dx, 1410); c.line_to(150 + dx, 1490); c.close_path(); c.fill()
        text(c, TX['rembob'], 250, 1475, 54, col(BLANC, a=force), fnt='DejaVu Sans Mono', align='l', bold=True)

# ---------------------------------------------------------------- scenes
def scene_sablier(c, t):
    """Revelation : le sablier sur son coussin, sous un projecteur ; etiquettes EUCLIDE / 10 CM / 60 S."""
    c.set_source_rgba(0.04, 0.035, 0.05, 1); c.paint()
    z = 1.35 - 0.3*eout(seg(t, TL['sablier'], TL['regle']))
    c.save(); zoom(c, z, 540, 1000)
    projecteur(c, 540, 0.3)
    coussin(c, 540, 1300, 1.0)
    scp292.dessiner(c, 540, 1225, 1.0, t, bas=ecoule(t, TL['sablier'] - 6, 0.0), eclat=0.15)
    c.restore()
    a = seg(t, TL['sablier'], TL['sablier'] + 0.3)
    text(c, "SCP-292", 540, 260, 150, col(RED, a=a), stroke=14)
    text(c, TX['surnom'], 540, 370, 76, col(BLANC, a=a), fnt='Archivo Black', stroke=10)
    if t >= TL['classe']:
        a = eback(seg(t, TL['classe'], TL['classe'] + 0.3))
        c.save(); c.translate(540, 470); c.scale(max(a, .01), max(a, .01))
        c.set_source_rgba(*hexc('f2c230')); rrect(c, -230, -45, 460, 80, 14); c.fill()
        text(c, T("classe") + T("EUCLIDE"), 0, 12, 44, INK, fnt='Archivo Black'); c.restore()
    if t >= TL['taille']:                                      # cote : hauteur 10 cm
        a = seg(t, TL['taille'], TL['taille'] + 0.3)
        c.set_source_rgba(*col(YEL, a=a)); c.set_line_width(5); x = 150
        c.move_to(x, 640); c.line_to(x, 1240); c.stroke()
        for y in (640, 1240): c.move_to(x - 30, y); c.line_to(x + 30, y); c.stroke()
        c.save(); c.translate(x - 30, 940); c.rotate(-math.pi/2); text(c, TX['taille'], 0, 0, 60, col(YEL, a=a), fnt='Archivo Black', stroke=8); c.restore()
        text(c, TX['laiton'], 930, 700, 48, col(hexc('e9c46e'), a=a), fnt='Archivo Black', stroke=8)
    if t >= TL['duree']:
        a = eback(seg(t, TL['duree'], TL['duree'] + 0.3))
        c.save(); c.translate(900, 1560); c.rotate(-0.06); c.scale(max(a, .01), max(a, .01))
        c.set_source_rgba(*RED); rrect(c, -150, -75, 300, 120, 18); c.fill()
        text(c, TX['duree'], 0, 15, 84, BLANC, fnt='Anton'); c.restore()

def flip_angle(t):
    """Angle du sablier : retourne a flip1 puis a flip2 (0.35 s chaque)."""
    a = math.pi*eout(seg(t, TL['flip1'], TL['flip1'] + 0.35)) + math.pi*eout(seg(t, TL['flip2'], TL['flip2'] + 0.35))
    return a

def scene_regle(c, t):
    """La regle en action : une main retourne le sablier, puis le retourne encore -> l'horloge recule, image rembobinee."""
    recule = t >= TL['recule']
    c.set_source_rgba(*hexc('14161c')); c.paint()
    mins = 14*60 + 2 + (t - TL['regle'])*0.8
    if recule: mins -= (t - TL['recule'])**1.6*55
    horloge(c, 540, 470, 210, mins)
    an = flip_angle(t)
    # sable : apres chaque retournement, le haut et le bas s'echangent (on garde le sable a sa place dans le verre)
    b = 0.15 + 0.12*seg(t, TL['regle'], TL['flip1'])
    if t >= TL['flip1'] + 0.35: b = 0.85 - 0.1*seg(t, TL['flip1'] + 0.35, TL['flip2'])
    if t >= TL['flip2'] + 0.35: b = 0.25
    ang = an % (2*math.pi)
    c.save()
    if recule: secousse(c, t, 5)
    coussin(c, 540, 1500, 0.85)
    scp292.dessiner(c, 540, 1440, 0.95, t, bas=b if ang < 0.01 or ang > 6.2 else 1 - b, angle=an, eclat=0.9 if recule else 0.1,
                    remonte=recule, coule=True)
    if seg(t, TL['flip1'] - 0.3, TL['flip1'] + 0.6) not in (0.0, 1.0) or seg(t, TL['flip2'] - 0.3, TL['flip2'] + 0.6) not in (0.0, 1.0):
        main_gant(c, 870, 1150, 1.0, 0.2 + 0.4*math.sin(an), -1)
    c.restore()
    if t >= TL['flip2']:
        a = eback(seg(t, TL['flip2'], TL['flip2'] + 0.3))
        c.save(); c.translate(540, 820); c.rotate(-0.05); c.scale(max(a, .01), max(a, .01))
        c.set_source_rgba(*RED); rrect(c, -260, -60, 520, 100, 16); c.fill()
        text(c, TX['retour'], 0, 12, 64, BLANC, fnt='Archivo Black'); c.restore()
    if recule: vhs(c, t, clamp((t - TL['recule'])/0.3))

def scene_panneau(c, t):
    """Panneau de la regle (avec le sablier en petit, le sable qui remonte)."""
    c.set_source_rgba(*hexc('1d1430')); c.paint()
    scp292.halo(c, 540, 1150, 700, 0.35)
    scp292.dessiner(c, 540, 1500, 0.75, t, bas=0.3, eclat=0.6, remonte=True)
    c.set_source_rgba(0, 0, 0, 0.6); c.rectangle(0, 180, 1080, 460); c.fill()
    text(c, TX['regle1'], 540, 270, 54, YEL, fnt='Archivo Black', stroke=8)
    a = eback(seg(t, V['l5'] + 0.5, V['l5'] + 0.8))
    if a > 0:
        c.save(); c.translate(540, 420); c.scale(max(a, .01), max(a, .01))
        text(c, TX['regle2'], 0, 0, 92 if L == 'fr' else 80, BLANC, stroke=12); c.restore()
    if t >= V['l5'] + D['l5']*0.6:
        a = eback(seg(t, V['l5'] + D['l5']*0.6, V['l5'] + D['l5']*0.6 + 0.3))
        c.save(); c.translate(540, 560); c.scale(max(a, .01), max(a, .01))
        text(c, TX['regle2b'], 0, 0, 66, RED, stroke=10); c.restore()

def porte_postit(c, t, t0, zoom_=1.0, ajout=None, n_ajout=0, dessiner_stag=None):
    """Porte capitonnee/blindee avec le post-it du superviseur (texte tape a la machine) ; ajout = ligne ecrite a la main."""
    c.save(); zoom(c, zoom_, 540, 760)
    c.set_source_rgba(*col(WALL, k=1.2)); c.paint()
    hazard(c, 110, 120, 860, 40)
    def porte(c, sh, a): rrect(c, 150, 170, 780, 1500, 14); fillc(c, sh, hexc('59616e'), a); c.fill()
    shadowed(c, porte, 10, 14, 0.5)
    c.set_source_rgba(*hexc('474e5a')); c.rectangle(530, 170, 6, 1500); c.fill()
    c.set_source_rgba(0.06, 0.06, 0.07, 1); rrect(c, 330, 230, 420, 90, 10); c.fill()
    text(c, TX['porte'], 540, 295, 64, RED, fnt='Anton')
    # post-it jaune
    c.save(); c.translate(540, 760); c.rotate(-0.04)
    def pi_(c, sh, a): c.rectangle(-300, -300, 600, 600); fillc(c, sh, hexc('ffe066'), a); c.fill()
    shadowed(c, pi_, 8, 10, 0.4)
    c.set_source_rgba(*hexc('f2c94c')); c.rectangle(-300, -300, 600, 50); c.fill()
    n = int(clamp((t - t0 - 0.2)/1.6)*sum(len(l) for l in TX['postit'])); k = 0
    for i, l in enumerate(TX['postit']):
        s = l[:max(0, n - k)]; k += len(l)
        text(c, s, -270, -200 + i*62, 40 if i else 34, RED if i >= 3 else INK, fnt='DejaVu Sans Mono', align='l', bold=True)
    if ajout:
        kk = 0
        for i, l in enumerate(ajout):
            s = l[:max(0, n_ajout - kk)]; kk += len(l)
            text(c, s, -275, 185 + i*64, 42, hexc('1f3aa8'), fnt='Comic Relief', align='l', bold=True)
    c.restore()
    c.restore()
    if dessiner_stag: dessiner_stag(c, t)

def scene_postit(c, t):
    z = 1.0 + 0.12*eout(seg(t, TL['postit'], TL['souleve']))
    porte_postit(c, t, TL['postit'], z)

def scene_souleve(c, t):
    """Gros plan : il souleve le sablier tout doucement (buste, mains gantees)."""
    capitonne(c, t, 0.9)
    stagiaire(c, t, regard=(0, 0.8), expression='inquiet', sueur=TL['souleve'] + 1.0, gobelet=False, y=-120)
    h = 120*eout(seg(t, TL['souleve'] + 0.4, TL['marche'] - 0.2))
    tremb = 3*math.sin(t*40)
    coussin(c, 540, 1620, 0.9)
    scp292.dessiner(c, 540 + tremb, 1555 - h, 0.72, t, bas=0.45)
    main_gant(c, 330 + tremb, 1340 - h, 0.9, 0.1, 1); main_gant(c, 750 + tremb, 1340 - h, 0.9, -0.1, -1)

def scene_marche(c, t):
    """Plan large dans la cellule capitonnee : il avance a petits pas... vers son gobelet pose par terre."""
    capitonne(c, t, 0.85)
    pied = TL['pied']
    xs = 260 + 220*eout(seg(t, TL['marche'], pied))
    chute = t >= pied
    # gobelet au sol
    gx, gy = 560, 1700
    if not chute:
        c.set_source_rgba(*hexc('fbfbf7')); c.move_to(gx - 30, gy - 80); c.line_to(gx + 30, gy - 80); c.line_to(gx + 24, gy); c.line_to(gx - 24, gy); c.close_path(); c.fill()
        c.set_source_rgba(*hexc('7a4a2a')); c.rectangle(gx - 28, gy - 76, 56, 14); c.fill()
    else:
        v = eout(seg(t, pied, pied + 0.4))
        c.set_source_rgba(*hexc('7a4a2a')); c.save(); c.translate(gx + 60, gy + 5); c.scale(1, 0.22); c.arc(0, 0, 40 + 150*v, 0, 2*math.pi); c.restore(); c.fill()
        c.save(); c.translate(gx + 40*v, gy - 20); c.rotate(1.57*v)
        c.set_source_rgba(*hexc('fbfbf7')); c.move_to(-30, -60); c.line_to(30, -60); c.line_to(24, 20); c.line_to(-24, 20); c.close_path(); c.fill(); c.restore()
    rot = -0.5*eout(seg(t, pied, pied + 0.3)) if chute else 0
    c.save(); c.translate(xs, 1780); c.rotate(rot); c.translate(-xs, -1780)
    stagiaire_pied(c, t, xs, 1780, 0.78, 'chute' if chute else 'marche', 'profil', expression='panique' if chute else 'inquiet',
                   regard=(1, 0.6), vitesse=0.35, sueur=True)
    if not chute:
        scp292.dessiner(c, xs + 190, 1780 - 520, 0.3, t, bas=0.5, ombre=False)
    c.restore()
    if chute:                                                  # le sablier part en l'air
        u = seg(t, pied, pied + 0.5)
        scp292.dessiner(c, xs + 190 + 160*u, 1260 - 380*u + 0*u, 0.3 + 0.1*u, t, bas=0.5, angle=2.4*u, ombre=False)

def scene_vol(c, t):
    """Ralenti : le sablier tourne en l'air, gouttes de cafe suspendues, le stagiaire tombe en arriere-plan (flou)."""
    capitonne(c, t, 0.55)
    u = seg(t, TL['vol'], TL['impact'])
    c.save(); c.push_group()
    c.translate(0, 0); stagiaire_pied(c, t, 330, 2050, 1.15, 'chute', 'profil', expression='panique', regard=(1, -0.8))
    c.pop_group_to_source(); c.paint_with_alpha(0.55); c.restore()
    r = random.Random(4)
    for k in range(14):                                        # gouttes de cafe en suspension
        x = r.uniform(80, 1000); y = r.uniform(500, 1600) + 30*u*(k % 3)
        c.set_source_rgba(*hexc('6b3e22')); c.save(); c.translate(x, y); c.scale(1, 1.3); c.arc(0, 0, r.uniform(8, 20), 0, 2*math.pi); c.restore(); c.fill()
    y = 900 + 380*u**2
    scp292.dessiner(c, 600, y + 300*0.85, 0.85, t, bas=0.5, angle=2.4 + 1.1*u, ombre=False, eclat=0.25)
    c.set_source_rgba(1, 1, 1, 0.06); c.paint()

def scene_rembob(c, t):
    """Impact, puis TOUT se rembobine : on rejoue l'episode a l'envers (vol -> marche -> souleve), en accelere."""
    if t < TL['rembob']:
        scene_vol(c, TL['impact'] - 0.01)
        c.set_source_rgba(1, 1, 1, 0.8*(1 - seg(t, TL['impact'], TL['rembob']))); c.paint(); return
    u = seg(t, TL['rembob'], TL['porte2'])
    tt = TL['impact'] - (TL['impact'] - TL['souleve'])*(u**1.3)        # temps de l'episode qui recule
    if tt >= TL['vol']: scene_vol(c, tt)
    elif tt >= TL['marche']: scene_marche(c, tt)
    else: scene_souleve(c, tt)
    vhs(c, t, 1.0)
    scp292.halo(c, 540, 960, 1100, 0.25*abs(math.sin(t*6)))

def stag_porte(c, t):
    """Le stagiaire devant la porte, cafe plein a la main (vu de face, en bas a gauche)."""
    stagiaire_pied(c, t, 250, 1900, 0.85, 'debout', 'face', expression='bouche_o', regard=(0.6, -0.3), objet='cafe')

def scene_porte2(c, t):
    porte_postit(c, t, TL['porte2'] - 5.0, 0.9, dessiner_stag=stag_porte)
    if t >= TL['dejavu']:
        a = eback(seg(t, TL['dejavu'], TL['dejavu'] + 0.3))
        c.save(); c.translate(640, 1240); c.rotate(-0.08); c.scale(max(a, .01), max(a, .01))
        c.set_source_rgba(*hexc('6a2bd1')); rrect(c, -300, -80, 600, 130, 18); c.fill()
        text(c, TX['dejavu'], 0, 22, 100, BLANC, fnt='Anton'); c.restore()
    if t >= TL['plein']:
        a = eback(seg(t, TL['plein'], TL['plein'] + 0.25))
        c.save(); c.translate(600, 1420); c.rotate(0.06); c.scale(max(a, .01), max(a, .01))
        text(c, TX["plein"], 0, 0, 70, GRN, fnt='Archivo Black', stroke=10); c.restore()

def scene_note(c, t):
    z = 1.3 + 0.15*eout(seg(t, TL['note'], TL['ecriture']))
    n = int(max(0, t - TL['ajout'])*28)
    porte_postit(c, t, TL['note'] - 5.0, z, ajout=TX['ajout'], n_ajout=n)
    if t >= TL['ajout']: rouge(c, t, 0.18*clamp(1 - (t - TL['ajout'])/1.0))

def scene_ecriture(c, t):
    """Gros plan du stagiaire : il reconnait son ecriture (la meme encre bleue sur sa main)."""
    capitonne(c, t, 0.35)
    choc = t >= TL['choc']
    c.save()
    if choc: secousse(c, t, 8*clamp(1 - (t - TL['choc'])/0.6))
    stagiaire(c, t, regard=(0, 0.2), expression='panique' if choc else 'inquiet', sueur=TL['ecriture'] + 0.2, tremble=choc, gobelet=False)
    c.restore()
    # un stylo bleu dans la poche de poitrine... qui fuit
    c.set_source_rgba(*hexc('1f3aa8')); rrect(c, 640, 1290, 22, 110, 6); c.fill()
    c.set_source_rgba(0.12, 0.23, 0.66, 0.6); c.arc(651, 1410, 26, 0, 2*math.pi); c.fill()
    if choc:
        text(c, TX['essai'], 540, 420, 80, RED, fnt='Anton', stroke=12)

def scene_mur(c, t):
    """Le mur capitonne couvert de batons ; la camera recule pour tout montrer."""
    rec = eout(seg(t, TL['mur'], TL['recul_mur'] + 0.4))
    c.save(); zoom(c, 2.6 - 1.6*rec, 300, 300)
    capitonne(c, t, 0.8, traits=0.15 + 0.85*rec)
    c.restore()
    if t >= TL['recul_mur']:
        stagiaire_pied(c, t, 540, 1880, 0.5, 'peur', 'dos')
        rouge(c, t, 0.15)

def scene_seul(c, t):
    """Le sablier, seul sur son coussin : le sable se met a remonter."""
    c.set_source_rgba(0.03, 0.025, 0.04, 1); c.paint()
    rem = t >= TL['remonte']
    z = 1.0 + 0.25*eout(seg(t, TL['seul'], TL['breche']))
    c.save(); zoom(c, z, 540, 1000)
    projecteur(c, 540, 0.25)
    coussin(c, 540, 1300, 1.0)
    b = 0.55 - (0.25*seg(t, TL['remonte'], TL['breche']) if rem else 0)
    scp292.dessiner(c, 540, 1225, 1.0, t, bas=b, eclat=0.2 + (0.8*seg(t, TL['remonte'], TL['remonte'] + 0.3) if rem else 0), remonte=rem)
    c.restore()
    if rem: vhs(c, t, 0.6)

def scene(c, t):
    if t < TL['sablier']: roulette.dessiner(c, t)
    elif t < TL['regle']: scene_sablier(c, t)
    elif t < TL['panneau']: scene_regle(c, t)
    elif t < TL['postit']: scene_panneau(c, t)
    elif t < TL['souleve']: scene_postit(c, t)
    elif t < TL['marche']: scene_souleve(c, t)
    elif t < TL['vol']: scene_marche(c, t)
    elif t < TL['impact']: scene_vol(c, t)
    elif t < TL['porte2']: scene_rembob(c, t)
    elif t < TL['note']: scene_porte2(c, t)
    elif t < TL['ecriture']: scene_note(c, t)
    elif t < TL['mur']: scene_ecriture(c, t)
    elif t < TL['seul']: scene_mur(c, t)
    elif t < TL['breche']: scene_seul(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-292")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['postit'] <= t < TL['breche']:
        hud0(c, t)
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

# ---------------------------------------------------------------- son (sons purs uniquement)
def rembobine(b, at, duree, g=0.35):
    """Son de rembobinage : glissando qui monte en vibrant (sinus purs)."""
    L_ = int(duree*SR); k = np.arange(L_)/SR
    f = 200 + 1400*(k/duree) + 120*np.sin(2*np.pi*14*k)
    s = np.sin(2*np.pi*np.cumsum(f)/SR) + 0.4*np.sin(2*np.pi*np.cumsum(f*1.5)/SR)
    env = np.minimum(1, k/0.05)*np.minimum(1, (duree - k)/0.1)
    b._add(b.sfx, s*env, at, g)

def verre(b, at, g=0.5):
    """Tintement de verre/laiton (sinus purs aigus)."""
    L_ = int(1.2*SR); k = np.arange(L_)/SR
    s = sum(np.sin(2*np.pi*f*k)*a for f, a in ((1760, 0.5), (2637, 0.3), (3951, 0.15)))*np.exp(-k/0.35)
    b._add(b.sfx, s, at, g)

def accord(b, at, duree, g=0.3, fonds=(220.0, 277.2, 329.6, 440.0)):
    L_ = int(duree*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/(duree*0.4))*np.minimum(1, (duree - k)/(duree*0.4))
    s = sum(np.sin(2*np.pi*f*k)*(0.5 if i == 0 else 0.3) for i, f in enumerate(fonds))
    b._add(b.sfx, s*env, at, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    montee(b, TL['sablier'] - 0.6, 0.6, 0.2); verre(b, TL['sablier'], 0.4); accord(b, TL['sablier'], 1.8, 0.2)
    tictac(b, TL['sablier'] + 0.3, TL['regle'], 0.5, 0.25)
    b.carillon(TL['duree'], 0.35)
    tictac(b, TL['regle'], TL['recule'], 0.5, 0.3)
    for f_ in (TL['flip1'], TL['flip2']): boing(b, f_, 0.25, 320); verre(b, f_ + 0.3, 0.3)
    rembobine(b, TL['recule'] - 0.1, TL['panneau'] - TL['recule'] + 0.1, 0.3); stinger(b, TL['recule'], 0.8)
    accord(b, TL['panneau'], 2.0, 0.22, (110.0, 164.8, 233.1)); b.tampon(V['l5'] + 0.5, 0.5)
    bips(b, TL['postit'] + 0.2, 4, 0.25); b.tics([TL['postit'] + 0.3 + k*0.06 for k in range(25)], 0.1)
    b.musique(debut=TL['arret'], fin=TL['pied'])
    b.battement(TL['souleve'] + 0.3, n=int((TL['pied'] - TL['souleve'] - 0.3)/0.6), ecart=0.6, g=0.45)
    boing(b, TL['pied'] - 0.05, 0.4, 260); b.tampon(TL['pied'], 0.5); stinger(b, TL['pied'], 0.5)
    b.battement(TL['vol'], n=3, ecart=0.45, g=0.7); montee(b, TL['vol'], TL['impact'] - TL['vol'], 0.3)
    verre(b, TL['impact'], 0.9); stinger(b, TL['impact'], 1.0)
    rembobine(b, TL['rembob'], TL['porte2'] - TL['rembob'], 0.35)
    b.carillon(TL['porte2'] + 0.05, 0.4); accord(b, TL['dejavu'], 1.4, 0.22, (233.1, 293.7, 349.2))
    tictac(b, TL['porte2'] + 0.3, TL['ajout'], 0.5, 0.25)
    stinger(b, TL['ajout'], 0.9)
    b.battement(TL['ecriture'], n=int((TL['choc'] - TL['ecriture'])/0.45) + 1, ecart=0.45, g=0.5); stinger(b, TL['choc'], 0.8)
    tictac(b, TL['mur'], TL['recul_mur'], 0.25, 0.3); montee(b, TL['recul_mur'] - 0.7, 0.7, 0.3); stinger(b, TL['recul_mur'], 1.0)
    b.battement(TL['seul'], n=int((TL['remonte'] - TL['seul'])/0.45), ecart=0.45, g=0.55)
    rembobine(b, TL['remonte'], TL['breche'] - TL['remonte'], 0.3); stinger(b, TL['remonte'], 1.0)
    b.sirene(TL['breche'], 1.2); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "TU AS DÉJÀ VU\nCETTE VIDÉO…", "en": "YOU'VE ALREADY\nSEEN THIS VIDEO…"}
MINI = {"fr": "TU L'AS DÉJÀ VU…", "en": "YOU'VE SEEN THIS…"}

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour10-scp292-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : le sablier en l'air, cafe suspendu, le stagiaire qui tombe
            scene_vol(c, t)
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-292", TX['surnom'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=520)); sys.exit()
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['sablier'] + 0.6, TL['duree'] + 0.4, TL['flip1'] + 0.2, TL['flip2'] + 0.4,
            TL['recule'] + 0.3, V['l5'] + D['l5']*0.8, TL['postit'] + 2.5, TL['souleve'] + 1.5, TL['marche'] + 1.0, TL['pied'] + 0.3,
            T_ACCROCHE, TL['impact'] + 0.1, TL['rembob'] + 1.2, TL['dejavu'] + 0.5, TL['plein'] + 0.3, TL['ajout'] + 1.2,
            TL['choc'] + 0.3, TL['recul_mur'] + 0.5, TL['remonte'] + 0.4, TL['breche'] + 0.5, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

"""Jour 8 : SCP-106 « Le Vieil Homme » / « The Old Man » — episode bilingue (SCP_LANGUE=fr|en), version longue (>= 61 s,
cible 65-75 s). SCP demande en commentaire (YouTube FR, 2 demandes).
Decors differents des Jours 6-7 (ni schema, ni talkie, ni couloir 3D, ni ascenseur, ni magasin, ni post-it) :
Roulette « presque » -> fiche du dossier (la rouille ronge le coin de la fiche) -> regle en gros plan : son visage dans le
noir, les yeux fermes... qui s'ouvrent (coup) -> salle de controle (message du superviseur sur un ecran) -> le hall : la
cellule de plomb suspendue entre les aimants, projecteurs eteints -> le hublot : il est immobile -> pupitre : cafe renverse,
etincelles (coup) -> tous les projecteurs s'allument (flash, coup) -> on rouvre les yeux : la cellule est vide (coup)
-> le mur : des taches noires descendent vers lui (coup) -> telephone : « NE REGARDE PAS EN BAS » (coup) -> il regarde en
l'air ; a ses pieds, une flaque noire et deux yeux pales qui remontent (coup) -> BRECHE -> ecran de fin.
Rien de gore : jamais de blessure, seulement des taches, de la rouille et deux yeux.
Usage : SCP_LANGUE=fr python3 jour08_scp106.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json, random
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp106

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 8
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE VIEIL HOMME", faits=["TRAVERSE LES MURS", "TOUT CE QU'IL TOUCHE ROUILLE", "CHASSE PAR PLAISIR"],
            regle1="POUR SURVIVRE :", regle2="S'IL NE BOUGE PLUS…", regle3="IL T'A DÉJÀ CHOISI.",
            msg=["> SUPERVISEUR :", "VÉRIFIE QU'IL DORT.", "92 JOURS SANS BOUGER.", "NE TRAÎNE PAS."],
            couches="40 COUCHES D'ACIER PLOMBÉ", lumens="80 000 LUMENS", immobile="IMMOBILE · 92 JOURS",
            panneau="PROJECTEURS", vide="VIDE", texto=["SUPERVISEUR", "NE REGARDE PAS", "EN BAS."], cam=["CELLULE 106", "HALL", "COMPTEUR"], j="J"),
 'en': dict(surnom="THE OLD MAN", faits=["WALKS THROUGH WALLS", "WHAT HE TOUCHES RUSTS", "HUNTS FOR FUN"],
            regle1="HOW TO SURVIVE:", regle2="IF HE STOPS MOVING…", regle3="HE ALREADY CHOSE YOU.",
            msg=["> SUPERVISOR:", "CHECK HE'S ASLEEP.", "92 DAYS WITHOUT MOVING.", "DON'T LINGER."],
            couches="40 LAYERS OF LEAD-LINED STEEL", lumens="80,000 LUMENS", immobile="MOTIONLESS · 92 DAYS",
            panneau="FLOODLIGHTS", vide="EMPTY", texto=["SUPERVISOR", "DON'T LOOK", "DOWN."], cam=["CELL 106", "HALL", "COUNTER"], j="D"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.3)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.35)
TL['fiche'] = e + 0.3; e = dire('l3', TL['fiche'] + 0.5)
TL['murs'] = V['l3'] + D['l3']*0.45; TL['rouille'] = V['l3'] + D['l3']*0.78
e = dire('l3b', e + 0.3); TL['plaisir'] = V['l3b'] + D['l3b']*0.8
TL['regle'] = e + 0.45; e = dire('l4', TL['regle'] + 0.3)
e = dire('l5', e + 0.25); TL['choisi'] = V['l5'] + D['l5']*0.45                                           # COUP 1
TL['controle'] = e + 0.5; e = dire('m1', TL['controle'] + 0.4)
TL['hall'] = e + 0.4; e = dire('m2', TL['hall'] + 0.3); TL['projo'] = V['m2'] + D['m2']*0.6
TL['vitre'] = e + 0.4; e = dire('m3', TL['vitre'] + 0.3)
TL['console'] = e + 0.4; e = dire('m4', TL['console'] + 0.2); TL['renverse'] = V['m4'] + D['m4']*0.7       # COUP 2
TL['allume'] = e + 0.2; e = dire('m5', TL['allume'] + 0.1); TL['flash'] = V['m5'] + D['m5']*0.78          # COUP 3
TL['vide'] = e + 0.5; e = dire('m6', TL['vide'] + 0.2)
TL['ouvre'] = V['m6'] + D['m6']*0.3; TL['vide_coup'] = V['m6'] + D['m6']*0.86                              # COUP 4
TL['mur'] = e + 0.4; e = dire('m7', TL['mur'] + 0.2)
TACHES = [V['m7'] + D['m7']*x for x in (0.22, 0.45, 0.58, 0.68, 0.78, 0.86)]
TL['vers_moi'] = V['m7'] + D['m7']*0.88                                                                     # COUP 5
TL['msg'] = e + 0.4; e = dire('m8', TL['msg'] + 0.2); TL['texto'] = e + 0.1                                # COUP 6
TL['pieds'] = TL['texto'] + 1.5; e = dire('m9', TL['pieds'] + 0.3); TL['flaque'] = TL['pieds'] + 0.2
TL['yeux'] = e + 0.3                                                                                        # COUP 7
T_ACCROCHE = e + 1.0                       # la flaque et les deux yeux a ses pieds, sans sous-titre
TL['breche'] = e + 1.7; TL['fin'] = TL['breche'] + 1.3
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6
SURVIE = [(TL['controle'], 85), (TL['vitre'], 74), (TL['renverse'], 55), (TL['flash'], 40), (TL['vide_coup'], 22),
          (TL['vers_moi'], 12), (TL['texto'], 6), (TL['yeux'], 1)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['choisi'], 0.9), (TL['renverse'], 0.5), (TL['flash'], 0.8), (TL['vide_coup'], 0.9),
           (TL['vers_moi'], 0.7), (TL['texto'], 0.6), (TL['yeux'], 1.0), (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-106", TX['surnom'], "KETER", lambda c, cx, fy: scp106.dessiner(c, cx, fy, 0.62, flaque=True),
                           JOUR, t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("cent six", "SCP-106"), ("one-oh-six", "SCP-106")]
st = SousTitres(surligner={"SCP", "PRESQUE…", "ALMOST…", "KETER.", "MURS…", "WALLS…", "ROUILLER.", "RUST.", "FAIM.", "HUNGRY.",
                           "S'AMUSER.", "FUN.", "BOUGE", "MOVING…", "PLUS…", "CHOISI.", "CHOSEN", "YOU.", "DORT", "ASLEEP.",
                           "MOIS.", "MONTHS.", "VIDE,", "MIDAIR,", "IMMOBILE.", "STILL.", "BREATHING.", "RESPIRAIT", "CAFÉ", "COFFEE",
                           "PROJECTEURS", "FLOODLIGHT", "COUP.", "ONCE.", "VIDE.", "EMPTY.", "NOIRE.", "BLACK", "STAIN.", "MOI.",
                           "ME.", "MESSAGE.", "BAS.", "DOWN.", "COMMENTAIRE.", "COMMENTS.", "?", "!"})
_SP = {k: dict(v, texte=[x.replace("Kéter", "Keter").replace(" :", " :") for x in (v["texte"] if isinstance(v["texte"], list) else [v["texte"]])])
       for k, v in SPECS.items() if k != 'blocs'}
sous_titres_auto(st, _SP, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    m = 3*60 + 12 + int(max(0, t - TL['fiche'])*0.9)
    return f"{(m // 60) % 24:02d}:{m % 60:02d}"

# ---------------------------------------------------------------- elements propres a l'episode
def hall_fond(c, t, lumiere=0.0, cellule_occ=True, zoomv=1.0):
    """Le hall : cellule cubique de plomb suspendue entre des supports electromagnetiques, projecteurs autour.
    lumiere 0 -> 1 : projecteurs allumes (tout devient blanc)."""
    c.save(); zoom(c, zoomv, 540, 900)
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgba(0, 0.04, 0.05, 0.07, 1); g.add_color_stop_rgba(1, 0.01, 0.01, 0.02, 1)
    c.set_source(g); c.paint()
    for x in (120, 960):                                       # piliers
        c.set_source_rgba(0.09, 0.1, 0.13, 1); c.rectangle(x - 40, 0, 80, 1920); c.fill()
    for (ax, ay, bx, by) in ((540, 0, 540, 600), (540, 1200, 540, 1500), (120, 900, 330, 900), (960, 900, 750, 900)):
        c.set_source_rgba(0.3, 0.7, 1, 0.25 + 0.1*math.sin(t*9 + ax)); c.set_line_width(26); c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
        c.set_source_rgba(0.75, 0.92, 1, 0.8); c.set_line_width(5); c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
    flotte = 10*math.sin(t*1.3)
    def cube(c, sh, a):
        rrect(c, 330, 690 + flotte, 420, 420, 18); fillc(c, sh, hexc('4a4f57'), a); c.fill()
    shadowed(c, cube, 12, 16, 0.6)
    c.set_source_rgba(0.25, 0.27, 0.3, 1); c.set_line_width(4)
    for k in range(1, 4): c.move_to(330, 690 + flotte + k*105); c.line_to(750, 690 + flotte + k*105); c.stroke()
    c.set_source_rgba(0.08, 0.1, 0.12, 1); c.arc(540, 900 + flotte, 70, 0, 2*math.pi); c.fill()   # hublot
    c.set_source_rgba(0.6, 0.65, 0.7, 1); c.set_line_width(10); c.arc(540, 900 + flotte, 70, 0, 2*math.pi); c.stroke()
    if cellule_occ: scp106.yeux(c, 540, 895 + flotte, 0.35, ouverture=0.0)
    for k, (x, y) in enumerate(((150, 360), (930, 360), (150, 1420), (930, 1420), (330, 200), (750, 200))):
        on = lumiere > 0 and (k/6 < lumiere*1.2)
        c.set_source_rgba(0.15, 0.16, 0.18, 1); c.arc(x, y, 78, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*((1, 0.98, 0.9, 1) if on else (0.25, 0.27, 0.3, 1))); c.arc(x, y, 58, 0, 2*math.pi); c.fill()
        if on:
            gg = cairo.RadialGradient(x, y, 20, x, y, 700); gg.add_color_stop_rgba(0, 1, 1, 0.95, 0.6); gg.add_color_stop_rgba(1, 1, 1, 0.95, 0)
            c.set_source(gg); c.paint()
    c.set_source_rgba(0.12, 0.13, 0.16, 1); c.rectangle(0, 1500, 1080, 40); c.fill()          # passerelle
    c.set_line_width(6); c.set_source_rgba(0.35, 0.37, 0.42, 1)
    c.move_to(0, 1400); c.line_to(1080, 1400); c.stroke()
    for x in range(30, 1080, 110): c.move_to(x, 1400); c.line_to(x, 1500); c.stroke()
    hazard(c, 0, 1540, 1080, 26)
    c.restore()

def hublot(c, t, occupe=True, lumiere=0.0, ouverture=0.0, taches=0.0):
    """Gros plan par le hublot de la cellule : lui, debout, immobile... ou la cellule vide (flaque, murs ronges)."""
    c.set_source_rgba(*hexc('3e434b')); c.paint()
    for x in range(60, 1080, 160):
        for y in range(120, 1900, 160): c.set_source_rgba(0.55, 0.58, 0.62, 1); c.arc(x, y, 10, 0, 2*math.pi); c.fill()
    c.save(); c.arc(540, 880, 430, 0, 2*math.pi); c.clip()
    k = 0.12 + 0.75*lumiere
    c.set_source_rgba(0.25*k + 0.02, 0.26*k + 0.02, 0.24*k + 0.02, 1); c.paint()
    c.set_source_rgba(0.18*k + 0.03, 0.18*k + 0.03, 0.17*k + 0.03, 1); c.rectangle(0, 1150, 1080, 400); c.fill()
    if taches > 0:
        for i, (x, y, r) in enumerate(((260, 620, 60), (820, 700, 80), (700, 480, 45), (330, 1000, 70))):
            if taches > i/4: scp106.tache(c, x, y, r, 1.0, graine=20 + i, coulure=1.0)
    if occupe:
        scp106.dessiner(c, 540, 1240, 0.95, t, ouverture=ouverture, flaque=True)
    else:
        c.save(); c.translate(540, 1240); c.scale(1, 0.22); scp106.tache(c, 0, 0, 230, 1.0, graine=7); c.restore()
    g = cairo.RadialGradient(540, 880, 100, 540, 880, 460); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.7)
    c.set_source(g); c.paint()
    c.set_source_rgba(0.6, 0.75, 0.8, 0.10); c.move_to(300, 600); c.line_to(420, 520); c.line_to(560, 1200); c.line_to(440, 1260); c.fill()
    c.restore()
    c.set_source_rgba(0.62, 0.66, 0.72, 1); c.set_line_width(50); c.arc(540, 880, 455, 0, 2*math.pi); c.stroke()
    c.set_source_rgba(0.2, 0.22, 0.25, 1); c.set_line_width(8); c.arc(540, 880, 482, 0, 2*math.pi); c.stroke()
    for a in range(12):
        x, y = 540 + 455*math.cos(a*math.pi/6), 880 + 455*math.sin(a*math.pi/6)
        c.set_source_rgba(0.3, 0.32, 0.36, 1); c.arc(x, y, 11, 0, 2*math.pi); c.fill()

def etincelles(c, t, t0, x, y, n=14):
    if t < t0 or t > t0 + 0.9: return
    r = random.Random(int(t*30)); u = (t - t0)/0.9
    c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        a = r.uniform(-math.pi, 0); L_ = r.uniform(40, 160)*(1 - u)
        c.set_source_rgba(1, 0.85 + 0.15*r.random(), 0.3, 1 - u)
        c.move_to(x, y); c.line_to(x + L_*math.cos(a), y + L_*math.sin(a)); c.stroke()

def telephone(c, t, t0, lignes, apparu):
    """Telephone tenu a la main, ecran de message (les autres personnages ne parlent que par texte)."""
    u = eout(seg(t, t0, t0 + 0.4))
    c.save(); c.translate(540, 900 + (1 - u)*1200); c.rotate(-0.05)
    def corps(c, sh, a):
        rrect(c, -300, -560, 600, 1120, 60); fillc(c, sh, hexc('15171c'), a); c.fill()
        c.move_to(-340, 300); c.curve_to(-380, 520, -200, 700, 0, 720); c.line_to(0, 1100); c.line_to(-420, 1100); c.close_path()
        fillc(c, sh, SKIN, a); c.fill()
    shadowed(c, corps, 12, 16, 0.5)
    c.set_source_rgba(*hexc('0d1a12')); rrect(c, -260, -500, 520, 960, 30); c.fill()
    if apparu:
        v = eback(seg(t, TL['texto'], TL['texto'] + 0.3))
        c.save(); c.translate(0, -120); c.scale(max(v, 0.01), max(v, 0.01))
        c.set_source_rgba(*hexc('f4efe0')); rrect(c, -230, -200, 460, 420, 26); c.fill()
        text(c, lignes[0], -200, -130, 34, hexc('4a4a4a'), fnt='DejaVu Sans Mono', align='l', bold=True)
        text(c, lignes[1], 0, -10, 56 if len(lignes[1]) < 12 else 44, INK, fnt='Archivo Black')
        text(c, lignes[2], 0, 110, 96, RED, fnt='Archivo Black')
        c.restore()
    else:
        for k in range(3):
            if int(t*4 + k) % 3: c.set_source_rgba(0.5, 0.9, 0.6, 0.9); c.arc(-60 + k*60, -100, 18, 0, 2*math.pi); c.fill()
    c.restore()

# ---------------------------------------------------------------- scenes
FICHE = Fiche("SCP-106", TX['surnom'], "KETER", "", lambda c, cx, fy, s: scp106.dessiner(c, cx, fy, s*1.05, flaque=False),
              t_entree=0, t_surnom=0, t_classe=0, t_regle=1e9, t_tampon=0)
def scene_fiche(c, t):
    t0 = TL['fiche']
    c.set_source_rgba(*hexc('14171d')); c.paint()
    F = FICHE; F.t_entree = t0; F.t_surnom = t0 + 0.25; F.t_classe = t0 + 0.6; F.t_tampon = TL['plaisir']
    F.dessiner(c, t)
    c.save(); c.translate(540, 900); c.rotate(-0.03)
    for i, (s, tt) in enumerate(zip(TX['faits'], (TL['murs'], TL['rouille'], TL['plaisir'] - 0.5))):
        a = seg(t, tt, tt + 0.25)
        if a > 0: text(c, s, -400, 200 + i*72, 50 if len(s) < 24 else 42, col(RED, a=a), fnt='Archivo Black', align='l')
    if t >= TL['rouille']:                                    # la rouille ronge le coin de la fiche
        u = eout(seg(t, TL['rouille'], TL['rouille'] + 2.5))
        scp106.tache(c, 380, -480, 40 + 120*u, 1.0, graine=4, coulure=u)
        scp106.tache(c, 300, -540, 20 + 60*u, 1.0, graine=5)
    c.restore()

def scene_regle(c, t):
    """Gros plan dans le noir : le visage, yeux fermes... qui s'ouvrent sur « deja choisi »."""
    c.set_source_rgba(0.015, 0.012, 0.01, 1); c.paint()
    ouvert = t >= TL['choisi']
    z = 1.0 + 0.04*(t - TL['regle']) + (0.15*eout(seg(t, TL['choisi'], TL['choisi'] + 0.4)) if ouvert else 0)
    c.save(); zoom(c, z, 540, 1100)
    g = cairo.RadialGradient(560, 900, 40, 560, 1100, 700); g.add_color_stop_rgba(0, 0.35, 0.3, 0.22, 0.35*flicker(t, 0.15, 0.5, 3))
    g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
    scp106.dessiner(c, 470, 2620, 2.5, t, ouverture=1.0 if ouvert else 0.0, flaque=False, sourire=1.0 if ouvert else 0.0)
    c.restore()
    obscurite(c, 560, 1080, 900, 0.85)
    if ouvert: rouge(c, t, 0.4*clamp(1 - (t - TL['choisi'])/1.5) + 0.12)
    text(c, TX['regle1'], 540, 280, 50, YEL, fnt='Archivo Black', stroke=8)
    if t >= V['l4'] + 0.4: text(c, TX['regle2'], 540, 400, 78 if L == 'fr' else 80, BLANC, stroke=12)
    if ouvert:
        w = eback(seg(t, TL['choisi'], TL['choisi'] + 0.3)); c.save(); c.translate(540, 530); c.scale(max(w, .01), max(w, .01))
        text(c, TX['regle3'], 0, 0, 80 if L == 'fr' else 76, RED, stroke=12); c.restore()

def flux_cellule(c, t, w, h):
    c.set_source_rgba(0.12, 0.14, 0.13, 1); c.paint()
    scp106.dessiner(c, w/2, h - 20, 0.36, t, ouverture=0.0)
def flux_hall(c, t, w, h):
    c.save(); c.scale(w/1080, h/1920*1.6); c.translate(0, -300); hall_fond(c, t); c.restore()
def flux_compteur(c, t, w, h):
    text(c, TX['cam'][2], w/2, 110, 34, hexc('7dffa0'), fnt='DejaVu Sans Mono', bold=True)
    s = int(t*7) % 60
    text(c, f"92 {TX['j']} 03:{s:02d}", w/2, 200, 60, RED, fnt='DejaVu Sans Mono', bold=True)
def flux_message(c, t, w, h):
    n = int(clamp((t - TL['controle'] - 0.5)/1.6)*sum(len(l) for l in TX['msg'])); k = 0
    for i, l in enumerate(TX['msg']):
        s = l[:max(0, n - k)]; k += len(l)
        text(c, s, 18, 90 + i*52, 30 if i else 26, RED if i == 3 else hexc('7dffa0'), fnt='DejaVu Sans Mono', align='l', bold=True)

def scene_controle(c, t):
    salle_controle(c, t, flux=(flux_cellule, flux_hall, flux_compteur, flux_message))
    # zoom sur l'ecran du message pendant qu'il s'ecrit
    stagiaire_pied(c, t, 820, 1900, 0.62, 'debout', 'dos', objet='cafe')
    a = seg(t, TL['controle'] + 0.4, TL['controle'] + 0.7)
    if a > 0:
        c.save(); c.translate(60, 1210); c.set_source_rgba(0, 0, 0, 0.85*a); rrect(c, 0, 0, 640, 300, 18); c.fill()
        c.set_source_rgba(0.49, 1, 0.63, 0.9*a); c.set_line_width(4); rrect(c, 0, 0, 640, 300, 18); c.stroke()
        n = int(clamp((t - TL['controle'] - 0.6)/1.8)*sum(len(l) for l in TX['msg'])); k = 0
        for i, l in enumerate(TX['msg']):
            s = l[:max(0, n - k)]; k += len(l)
            text(c, s, 30, 70 + i*64, 38 if i else 32, RED if i == 3 else hexc('7dffa0'), fnt='DejaVu Sans Mono', align='l', bold=True)
        c.restore()

def scene_hall(c, t):
    hall_fond(c, t, zoomv=1.0 + 0.03*(t - TL['hall']))
    stagiaire_pied(c, t, 230, 1500, 0.42, 'lampe', 'profil', expression='inquiet', objet='lampe')
    a = seg(t, TL['hall'] + 0.5, TL['hall'] + 0.8)
    text(c, TX['couches'], 540, 200, 40 if L == 'fr' else 36, col(YEL, a=a), fnt='Archivo Black', stroke=7)
    a = seg(t, TL['projo'], TL['projo'] + 0.3)
    if a > 0:
        text(c, TX['lumens'], 930, 1300, 40, col(YEL, a=a), fnt='Archivo Black', align='r', stroke=7)
        c.set_source_rgba(*col(YEL, a=a)); c.set_line_width(5); c.move_to(930, 1330); c.line_to(930, 1360); c.stroke()

def scene_vitre(c, t):
    z = 1.0 + 0.05*(t - TL['vitre'])
    c.save(); zoom(c, z, 540, 900); hublot(c, t, occupe=True, ouverture=0.0); c.restore()
    stagiaire_pied(c, t, 150, 1960, 0.7, 'debout', 'profil', expression='inquiet', regard=(1, -0.3), sueur=True)
    text(c, TX['immobile'], 540, 300, 50, RED, fnt='DejaVu Sans Mono', bold=True, stroke=6)

def scene_console(c, t):
    apres = t >= TL['renverse']
    c.set_source_rgba(*hexc('161a21')); c.paint()
    c.set_source_rgba(*hexc('232831')); rrect(c, 80, 240, 920, 520, 20); c.fill()
    for k in range(12):
        x = 150 + (k % 6)*150; y = 360 + (k // 6)*150
        c.set_source_rgba(0.1, 0.1, 0.12, 1); c.arc(x, y, 34, 0, 2*math.pi); c.fill()
        on = (int(t*3) + k) % 4 != 0
        c.set_source_rgba(*((GRN if k % 3 else YEL) if on else (0.2, 0.2, 0.2, 1))); c.arc(x, y, 20, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0.05, 0.05, 0.06, 1); rrect(c, 150, 620, 780, 110, 12); c.fill()
    text(c, TX['panneau'] + " : " + ("ON" if apres else "OFF"), 540, 695, 52, RED if apres else hexc('7a8290'), fnt='DejaVu Sans Mono', bold=True)
    etincelles(c, t, TL['renverse'] + 0.15, 380, 700); etincelles(c, t, TL['renverse'] + 0.35, 720, 680)
    stagiaire(c, t, regard=(0.4, 0.6) if not apres else (0.2, -0.6), expression='neutre' if not apres else 'bouche_o',
              sueur=TL['renverse'] + 0.2, gobelet_tombe=TL['renverse'] - 0.35, tremble=apres)

def scene_allume(c, t):
    lum = clamp((t - TL['allume'])/(TL['flash'] - TL['allume']))
    hall_fond(c, t, lumiere=lum, zoomv=1.08)
    stagiaire_pied(c, t, 230, 1500, 0.42, 'peur', 'profil', expression='panique')
    if t >= TL['flash']:
        c.set_source_rgba(1, 1, 0.97, clamp(1.0 - 0.35*(t - TL['flash']))); c.paint()

def scene_vide(c, t):
    hublot(c, t, occupe=False, lumiere=0.8, taches=1.0)
    a = clamp(1 - (t - TL['vide'])/0.4)                       # le blanc s'efface
    if a > 0: c.set_source_rgba(1, 1, 0.97, a); c.paint()
    o = eout(seg(t, TL['vide'] + 0.2, TL['ouvre']))           # paupieres qui se rouvrent
    if o < 1:
        h = 960*(1 - o); c.set_source_rgba(0, 0, 0, 1); c.rectangle(0, 0, 1080, h); c.fill(); c.rectangle(0, 1920 - h, 1080, h); c.fill()
    if t >= TL['vide_coup']:
        rouge(c, t, 0.45)
        u = eback(seg(t, TL['vide_coup'], TL['vide_coup'] + 0.3))
        c.save(); c.translate(540, 1460); c.rotate(-0.06); c.scale(max(u, .01), max(u, .01))
        c.set_source_rgba(*RED); c.set_line_width(12); rrect(c, -260, -90, 520, 170, 16); c.stroke()
        text(c, TX['vide'], 0, 45, 120, RED, fnt='Anton'); c.restore()

def scene_mur(c, t):
    c.set_source_rgba(*col(WALL, k=0.75*flicker(t, 0.1, 0.6, 11))); c.paint()
    c.set_source_rgba(*col(WALL2, k=0.8)); c.rectangle(0, 1500, 1080, 420); c.fill()
    hazard(c, 0, 1480, 1080, 24)
    pos = [(180, 280, 70), (420, 420, 60), (250, 640, 80), (520, 800, 70), (640, 1020, 90), (720, 1250, 80)]
    for i, (tt, (x, y, r)) in enumerate(zip(TACHES, pos)):
        u = eout(seg(t, tt, tt + 0.5))
        if u > 0: scp106.tache(c, x, y, r*u, 1.0, graine=30 + i, coulure=clamp((t - tt)/2.0))
    peur = t >= TL['vers_moi']
    stagiaire_pied(c, t, 880, 1820, 0.72, 'peur' if peur else 'debout', 'profil', expression='panique' if peur else 'inquiet',
                   regard=(-0.8, -0.6), sueur=True, sens=-1)
    if peur: rouge(c, t, 0.3)

def scene_message(c, t):
    c.set_source_rgba(*col(WALL, k=0.35)); c.paint()
    scp106.tache(c, 120, 260, 110, 1.0, graine=31, coulure=1.0); scp106.tache(c, 980, 520, 90, 1.0, graine=32, coulure=1.0)
    telephone(c, t, TL['msg'], TX['texto'], t >= TL['texto'])
    if t >= TL['texto']: rouge(c, t, 0.25)

def scene_pieds(c, t):
    couloir_fond(c, t, 0.45)
    u = eout(seg(t, TL['flaque'], TL['flaque'] + 2.5))
    c.save(); c.translate(540, 1720); c.scale(1, 0.28); scp106.tache(c, 0, 0, 120 + 360*u, 1.0, graine=40); c.restore()
    y = TL['yeux']
    stagiaire_pied(c, t, 540, 1700, 0.74, 'debout', 'face', expression='panique' if t >= y else 'inquiet', regard=(0, -1),
                   sueur=True)
    if t >= y - 0.4:
        scp106.emerge(c, 540, 1790, 1.5, eout(seg(t, y - 0.4, y + 0.3)), t)
    if t >= y: rouge(c, t, 0.25)
    obscurite(c, 540, 1500, 1100, 0.75)

def scene(c, t):
    if t < TL['fiche']: roulette.dessiner(c, t)
    elif t < TL['regle']: scene_fiche(c, t)
    elif t < TL['controle']: scene_regle(c, t)
    elif t < TL['hall']: scene_controle(c, t)
    elif t < TL['vitre']: scene_hall(c, t)
    elif t < TL['console']: scene_vitre(c, t)
    elif t < TL['allume']: scene_console(c, t)
    elif t < TL['vide']: scene_allume(c, t)
    elif t < TL['mur']: scene_vide(c, t)
    elif t < TL['msg']: scene_mur(c, t)
    elif t < TL['pieds']: scene_message(c, t)
    elif t < TL['breche']: scene_pieds(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-106")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['fiche'] <= t < TL['breche'] and not (TL['regle'] <= t < TL['controle']): hud(c, t, JOUR, heure(t))
    if TL['controle'] <= t < TL['breche']:
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

# ---------------------------------------------------------------- son (sons purs uniquement)
def goutte(b, at, g=0.35, f0=900):
    """Goutte visqueuse : petit son pur qui descend."""
    L_ = int(0.18*SR); k = np.arange(L_)/SR; f = f0 - 600*k/0.18
    b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k/0.05), at, g)

def clac(b, at, g=0.5):
    """Gros interrupteur de projecteur."""
    L_ = int(0.12*SR); k = np.arange(L_)/SR
    b._add(b.sfx, np.sin(2*np.pi*120*k)*np.exp(-k/0.03) + 0.4*np.sin(2*np.pi*2400*k)*np.exp(-k/0.006), at, g)

def crepite(b, at, n=10, g=0.25):
    """Etincelles : impulsions carrees tres courtes."""
    r = random.Random(3); L_ = int(0.02*SR); k = np.arange(L_)/SR
    for i in range(n): b._add(b.sfx, np.sign(np.sin(2*np.pi*r.uniform(2500, 4500)*k))*np.exp(-k/0.006), at + i*r.uniform(0.03, 0.07), g)

def bourdon(b, debut, fin, g=0.18):
    """Bourdonnement grave des aimants (deux sinus, aucun bruit)."""
    L_ = int((fin - debut)*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/0.4)*np.minimum(1, (fin - debut - k)/0.4)
    b._add(b.sfx, (np.sin(2*np.pi*60*k) + 0.5*np.sin(2*np.pi*120*k) + 0.2*np.sin(2*np.pi*180.5*k))*env, debut, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    b.tampon(TL['fiche'] + 0.35, 0.6); b.tampon(TL['plaisir'], 0.8)
    for k in range(4): goutte(b, TL['rouille'] + 0.2 + k*0.45, 0.3, 800 - k*60)
    b.battement(TL['regle'] + 0.3, n=int((TL['choisi'] - TL['regle'] - 0.3)/0.55), ecart=0.55, g=0.5)
    montee(b, TL['choisi'] - 0.9, 0.9, 0.3); stinger(b, TL['choisi'], 1.0)
    bips(b, TL['controle'] + 0.5, 5, 0.3); b.tics([TL['controle'] + 0.7 + k*0.08 for k in range(20)], 0.12)
    bourdon(b, TL['hall'], TL['console'])
    tictac(b, TL['vitre'] + 0.3, TL['console'], 0.5, 0.25)
    b.musique(debut=TL['arret'], fin=TL['allume'])
    boing(b, TL['renverse'] - 0.1, 0.4, 260); b.tampon(TL['renverse'] + 0.05, 0.6); crepite(b, TL['renverse'] + 0.15, 14, 0.25)
    n = 6
    for k in range(n): clac(b, TL['allume'] + k*(TL['flash'] - TL['allume'])/n, 0.45)
    stinger(b, TL['flash'], 0.8)
    b.battement(TL['vide'] + 0.3, n=int((TL['vide_coup'] - TL['vide'] - 0.3)/0.5), ecart=0.5, g=0.5)
    montee(b, TL['vide_coup'] - 0.8, 0.8, 0.3); stinger(b, TL['vide_coup'], 0.9)
    for i, tt in enumerate(TACHES): goutte(b, tt, 0.4, 700 - i*50)
    stinger(b, TL['vers_moi'], 0.6)
    b.carillon(TL['texto'], 0.4); stinger(b, TL['texto'] + 0.05, 0.5)
    b.battement(TL['pieds'], n=int((TL['yeux'] - TL['pieds'])/0.42), ecart=0.42, g=0.6)
    for k in range(3): goutte(b, TL['flaque'] + 0.4 + k*0.7, 0.35, 600)
    montee(b, TL['yeux'] - 0.8, 0.8, 0.35); stinger(b, TL['yeux'], 1.0)
    b.sirene(TL['breche'], 1.2); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "IL EST DÉJÀ\nSOUS TES PIEDS…", "en": "HE'S ALREADY\nUNDER YOUR FEET…"}
MINI = {"fr": "IL EST SOUS TES PIEDS", "en": "HE'S UNDER YOUR FEET"}

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour08-scp106-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : il remonte de la flaque, deux yeux pales, gros plan (titre en bas)
            couloir_fond(c, t, 0.35)
            c.save(); c.translate(540, 1250); c.scale(1, 0.3); scp106.tache(c, 0, 0, 460, 1.0, graine=40); c.restore()
            c.save(); c.rectangle(0, 0, 1080, 1262); c.clip()          # il remonte de la flaque : tete et epaules seulement
            scp106.dessiner(c, 470, 2420, 2.0, t, ouverture=1.0, flaque=False, sourire=0.4); c.restore()
            obscurite(c, 540, 1000, 1000, 0.7); rouge(c, t, 0.2)
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-106", TX['surnom'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=520)); sys.exit()
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['murs'] + 0.3, TL['plaisir'] + 0.4, V['l4'] + 1.0, TL['choisi'] + 0.5,
            TL['controle'] + 2.5, TL['projo'] + 0.5, TL['vitre'] + 1.2, TL['renverse'] + 0.3, TL['flash'] - 0.3, TL['flash'] + 0.3,
            TL['vide_coup'] + 0.4, TL['vers_moi'] + 0.1, TL['texto'] + 0.5, V['m9'] + 0.5, T_ACCROCHE, TL['breche'] + 0.5,
            TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

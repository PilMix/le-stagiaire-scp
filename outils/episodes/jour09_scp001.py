"""Jour 9 : SCP-001 « Le Gardien de la Porte » / « The Gate Guardian » (proposition de Dr Clef) — episode bilingue
(SCP_LANGUE=fr|en), version longue (>= 61 s, cible 65-75 s). SCP demande en commentaire (Instagram FR).
Decors differents des Jours 7-8 (ni fiche, ni schema, ni talkie, ni salle de controle, ni couloir, ni hublot) : tout se
passe DEHORS, dans le desert au crepuscule.
Roulette « presque » -> travelling vertical sur le geant (epee en feu, ailes de lumiere) -> recul : la porte qu'il garde
-> regle sur une carte satellite : cercle rouge de 1 km, un point le franchit et disparait (coup) -> GPS : ordre du
superviseur (recuperer un drone) -> « 100 m de marge » -> vue aux jumelles : tete baissee, il dort ? -> marche dans le sable
jusqu'au drone, une voix dans sa tete -> « OUBLIE. » en enorme (coup) -> cafe renverse sur le GPS (coup) -> le GPS se
rallume : 1 001 m (coup) -> il n'a pas bouge : c'est le geant qui a avance (coup) -> il releve la tete, yeux et ailes
(coup) -> BRECHE -> ecran de fin. Rien de gore : personne n'est touche a l'ecran, un point qui s'efface sur une carte.
Usage : SCP_LANGUE=fr python3 jour09_scp001.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json, random
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp001

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 9
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE GARDIEN DE LA PORTE", court="LE GARDIEN", hauteur="≈ 300 M", ailes="AILES DE LUMIÈRE", epee="ÉPÉE EN FEU",
            regle1="POUR SURVIVRE :", regle2="JAMAIS À MOINS", regle2b="D'1 KILOMÈTRE.", regle3="SINON… TU N'EXISTES PLUS.",
            ordre=["SUPERVISEUR :", "RÉCUPÈRE LE", "DRONE-47.", "NE FRANCHIS PAS", "LA LIGNE."], dist="DIST.", marge="MARGE : 100 M",
            marge1="MARGE : 1 M", immobile="IMMOBILE", limite="LIMITE 1 KM", oublie="OUBLIE.", hud="SITE-0 · JOUR {n} · {h}",
            avant="AVANT", derriere="DERRIÈRE : ???", carte="SATELLITE · SITE-0", efface="SIGNAL PERDU"),
 'en': dict(surnom="THE GATE GUARDIAN", court="THE GUARDIAN", hauteur="≈ 300 M", ailes="WINGS OF LIGHT", epee="FLAMING SWORD",
            regle1="HOW TO SURVIVE:", regle2="NEVER GET WITHIN", regle2b="ONE KILOMETER.", regle3="OR YOU STOP EXISTING.",
            ordre=["SUPERVISOR:", "FETCH", "DRONE-47.", "DO NOT CROSS", "THE LINE."], dist="DIST.", marge="MARGIN: 100 M",
            marge1="MARGIN: 1 M", immobile="MOTIONLESS", limite="1 KM LIMIT", oublie="FORGET.", hud="SITE-0 · DAY {n} · {h}",
            avant="BEFORE", derriere="BEHIND IT: ???", carte="SATELLITE · SITE-0", efface="SIGNAL LOST"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.3)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.35)
TL['geant'] = e + 0.3; e = dire('l3', TL['geant'] + 0.4)
TL['haut'] = V['l3'] + D['l3']*0.3; TL['ailes'] = V['l3'] + D['l3']*0.55; TL['epee'] = V['l3'] + D['l3']*0.85
e = dire('l3b', e + 0.3); TL['derriere'] = V['l3b'] + D['l3b']*0.6
TL['regle'] = e + 0.45; e = dire('l4', TL['regle'] + 0.3)
e = dire('l5', e + 0.2); TL['efface'] = V['l5'] + D['l5']*0.55                                            # COUP 1
TL['gps'] = e + 0.5; e = dire('m1', TL['gps'] + 0.4)
TL['marge'] = e + 0.3; e = dire('m2', TL['marge'] + 0.2)
TL['jumelles'] = e + 0.4; e = dire('m3', TL['jumelles'] + 0.3)
TL['marche'] = e + 0.4; e = dire('m4', TL['marche'] + 0.3)
TL['ramasse'] = V['m4'] + D['m4']*0.3; TL['voix'] = V['m4'] + D['m4']*0.72
TL['mot'] = e + 0.2; e = dire('m5', TL['mot'] + 0.1); TL['oublie'] = e + 0.15                            # COUP 2
TL['cafe'] = TL['oublie'] + 1.4; e = dire('m6', TL['cafe'] + 0.2)
TL['sursaut'] = V['m6'] + D['m6']*0.15; TL['renverse'] = V['m6'] + D['m6']*0.75                            # COUP 3
TL['rallume'] = e + 0.4; e = dire('m7', TL['rallume'] + 0.3); TL['chiffre'] = V['m7'] + D['m7']*0.5      # COUP 4
TL['avance'] = e + 0.4; e = dire('m8', TL['avance'] + 0.3); TL['pas'] = V['m8'] + D['m8']*0.62           # COUP 5
TL['releve'] = e + 0.3; e = dire('m9', TL['releve'] + 0.1); TL['yeux'] = e + 0.2                          # COUP 6
T_ACCROCHE = TL['yeux'] + 0.75                  # tete relevee, yeux et ailes, sans sous-titre
TL['breche'] = TL['yeux'] + 1.5; TL['fin'] = TL['breche'] + 1.3
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6
SURVIE = [(TL['gps'], 90), (TL['marge'], 96), (TL['jumelles'], 81), (TL['voix'], 55), (TL['oublie'], 38), (TL['renverse'], 24),
          (TL['chiffre'], 9), (TL['pas'], 3), (TL['yeux'], 0)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['efface'], 0.9), (TL['voix'], 0.4), (TL['oublie'], 1.0), (TL['renverse'], 0.6),
           (TL['chiffre'], 0.8), (TL['pas'], 1.0), (TL['yeux'], 1.0), (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0), (TL['rallume'], TL['rallume'] + 0.25, 0.6)])

roulette = RoulettePresque("SCP-001", TX['court'], "KETER", lambda c, cx, fy: scp001.dessiner(c, cx, fy, 0.36, 0.0, ombre=False),
                           JOUR, t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("zéro zéro un", "SCP-001"), ("zero-zero-one", "SCP-001")]
st = SousTitres(surligner={"SCP", "SCP-001", "PRESQUE…", "ALMOST…", "KETER.", "GÉANT", "GIANT,", "AILES", "WINGS", "LUMIÈRE…", "LIGHT…",
                           "FEU.", "FIRE.", "PORTE.", "GATE.", "DERRIÈRE.", "BEHIND", "JAMAIS", "NEVER", "KILOMÈTRE.", "KILOMETER",
                           "N'EXISTES", "EXISTING.", "DRONE", "MARGE.", "SPARE.", "FACILE.", "EASY.", "DORMIR.", "ASLEEP.", "VOIX",
                           "VOICE", "TÊTE.", "HEAD.", "MOT.", "WORD.", "CAFÉ", "COFFEE", "GPS.", "DISPARU.", "GONE.", "LUI…",
                           "AVANCÉ.", "CLOSER.", "COMMENTAIRE.", "COMMENTS.", "?", "!"})
_SP = {k: dict(v, texte=[x.replace("Kéter", "Keter") for x in (v["texte"] if isinstance(v["texte"], list) else [v["texte"]])])
       for k, v in SPECS.items() if k != 'blocs'}
if 'p1' not in _SP: _SP['p1'] = {"texte": [L == 'fr' and "Ah non... presque..." or "Oh no... almost..."]}
sous_titres_auto(st, _SP, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    m = 18*60 + 41 + int(max(0, t - TL['gps'])*0.9)
    return f"{(m // 60) % 24:02d}:{m % 60:02d}"

def hud0(c, t):
    c.set_source_rgba(0, 0, 0, 0.55); rrect(c, 40, 60, 470, 64, 10); c.fill()
    if int(t*2) % 2 == 0: c.set_source_rgba(*RED); c.arc(76, 92, 12, 0, 2*math.pi); c.fill()
    text(c, TX['hud'].format(n=JOUR, h=heure(t)), 100, 104, 32, hexc('f2f2f2'), fnt='DejaVu Sans Mono', align='l', bold=True)

# ---------------------------------------------------------------- elements propres a l'episode
def desert(c, t, horizon=1150, k=1.0, soleil=True):
    """Desert au crepuscule : ciel sombre -> braise a l'horizon, dunes en papier decoupe."""
    g = cairo.LinearGradient(0, 0, 0, horizon)
    g.add_color_stop_rgba(0, 0.04*k, 0.04*k, 0.10*k, 1); g.add_color_stop_rgba(0.7, 0.22*k, 0.12*k, 0.14*k, 1)
    g.add_color_stop_rgba(1, 0.62*k, 0.33*k, 0.16*k, 1)
    c.set_source(g); c.rectangle(0, 0, 1080, horizon + 2); c.fill()
    if soleil:
        gg = cairo.RadialGradient(820, horizon, 10, 820, horizon, 420); gg.add_color_stop_rgba(0, 1, 0.6, 0.25, 0.55*k)
        gg.add_color_stop_rgba(1, 1, 0.6, 0.25, 0); c.set_source(gg); c.rectangle(0, 0, 1080, horizon); c.fill()
    for i, (couleur, amp, per, ph) in enumerate(((hexc('7a5634'), 30, 520, 0.3), (hexc('5e4129'), 45, 700, 1.7), (hexc('3e2b1c'), 60, 900, 2.9))):
        y0 = horizon + i*110
        c.move_to(0, 1920); c.line_to(0, y0)
        for x in range(0, 1081, 40): c.line_to(x, y0 - amp*math.sin(x/per*2*math.pi + ph))
        c.line_to(1080, 1920); c.close_path(); c.set_source_rgba(*col(couleur, k=k)); c.fill()

def drone(c, x, y, s=1.0, casse=True):
    """Petit drone quadricoptere (papier decoupe)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.2 if casse else 0)
    c.set_source_rgba(*hexc('2b2f36')); rrect(c, -40, -18, 80, 36, 10); c.fill()
    c.set_line_width(8); c.set_source_rgba(*hexc('2b2f36'))
    for sx in (-1, 1):
        c.move_to(sx*30, -6); c.line_to(sx*78, -30); c.stroke()
        c.set_source_rgba(0.6, 0.65, 0.7, 0.8); c.save(); c.translate(sx*78, -34); c.scale(1, 0.25); c.arc(0, 0, 40, 0, 2*math.pi); c.restore(); c.fill()
        c.set_source_rgba(*hexc('2b2f36'))
    c.set_source_rgba(*RED); c.arc(0, 0, 7, 0, 2*math.pi); c.fill()
    c.restore()

def gps(c, x, y, s, t, ecran, rot=-0.05, main=True):
    """GPS de terrain jaune tenu a la main ; ecran(c, w, h) dessine le contenu (zone 520 x 640)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def corps(c, sh, a):
        c.rectangle(170, -560, 50, 170); fillc(c, sh, hexc('1b1f25'), a); c.fill()                       # antenne
        rrect(c, -320, -420, 640, 980, 70); fillc(c, sh, hexc('e0b232'), a); c.fill()
        if main:
            c.move_to(-360, 300); c.curve_to(-400, 520, -220, 700, 0, 720); c.line_to(0, 1100); c.line_to(-440, 1100); c.close_path()
            fillc(c, sh, SKIN, a); c.fill()
    shadowed(c, corps, 12, 16, 0.5)
    c.set_source_rgba(*hexc('1d2026')); rrect(c, -275, -360, 550, 680, 24); c.fill()
    c.save(); c.translate(-260, -345); c.rectangle(0, 0, 520, 650); c.clip(); ecran(c, 520, 650); c.restore()
    for k in range(3):
        c.set_source_rgba(*hexc('2b2f36')); c.arc(-160 + k*160, 440, 40, 0, 2*math.pi); c.fill()
    c.restore()

def ecran_carte(c, w, h, t, dist, rouge_=False, ordre=None, n_ordre=0):
    c.set_source_rgba(0.06, 0.13, 0.08, 1); c.paint()
    vert = hexc('7dffa0')
    if ordre:
        k = 0
        for i, l in enumerate(ordre):
            s = l[:max(0, n_ordre - k)]; k += len(l)
            text(c, s, 24, 60 + i*56, 40 if i else 32, RED if i >= 3 else vert, fnt='DejaVu Sans Mono', align='l', bold=True)
    yc = 470 if ordre else 300
    c.set_source_rgba(*col(RED, a=0.9)); c.set_line_width(5); c.set_dash([14, 8]); c.arc(w/2 - 60, yc, 120, 0, 2*math.pi); c.stroke(); c.set_dash([])
    c.set_source_rgba(1, 0.9, 0.5, 1); c.arc(w/2 - 60, yc, 12, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*vert); c.arc(w/2 + 85, yc + 30, 10 + 3*math.sin(t*8), 0, 2*math.pi); c.fill()
    text(c, f"{TX['dist']} {dist}", w/2, h - 40 if ordre else 560, 44 if ordre else 56, RED if rouge_ else vert, fnt='DejaVu Sans Mono', bold=True)

def anneaux(c, t, t0, x, y, n=4, a=0.5):
    """Ondes de lumiere (la voix dans sa tete)."""
    for k in range(n):
        u = ((t - t0)*0.9 + k/n) % 1.0
        c.set_source_rgba(1, 0.95, 0.75, a*(1 - u)); c.set_line_width(10*(1 - u) + 2)
        c.arc(x, y, 60 + 900*u, 0, 2*math.pi); c.stroke()

# ---------------------------------------------------------------- scenes
def scene_geant(c, t):
    """Travelling : on part de l'epee en feu et on recule jusqu'au geant entier, puis jusqu'a la porte."""
    desert(c, t, 1300)
    u1 = eout(seg(t, TL['geant'], TL['ailes'] + 0.3)); u2 = eout(seg(t, V['l3b'] - 0.2, V['l3b'] + 1.4))
    z = 2.3 - 1.3*u1 - 0.35*u2
    c.save(); zoom(c, z, 540, 1500 - 330*u1 + 0*u2)
    ap = seg(t, V['l3b'] - 0.1, V['l3b'] + 0.8)
    if ap > 0:
        c.push_group(); scp001.porte(c, 540, 1500, 1.45, ouverture=0.08*clamp((t - TL['derriere'])/0.5), f=0.9)
        c.pop_group_to_source(); c.paint_with_alpha(ap)
    ail = eout(seg(t, TL['ailes'] - 0.2, TL['ailes'] + 0.5)); ecl = 0.45 + 0.55*clamp(1 - abs(t - TL['epee'] - 0.3)/0.8)
    scp001.dessiner(c, 540, 1500, 1.05, t, tete=0.0, ailes=0.25 + 0.6*ail, eclat=ecl)
    c.restore()
    a = seg(t, TL['haut'], TL['haut'] + 0.3)
    if a > 0 and t < V['l3b']:
        c.set_source_rgba(*col(YEL, a=a)); c.set_line_width(5)
        c.move_to(110, 450); c.line_to(110, 1450); c.stroke()
        for y in (450, 1450): c.move_to(80, y); c.line_to(140, y); c.stroke()
        c.save(); c.translate(160, 950); c.rotate(-math.pi/2); text(c, TX['hauteur'], 0, 0, 56, col(YEL, a=a), fnt='Archivo Black', stroke=8); c.restore()
    if t >= TL['derriere']:
        a = seg(t, TL['derriere'], TL['derriere'] + 0.3)
        text(c, TX['derriere'], 540, 330, 70, col(hexc('9fff9f'), a=a), fnt='Archivo Black', stroke=9)
    for cle, y in (('ailes', 300), ('epee', 400)):
        a = seg(t, TL[cle], TL[cle] + 0.3)
        if a > 0 and t < V['l3b']: text(c, TX[cle], 540, y, 60, col(YEL if cle == 'ailes' else hexc('ff8a3a'), a=a), fnt='Archivo Black', stroke=9)

def carte_sat(c, t):
    """Vue satellite (de dessus) : sable, ondulations, le geant au centre (etoile de lumiere), cercle rouge de 1 km."""
    c.set_source_rgba(*hexc('8b6b45')); c.paint()
    r = random.Random(5)
    c.set_line_width(4)
    for k in range(40):
        x, y = r.uniform(0, 1080), r.uniform(600, 1500)
        c.set_source_rgba(0.35, 0.24, 0.14, 0.35); c.move_to(x - 80, y); c.curve_to(x - 30, y - 20, x + 30, y + 20, x + 80, y); c.stroke()
    cx, cy = 540, 1020
    for rr in (150, 260):
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.set_dash([8, 8]); c.arc(cx, cy, rr, 0, 2*math.pi); c.stroke()
    c.set_dash([])
    scp001.halo(c, cx, cy, 160, 0.7)
    c.set_source_rgba(0.25, 0.22, 0.18, 1); c.rectangle(cx - 60, cy - 70, 120, 26); c.fill()        # la porte vue du dessus
    c.set_source_rgba(1, 0.95, 0.75, 1)
    for k in range(4):
        a = k*math.pi/2 + math.pi/4; c.move_to(cx, cy); c.line_to(cx + 70*math.cos(a - 0.2), cy + 70*math.sin(a - 0.2))
        c.line_to(cx + 70*math.cos(a + 0.2), cy + 70*math.sin(a + 0.2)); c.close_path(); c.fill()
    c.arc(cx, cy, 22, 0, 2*math.pi); c.fill()
    R = 380
    c.set_source_rgba(*RED); c.set_line_width(10); c.arc(cx, cy, R, 0, 2*math.pi); c.stroke()
    text(c, "1 KM", cx + R*0.72 + 20, cy - R*0.72 - 10, 58, RED, fnt='Anton', align='l', stroke=8)
    text(c, TX['carte'], 50, 1540, 30, hexc('f4efe0'), fnt='DejaVu Sans Mono', align='l', bold=True)
    return cx, cy, R

def scene_regle(c, t):
    cx, cy, R = carte_sat(c, t)
    # un point (vehicule de test) s'approche, franchit le cercle et s'efface
    u = seg(t, TL['regle'] + 0.3, TL['efface'])
    x0, y0, x1, y1 = 1000, 1480, cx + (R - 4)*math.cos(0.9), cy + (R - 4)*math.sin(0.9)
    px, py = x0 + (x1 - x0)*u, y0 + (y1 - y0)*u
    if t < TL['efface']:
        c.set_source_rgba(0.2, 1, 0.5, 1); c.arc(px, py, 18, 0, 2*math.pi); c.fill()
        c.set_source_rgba(0.2, 1, 0.5, 0.4); c.set_line_width(3); c.arc(px, py, 30 + 10*math.sin(t*10), 0, 2*math.pi); c.stroke()
    else:
        v = clamp((t - TL['efface'])/0.6)
        c.set_source_rgba(1, 1, 1, 1 - v); c.arc(x1, y1, 18 + 120*v, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*RED); c.set_line_width(6)
        c.move_to(x1 - 26, y1 - 26); c.line_to(x1 + 26, y1 + 26); c.move_to(x1 + 26, y1 - 26); c.line_to(x1 - 26, y1 + 26); c.stroke()
        text(c, TX['efface'], x1 - 40, y1 + 90, 38, RED, fnt='DejaVu Sans Mono', bold=True, stroke=6)
        rouge(c, t, 0.35*clamp(1 - (t - TL['efface'])/1.2) + 0.08)
    c.set_source_rgba(0, 0, 0, 0.55); c.rectangle(0, 180, 1080, 420 if t >= TL['efface'] else 330); c.fill()
    text(c, TX['regle1'], 540, 260, 50, YEL, fnt='Archivo Black', stroke=8)
    if t >= V['l4'] + 0.4:
        text(c, TX['regle2'], 540, 370, 76, BLANC, stroke=12); text(c, TX['regle2b'], 540, 470, 76, BLANC, stroke=12)
    if t >= TL['efface']:
        w = eback(seg(t, TL['efface'], TL['efface'] + 0.3)); c.save(); c.translate(540, 560); c.scale(max(w, .01), max(w, .01))
        text(c, TX['regle3'], 0, 0, 60 if L == 'fr' else 64, RED, stroke=10); c.restore()

def scene_gps(c, t):
    desert(c, t, 1150, 0.5)
    n = int(clamp((t - TL['gps'] - 0.5)/1.8)*sum(len(l) for l in TX['ordre']))
    gps(c, 560, 860, 1.0, t, lambda cc, w, h: ecran_carte(cc, w, h, t, "1 100 M", ordre=TX['ordre'], n_ordre=n))

def scene_marge(c, t):
    desert(c, t, 1000, 0.8)
    stagiaire(c, t, regard=(0.5, 0.3), expression='content', y=60)
    a = eback(seg(t, TL['marge'] + 0.2, TL['marge'] + 0.5))
    c.save(); c.translate(540, 330); c.rotate(-0.04); c.scale(max(a, .01), max(a, .01))
    c.set_source_rgba(*GRN); rrect(c, -360, -80, 720, 120, 18); c.fill()
    text(c, TX['marge'], 0, 0, 72, INK, fnt='Archivo Black'); c.restore()

def vue_lointaine(c, t, s_geant=0.55, fy=1230, tete=0.0, ailes=0.15, eclat=0.35, horizon=1150, k=0.85):
    desert(c, t, horizon, k)
    scp001.porte(c, 540, fy, 0.75*s_geant/0.55, f=0.8)
    scp001.dessiner(c, 540, fy, s_geant, t, tete=tete, ailes=ailes, eclat=eclat)

def scene_jumelles(c, t):
    c.set_source_rgba(0, 0, 0, 1); c.paint()
    dx = 14*math.sin(t*1.7); dy = 10*math.sin(t*2.3 + 1)
    c.save()
    c.arc(330, 880, 400, 0, 2*math.pi); c.new_sub_path(); c.arc(750, 880, 400, 0, 2*math.pi); c.clip()
    c.translate(dx, dy); zoom(c, 1.25 + 0.03*(t - TL['jumelles']), 540, 900)
    vue_lointaine(c, t, 0.75, 1300, eclat=0.3 + 0.1*math.sin(t*1.5))
    c.restore()
    c.set_source_rgba(0.6, 1, 0.7, 0.6); c.set_line_width(3)
    c.move_to(540, 700); c.line_to(540, 1060); c.move_to(440, 880); c.line_to(640, 880); c.stroke()
    text(c, "1 100 M", 540, 1380, 56, hexc('9fffb0'), fnt='DejaVu Sans Mono', bold=True)
    a = seg(t, V['m3'] + D['m3']*0.3, V['m3'] + D['m3']*0.3 + 0.3)
    text(c, TX['immobile'], 540, 380, 64, col(YEL, a=a), fnt='Archivo Black', stroke=8)

def scene_marche(c, t):
    vue_lointaine(c, t, 0.42, 1080, horizon=1000, k=0.75)
    for k in range(9):                                       # piquets de la limite (drapeaux rouges)
        x = -40 + k*150; y = 1330 - k*8
        c.set_source_rgba(0.2, 0.15, 0.1, 1); c.rectangle(x, y - 120, 10, 120); c.fill()
        c.set_source_rgba(*RED); c.move_to(x + 10, y - 120); c.line_to(x + 70, y - 100 + 6*math.sin(t*6 + k)); c.line_to(x + 10, y - 80); c.close_path(); c.fill()
    text(c, TX['limite'], 1040, 1150, 40, RED, fnt='Archivo Black', align='r', stroke=8)
    ram = t >= TL['ramasse']
    xs = 120 + 330*eout(seg(t, TL['marche'], TL['ramasse']))
    if not ram: drone(c, 560, 1560, 1.0)
    pose = 'marche' if t < TL['ramasse'] - 0.1 else 'debout'
    voix_ = t >= TL['voix']
    stagiaire_pied(c, t, xs, 1600, 0.6, pose, 'profil', expression='panique' if voix_ else ('content' if ram else 'neutre'),
                   regard=(0.6, -0.7) if voix_ else (1, 0.3), sueur=voix_)
    if ram: drone(c, xs + 110, 1250 - 6*math.sin(t*3), 0.8, casse=False)
    if voix_:
        anneaux(c, t, TL['voix'], 540, 1080 - 0.42*735, 4, 0.45)
        c.set_source_rgba(1, 0.95, 0.75, 0.15*abs(math.sin(t*9))); c.paint()

def scene_mot(c, t):
    c.set_source_rgba(0.03, 0.025, 0.02, 1); c.paint()
    anneaux(c, t, TL['mot'], 540, 900, 5, 0.35)
    if t >= TL['oublie']:
        u = eout(seg(t, TL['oublie'], TL['oublie'] + 0.25))
        c.set_source_rgba(1, 0.96, 0.82, 0.9*(1 - u)); c.paint()
        scp001.halo(c, 540, 900, 700, 0.5)
        secousse(c, t, 10*clamp(1 - (t - TL['oublie'])/1.0) + 2)
        sc = 1.6 - 0.6*u
        c.save(); c.translate(540, 900); c.scale(sc, sc)
        text(c, TX['oublie'], 0, 60, 220 if L == 'fr' else 200, BLANC, fnt='Anton', stroke=18); c.restore()

def etincelles(c, t, t0, x, y, n=14):
    if t < t0 or t > t0 + 0.9: return
    r = random.Random(int(t*30)); u = (t - t0)/0.9
    c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        a = r.uniform(-math.pi, 0); L_ = r.uniform(40, 160)*(1 - u)
        c.set_source_rgba(1, 0.85 + 0.15*r.random(), 0.3, 1 - u)
        c.move_to(x, y); c.line_to(x + L_*math.cos(a), y + L_*math.sin(a)); c.stroke()

def ecran_noir(c, w, h): c.set_source_rgba(0.02, 0.02, 0.02, 1); c.paint()

def scene_cafe(c, t):
    desert(c, t, 1000, 0.6)
    apres = t >= TL['sursaut']
    tombe = TL['renverse'] - 0.45
    c.save()
    if apres: secousse(c, t, 6*clamp(1 - (t - TL['sursaut'])/0.6))
    stagiaire(c, t, regard=(0.4, 0.7) if not apres else (0.3, -0.6), expression='inquiet' if not apres else 'panique',
              sueur=TL['sursaut'] + 0.1, gobelet_tombe=tombe, tremble=apres)
    c.restore()
    eteint = t >= TL['renverse'] + 0.3
    gps(c, 830, 1170, 0.42, t, (lambda cc, w, h: ecran_carte(cc, w, h, t, "1 100 M")) if not eteint else ecran_noir, rot=0.15, main=False)
    if t >= TL['renverse']:
        v = eout(seg(t, TL['renverse'], TL['renverse'] + 0.3))
        c.set_source_rgba(0.36, 0.2, 0.1, 0.85)
        for (x, y, r) in ((800, 1090, 90), (870, 1160, 70), (760, 1200, 60)):
            c.arc(x, y, r*v, 0, 2*math.pi); c.fill()
        etincelles(c, t, TL['renverse'] + 0.2, 830, 1100); etincelles(c, t, TL['renverse'] + 0.45, 900, 1170)

def scene_chiffre(c, t):
    desert(c, t, 1150, 0.4)
    on = t >= TL['rallume'] + 0.35 or (t >= TL['rallume'] and int(t*16) % 2)
    coup = t >= TL['chiffre']
    def ecr(cc, w, h):
        if not on: ecran_noir(cc, w, h); return
        ecran_carte(cc, w, h, t, "1 001 M" if coup else "1 0" + str(99 - min(98, int((t - TL['rallume'])*60))).zfill(2) + " M", rouge_=coup)
    gps(c, 540, 860, 1.0, t, ecr, rot=0.03)
    if coup:
        rouge(c, t, 0.3)
        w = eback(seg(t, TL['chiffre'], TL['chiffre'] + 0.3)); c.save(); c.translate(540, 260); c.rotate(-0.05); c.scale(max(w, .01), max(w, .01))
        c.set_source_rgba(*RED); rrect(c, -340, -80, 680, 120, 18); c.fill()
        text(c, TX['marge1'], 0, 0, 72, BLANC, fnt='Archivo Black'); c.restore()

def scene_avance(c, t):
    pas = t >= TL['pas']
    u = eout(seg(t, TL['pas'], TL['pas'] + 0.25)) if pas else 0.0
    desert(c, t, 1150, 0.85)
    scp001.porte(c, 540, 1180, 0.68, f=0.8)                     # la porte ne bouge pas...
    scp001.dessiner(c, 540, 1180 + 170*u, 0.5 + 0.4*u, t, tete=0.0, ailes=0.15, eclat=0.35)   # ... lui, si
    if pas:                                                     # nuage de sable a ses pieds
        v = seg(t, TL['pas'], TL['pas'] + 1.5)
        for k in range(7):
            c.set_source_rgba(0.55, 0.4, 0.25, 0.6*(1 - v)); c.arc(540 + (k - 3)*100*(1 + v), 1350 - 30*v, 60 + 80*v, 0, 2*math.pi); c.fill()
    for k in range(5):                                          # ses traces de pas : immobiles
        c.set_source_rgba(0.2, 0.13, 0.08, 0.6); c.save(); c.translate(500 + (k % 2)*70, 1900 - k*45); c.scale(1, 0.4); c.arc(0, 0, 22, 0, 2*math.pi); c.restore(); c.fill()
    stagiaire_pied(c, t, 540, 1760, 0.55, 'peur' if pas else 'debout', 'dos')
    if pas: rouge(c, t, 0.25)

def scene_releve(c, t):
    desert(c, t, 1500, 0.7)
    yx = TL['yeux']
    tete = eout(seg(t, V['m9'] + 0.2, yx))
    ail = 0.2 + 0.8*eout(seg(t, yx, yx + 0.35)); ecl = 0.4 + 0.6*eout(seg(t, yx, yx + 0.2))
    c.save(); zoom(c, 1.0 + 0.04*(t - TL['releve']), 540, 1100)
    scp001.dessiner(c, 540, 2350, 1.55, t, tete=tete, ailes=ail, eclat=ecl, yeux=clamp((t - yx + 0.1)/0.2))
    c.restore()
    stagiaire_pied(c, t, 300, 1960, 0.42, 'peur' if t >= yx else 'debout', 'dos')
    if t >= yx:
        c.set_source_rgba(1, 0.96, 0.8, 0.5*clamp(1 - (t - yx)/0.5)); c.paint()

def scene(c, t):
    if t < TL['geant']: roulette.dessiner(c, t)
    elif t < TL['regle']: scene_geant(c, t)
    elif t < TL['gps']: scene_regle(c, t)
    elif t < TL['marge']: scene_gps(c, t)
    elif t < TL['jumelles']: scene_marge(c, t)
    elif t < TL['marche']: scene_jumelles(c, t)
    elif t < TL['mot']: scene_marche(c, t)
    elif t < TL['cafe']: scene_mot(c, t)
    elif t < TL['rallume']: scene_cafe(c, t)
    elif t < TL['avance']: scene_chiffre(c, t)
    elif t < TL['releve']: scene_avance(c, t)
    elif t < TL['breche']: scene_releve(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-001")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['gps'] <= t < TL['breche'] and not (TL['mot'] <= t < TL['cafe']): hud0(c, t)
    if TL['gps'] <= t < TL['breche']:
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

# ---------------------------------------------------------------- son (sons purs uniquement)
def accord(b, at, duree, g=0.3, fonds=(220.0, 277.2, 329.6, 440.0)):
    """Accord lumineux qui gonfle (sinus purs) : les ailes, la voix."""
    L_ = int(duree*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/(duree*0.4))*np.minimum(1, (duree - k)/(duree*0.4))
    s = sum(np.sin(2*np.pi*f*k)*(0.5 if i == 0 else 0.3) for i, f in enumerate(fonds))
    b._add(b.sfx, s*env, at, g)

def crepite(b, at, n=10, g=0.25, graine=3):
    r = random.Random(graine); L_ = int(0.02*SR); k = np.arange(L_)/SR
    for i in range(n): b._add(b.sfx, np.sign(np.sin(2*np.pi*r.uniform(2500, 4500)*k))*np.exp(-k/0.006), at + i*r.uniform(0.03, 0.07), g)

def extinction(b, at, g=0.4):
    """Appareil qui s'eteint : sinus qui descend."""
    L_ = int(0.5*SR); k = np.arange(L_)/SR; f = 1200 - 1000*k/0.5
    b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*(1 - k/0.5), at, g)

def pas_sable(b, debut, fin, ecart=0.45, g=0.25):
    L_ = int(0.08*SR); k = np.arange(L_)/SR
    for tt in np.arange(debut, fin, ecart): b._add(b.sfx, np.sin(2*np.pi*90*k)*np.exp(-k/0.02), tt, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    montee(b, TL['geant'], 1.0, 0.2); accord(b, TL['ailes'] - 0.2, 2.2, 0.3); crepite(b, TL['epee'], 12, 0.22)
    accord(b, TL['derriere'], 1.6, 0.18, (110.0, 164.8, 233.1))
    b.battement(TL['regle'] + 0.3, n=int((TL['efface'] - TL['regle'] - 0.3)/0.55), ecart=0.55, g=0.5)
    montee(b, TL['efface'] - 0.8, 0.8, 0.3); stinger(b, TL['efface'], 1.0)
    bips(b, TL['gps'] + 0.5, 5, 0.3); b.tics([TL['gps'] + 0.7 + k*0.08 for k in range(20)], 0.12)
    b.carillon(TL['marge'] + 0.25, 0.4)
    b.musique(debut=TL['arret'], fin=TL['voix'])
    pas_sable(b, TL['marche'], TL['ramasse'])
    accord(b, TL['voix'] - 0.3, 2.0, 0.28, (233.1, 246.9, 349.2)); montee(b, TL['mot'], TL['oublie'] - TL['mot'], 0.25)
    stinger(b, TL['oublie'], 1.0); accord(b, TL['oublie'], 1.4, 0.3, (110.0, 220.0, 329.6))
    boing(b, TL['renverse'] - 0.45, 0.4, 260); b.tampon(TL['renverse'], 0.6); crepite(b, TL['renverse'] + 0.2, 14, 0.25)
    stinger(b, TL['renverse'], 0.5); extinction(b, TL['renverse'] + 0.3)
    bips(b, TL['rallume'] + 0.3, 4, 0.3); b.tics([TL['rallume'] + 0.4 + k*0.05 for k in range(int((TL['chiffre'] - TL['rallume'] - 0.4)/0.05))], 0.1)
    stinger(b, TL['chiffre'], 0.8)
    b.battement(TL['avance'] + 0.2, n=int((TL['pas'] - TL['avance'] - 0.2)/0.5), ecart=0.5, g=0.5)
    b.boum(TL['pas'], 1.0); stinger(b, TL['pas'], 0.9)
    b.battement(TL['releve'], n=int((TL['yeux'] - TL['releve'])/0.4), ecart=0.4, g=0.6)
    montee(b, TL['yeux'] - 0.8, 0.8, 0.35); stinger(b, TL['yeux'], 1.0); accord(b, TL['yeux'], 1.5, 0.35)
    b.sirene(TL['breche'], 1.2); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "UN PAS DE PLUS…\nTU N'EXISTES PLUS.", "en": "ONE MORE STEP…\nAND YOU'RE GONE."}
MINI = {"fr": "UN PAS DE PLUS…", "en": "ONE MORE STEP…"}

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour09-scp001-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : il releve la tete, yeux et ailes, le stagiaire minuscule devant
            desert(c, t, 1500, 0.7)
            scp001.dessiner(c, 540, 2250, 1.45, t, tete=1.0, ailes=1.0, eclat=1.0)
            stagiaire_pied(c, t, 300, 1900, 0.38, 'peur', 'dos')
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-001", TX['court'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=520)); sys.exit()
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['geant'] + 0.6, TL['haut'] + 0.4, TL['epee'] + 0.4, TL['derriere'] + 0.5,
            V['l4'] + 1.0, TL['efface'] + 0.5, TL['gps'] + 2.5, TL['marge'] + 1.0, TL['jumelles'] + 1.5, TL['ramasse'] + 0.3,
            TL['voix'] + 0.4, TL['oublie'] + 0.5, TL['renverse'] + 0.4, TL['chiffre'] + 0.4, TL['pas'] + 0.3, T_ACCROCHE,
            TL['breche'] + 0.5, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

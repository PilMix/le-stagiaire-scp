"""Jour 7 : SCP-131 « Les Yeux sur Roues » / « The Eye Pods » — episode bilingue (SCP_LANGUE=fr|en), version longue (>= 61 s,
cible 65-75 s, decision du 05/12/2026). Piste des lecons : un SCP « mignon mais inquietant » (comme le Jour 2).
Decors differents des Jours 5-6 (ni CCTV, ni salle de controle, ni magasin) : Roulette « presque » -> schema bleu
« COMMENT ON LE CONFINE » (les deux gouttes, l'oeil, la roue) -> regle : une main s'approche, « NE JAMAIS LES CARESSER »,
un coeur (coup) -> talkie du superviseur (livrer un cafe au secteur Keter) -> couloir 3D : deux yeux arrivent en roulant
-> il en caresse un : coeurs (coup) -> montage ascenseur / couloir / porte Keter, ils le suivent -> devant la porte, ils
paniquent a ses pieds -> cafe renverse (coup) -> la porte etait deja ouverte (coup) -> dans le noir : ils roulent devant lui
et fixent le noir sans cligner... vers toi -> BRECHE -> ecran de fin. Rien de gore : on ne montre jamais ce qu'il y a dans le noir.
Usage : SCP_LANGUE=fr python3 jour07_scp131.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json, random
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp131

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 7
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LES YEUX SUR ROUES", titre="COMMENT ON LE CONFINE", classe="CLASSE : SÛR", cm="30 CM", oeil="1 SEUL ŒIL",
            roue="ROUE SANS FREINS", cligne="NE CLIGNENT JAMAIS", legende="LIBRES DANS LE SITE · POINTAGE TOUTES LES HEURES",
            regle1="POUR SURVIVRE :", regle2="NE JAMAIS", regle3="LES CARESSER.", suivent="ILS TE SUIVENT PARTOUT",
            msg=["> SUPERVISEUR :", "LIVRE CE CAFÉ", "AU SECTEUR KETER.", "NE CARESSE RIEN."], lieu="SECTEUR KETER",
            ouverte="DÉJÀ OUVERTE", etage="-7"),
 'en': dict(surnom="THE EYE PODS", titre="HOW WE CONTAIN IT", classe="CLASS: SAFE", cm="1 FOOT", oeil="ONE SINGLE EYE",
            roue="WHEEL, NO BRAKES", cligne="THEY NEVER BLINK", legende="FREE ROAM ON SITE · HOURLY HEAD COUNT",
            regle1="HOW TO SURVIVE:", regle2="NEVER", regle3="PET THEM.", suivent="THEY FOLLOW YOU EVERYWHERE",
            msg=["> SUPERVISOR:", "DELIVER THIS COFFEE", "TO THE KETER WING.", "DO NOT PET ANYTHING."], lieu="KETER WING",
            ouverte="ALREADY OPEN", etage="-7"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.3)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.35)
TL['schema'] = e + 0.3; e = dire('l3', TL['schema'] + 0.5)
TL['oeil'] = V['l3'] + D['l3']*0.75
e = dire('l3b', e + 0.3); TL['freins'] = V['l3b'] + D['l3b']*0.25; TL['cligne'] = V['l3b'] + D['l3b']*0.7
TL['regle'] = e + 0.45; e = dire('l4', TL['regle'] + 0.3)
e = dire('l5', e + 0.3); TL['calin'] = V['l5'] + D['l5']*0.2                                              # COUP 1
TL['talkie'] = e + 0.45; e = dire('m1', TL['talkie'] + 0.5)
TL['couloir'] = e + 0.4; e = dire('m2', TL['couloir'] + 0.3); TL['mignon'] = V['m2'] + D['m2']*0.8
TL['caresse'] = e + 0.35; e = dire('m3', TL['caresse'] + 0.2); TL['coeur'] = V['m3'] + D['m3']*0.3        # COUP 2
TL['suivi'] = e + 0.4; e = dire('m4', TL['suivi'] + 0.2)
TL['asc'] = V['m4'] + D['m4']*0.38; TL['cou2'] = V['m4'] + D['m4']*0.58; TL['porte'] = V['m4'] + D['m4']*0.8
TL['panique'] = e + 0.4; e = dire('m5', TL['panique'] + 0.2); TL['affole'] = V['m5'] + D['m5']*0.55
TL['cafe'] = e + 0.3; e = dire('m6', TL['cafe'] + 0.2); TL['renverse'] = V['m6'] + D['m6']*0.68            # COUP 3
TL['compris'] = e + 0.45; e = dire('m7', TL['compris'] + 0.2); TL['ouverte'] = V['m7'] + D['m7']*0.62    # COUP 4
TL['noir'] = e + 0.45; e = dire('m8', TL['noir'] + 0.3); TL['fixe'] = V['m8'] + D['m8']*0.6
T_ACCROCHE = e + 0.35                      # les deux yeux qui te fixent dans le noir, sans sous-titre
TL['vers_toi'] = e + 0.2                                                                                   # COUP 5
TL['breche'] = e + 1.3; TL['fin'] = TL['breche'] + 1.3
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6
SURVIE = [(TL['talkie'], 90), (TL['coeur'], 72), (TL['suivi'], 60), (TL['porte'], 45), (TL['affole'], 33), (TL['renverse'], 22),
          (TL['ouverte'], 6), (TL['vers_toi'], 2)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['calin'], 0.5), (TL['coeur'], 0.4), (TL['renverse'], 0.6), (TL['ouverte'], 0.9),
           (TL['vers_toi'], 1.0), (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['fixe'] - 0.05, TL['fixe'] + 0.12, 0.5), (TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-131", TX['surnom'], "SUR", lambda c, cx, fy: scp131.paire(c, cx, fy, 0.7, ecart=230),
                           JOUR, t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("cent trente et un", "SCP-131"), ("one thirty-one", "SCP-131")]
st = SousTitres(surligner={"SCP", "PRESQUE…", "ALMOST…", "SÛR.", "SAFE.", "ŒIL", "EYE.", "BLEU.", "FREINS.", "BRAKES.",
                           "JAMAIS.", "BLINK.", "JAMAIS", "NEVER", "CARESSER.", "PET", "THEM.", "CÂLIN…", "CUDDLE…", "PARTOUT.",
                           "EVERYWHERE.", "CAFÉ…", "COFFEE…", "KETER.", "KETER", "MIGNONS.", "CUTE.", "CÂLIN.", "CUDDLE.", "PETIT.", "ONE.", "INTERDIT.", "INTERDITE.",
                           "SUIVI.", "FOLLOWED", "PANIQUER", "PANICKING", "CAFÉ.", "COFFEE.", "JAMBES", "LEGS…", "OUVERTE.", "OPEN.", "NOIR…",
                           "DARK…", "CLIGNER.", "BLINKING.", "COMMENTAIRE.", "COMMENTS.", "?", "!"})
_SP = {k: dict(v, texte=[x.replace("Kéter", "Keter").replace(" :", "\u00a0:") for x in (v["texte"] if isinstance(v["texte"], list) else [v["texte"]])])
       for k, v in SPECS.items() if k != 'blocs'}
sous_titres_auto(st, _SP, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    m = 14*60 + 2 + int(max(0, t - TL['schema'])*0.9)
    return f"{(m // 60) % 24:02d}:{m % 60:02d}"

# ---------------------------------------------------------------- elements propres a l'episode
def coeur(c, x, y, s, a=1.0, couleur=None):
    couleur = couleur or (0.95, 0.3, 0.45)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 30); c.curve_to(-70, -20, -40, -80, 0, -40); c.curve_to(40, -80, 70, -20, 0, 30); c.close_path()
    c.set_source_rgba(*couleur, a); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 0.5*a); c.set_line_width(5); c.stroke()
    c.restore()

def coeurs(c, t, t0, x, y, n=5):
    """Petits coeurs qui montent a partir de t0."""
    for k in range(n):
        u = (t - t0 - k*0.18)
        if u <= 0 or u > 1.4: continue
        coeur(c, x + 70*math.sin(k*2.3 + u*3), y - 260*u, 0.6 + 0.2*(k % 2), a=clamp(1.4 - u))

def main_caresse(c, x, y, s=1.0, f=1.0):
    """Main du stagiaire (manche de blouse) qui arrive par la droite, paume vers le bas."""
    c.save(); c.translate(x, y); c.scale(s, s)
    def bras(c, sh, a):
        c.move_to(700, -120); c.line_to(150, -80); c.line_to(150, 70); c.line_to(700, 140); c.close_path(); fillc(c, sh, col(COAT, k=f), a); c.fill()
        c.move_to(160, -70); c.curve_to(60, -95, -40, -80, -90, -30); c.line_to(-95, 30); c.curve_to(-40, 60, 60, 60, 160, 55)
        c.close_path(); fillc(c, sh, col(SKIN, k=f), a); c.fill()
    shadowed(c, bras, 8, 10, 0.5)
    c.set_source_rgba(*col(SKIN, k=f)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(34)
    for k in range(4): c.move_to(-70, -30 + k*20); c.line_to(-150, -10 + k*24); c.stroke()
    c.restore()

def projecteur(c, x, y, r=520, k=0.9):
    g = cairo.RadialGradient(x, y, 30, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.95, 0.82, 0.22*k); g.add_color_stop_rgba(1, 1, 0.95, 0.82, 0); c.set_source(g); c.paint()

def sol_sombre(c, f=1.0):
    c.set_source_rgba(*col(hexc('0c0f14'), k=f)); c.paint()
    c.set_source_rgba(*col(hexc('1b2029'), k=f)); c.rectangle(0, 1300, 1080, 620); c.fill()
    for k in range(10): c.set_source_rgba(0, 0, 0, 0.3); c.rectangle(0, 1300 + k*62, 1080, 3); c.fill()
    hazard(c, 0, 1270, 1080, 30)

# ---------------------------------------------------------------- scenes
def scene_schema(c, t):
    t0 = TL['schema']
    schema(c, t, t0 + 0.1, TX['titre'], [('ligne', (40, 400, 40, 900), None), ('cercle', (358, 726, 100), None),
                                        ('cercle', (642, 870, 52), None)])
    u = eout(seg(t, t0, t0 + 0.5))
    scp131.paire(c, 540, 1250 + (1 - u)*500, 1.5, t, ecart=170, regard=(0.3*math.sin(t*1.3), 0.1), roule=t*0.5)
    a = seg(t, t0 + 0.3, t0 + 0.6)
    c.save(); c.translate(540, 350); c.rotate(-0.03)
    c.set_source_rgba(*col(GRN, a=a)); rrect(c, -230, -45, 460, 90, 12); c.fill()
    text(c, TX['classe'], 0, 18, 50, col(INK, a=a), fnt='Archivo Black'); c.restore()
    a = seg(t, t0 + 0.9, t0 + 1.2)
    text(c, TX['cm'], 230, 640, 46, col(YEL, a=a), fnt='Archivo Black', align='l', stroke=6)
    for (tt, s, x, y, al) in ((TL['oeil'], TX['oeil'], 540, 1330, 'c'), (TL['freins'], TX['roue'], 540, 1420, 'c'),
                              (TL['cligne'], TX['cligne'], 540, 1520, 'c')):
        a = seg(t, tt, tt + 0.25)
        if a > 0: text(c, s, x, y, 52, col(YEL, a=a), fnt='Archivo Black', align=al, stroke=7)

def scene_regle(c, t):
    sol_sombre(c); projecteur(c, 540, 1250)
    calin = t >= TL['calin']
    scp131.dessiner(c, 540, 1500, 1.45, t, 'B', regard=(0.6, -0.4) if not calin else (0.3, -0.6), roule=0.2)
    u = eout(seg(t, TL['regle'] + 0.2, TL['calin']))
    main_caresse(c, 1100 - 420*u, 1180 + (40*math.sin(t*9) if calin else 0), 1.0)
    if calin:
        coeurs(c, t, TL['calin'], 540, 1100, 6)
        c.set_source_rgba(0.9, 0.05, 0.1, 0.25*clamp(1 - (t - TL['calin'])/0.8)); c.paint()
    text(c, TX['regle1'], 540, 300, 50, YEL, fnt='Archivo Black', stroke=8)
    text(c, TX['regle2'], 540, 420, 96, BLANC, stroke=12)
    text(c, TX['regle3'], 540, 540, 96, RED, stroke=12)
    if t >= TL['calin'] + 0.5:
        w = eback(seg(t, TL['calin'] + 0.5, TL['calin'] + 0.8)); c.save(); c.translate(540, 760); c.rotate(-0.05); c.scale(max(w, 0.01), max(w, 0.01))
        c.set_source_rgba(*RED); c.set_line_width(10); rrect(c, -470, -60, 940, 110, 14); c.stroke()
        text(c, TX['suivent'], 0, 22, 54 if L == 'fr' else 50, RED, fnt='Archivo Black'); c.restore()

def scene_talkie(c, t):
    couloir_fond(c, t, 0.55)
    stagiaire_pied(c, t, 540, 1880, 0.85, 'talkie', 'face', expression='inquiet', regard=(0, 0.3), objet='cafe')
    talkie(c, t, TL['talkie'] + 0.25, TX['msg'], rouges=(3,))

PORTES = ("SCP-131", "SCP-████", "SCP-999", "SCP-914")
def scene_couloir(c, t):
    av = 1.2*(t - TL['couloir'])
    couloir_3d(c, t, avance=av, portes=PORTES)
    u = eout(seg(t, TL['couloir'] + 0.6, TL['mignon']))           # ils arrivent du fond en roulant
    s = 0.25 + 1.05*u; y = 900 + 680*u
    scp131.paire(c, 540, y, s, t, ecart=200, regard=(0, 0.2), roule=t*9*(1 - u) + 3)
    if t >= TL['mignon']: coeurs(c, t, TL['mignon'], 540, y - 380*s, 3)

def scene_caresse(c, t):
    couloir_fond(c, t, 0.8)
    stagiaire_pied(c, t, 330, 1560, 0.8, 'pointe', 'profil', expression='content' if t < TL['coeur'] + 0.6 else 'neutre')
    scp131.dessiner(c, 700, 1560, 0.95, t, 'A', regard=(-0.6, -0.5), roule=0.3)
    scp131.dessiner(c, 900, 1545, 0.85, t + 1, 'B', regard=(-0.8, -0.3), roule=0.1)
    if t >= TL['coeur']:
        coeurs(c, t, TL['coeur'], 700, 1220, 6); coeurs(c, t, TL['coeur'] + 0.3, 900, 1240, 4)

def scene_suivi(c, t):
    if t < TL['asc']:
        o = seg(t, TL['suivi'] + 0.2, TL['suivi'] + 0.9)
        ascenseur(c, t, TX['etage'], ouverture=o)
        if o > 0.3:                       # dans la cabine : le stagiaire... et deux yeux a ses pieds
            c.save(); c.rectangle(540 - 330*o, 420, 660*o, 1100); c.clip()
            c.set_source_rgba(0.85, 0.82, 0.7, 0.35); c.paint()
            stagiaire_pied(c, t, 540, 1500, 0.95, 'debout', 'face', expression='inquiet', regard=(0.4, 0.8), objet='cafe')
            scp131.paire(c, 540, 1505, 0.55, t, ecart=520, regard=(0, -0.6))
            c.restore()
    elif t < TL['porte']:
        couloir_3d(c, t, avance=2.0*(t - TL['asc']) + 5, portes=PORTES)
        scp131.paire(c, 540, 1560, 1.0, t, ecart=300, regard=(0, -0.3), roule=t*12)
    else:
        porte_blindee(c, t, plaque="SCP-████", classe="KETER")
        z = eout(seg(t, TL['porte'], TL['porte'] + 0.5))
        scp131.paire(c, 540, 1560, 0.6 + 0.2*z, t, ecart=300, regard=(0, -0.5))

def scene_panique(c, t):
    porte_blindee(c, t, plaque="SCP-████", classe="KETER", f=0.8)
    rouge(c, t, 0.35*seg(t, TL['affole'] - 0.3, TL['affole']))
    stagiaire_pied(c, t, 540, 1580, 0.75, 'debout', 'dos', objet='cafe')
    p = 1.0 if t >= TL['affole'] else 0.4
    for k, (dx, qui) in enumerate(((-230, 'A'), (210, 'B'))):
        x = 540 + dx + 50*math.sin(t*(7 if p > 0.5 else 2) + k*2)
        scp131.dessiner(c, x, 1580, 0.7, t + k, qui, regard=(0.3*math.sin(t*20 + k), -0.9), panique=p, roule=t*20*p)
    if t >= TL['affole']:
        for k in range(3):
            if int(t*8 + k) % 3: text(c, "!", 260 + k*270, 1150 - 40*(k % 2), 120, RED, stroke=10)

def scene_cafe(c, t):
    c.save(); zoom(c, 1.4, 540, 900); porte_blindee(c, t, plaque="SCP-████", classe="KETER", f=0.5); c.restore()
    apres = t >= TL['renverse']
    stagiaire(c, t, regard=(0.2, 0.8) if not apres else (0.5, 0.6), expression='inquiet' if not apres else 'bouche_o',
              sueur=TL['cafe'] + 0.3, gobelet_tombe=TL['renverse'] - 0.4, tremble=apres)
    if not apres:
        x = 540 + 380*math.sin(t*6)
        scp131.dessiner(c, x, 1990, 0.7, t, 'A', regard=(0, -1), panique=1.0, roule=t*25)

def scene_ouverte(c, t):
    z = 1.0 + 1.1*eout(seg(t, TL['compris'], TL['ouverte'])) + 0.2*eout(seg(t, TL['ouverte'], TL['ouverte'] + 0.5))
    c.save(); zoom(c, z, 540, 1150)
    porte_blindee(c, t, plaque="SCP-████", classe="KETER", f=flicker(t, 0.2, 0.4, graine=9))
    g = 0.06 if t < TL['ouverte'] else 0.06 + 0.5*eout(seg(t, TL['ouverte'], TL['ouverte'] + 0.4))
    c.set_source_rgba(0.01, 0.0, 0.01, 1); c.rectangle(540 - 300*g, 320, 600*g, 1000); c.fill()   # la fente : du noir
    c.restore()
    if t >= TL['ouverte']:
        rouge(c, t, 0.6)
        u = eback(seg(t, TL['ouverte'], TL['ouverte'] + 0.3))
        c.save(); c.translate(540, 1420); c.rotate(-0.05); c.scale(max(u, 0.01), max(u, 0.01))
        c.set_source_rgba(*hexc('f4efe0')); rrect(c, -360, -80, 720, 150, 10); c.fill()
        text(c, TX['ouverte'], 0, 30, 80 if L == 'fr' else 84, RED, fnt='Archivo Black'); c.restore()

def scene_noir(c, t):
    """Vue depuis le noir : la porte ouverte decoupe la lumiere du couloir ; les deux yeux roulent devant le stagiaire
    et fixent le noir (donc la camera : toi). On ne voit jamais ce qu'il y a dans le noir."""
    c.set_source_rgba(0.01, 0.01, 0.015, 1); c.paint()
    o = 1.0
    c.set_source_rgba(*hexc('d9d2bd')[:3], 0.9); c.move_to(300, 300); c.line_to(780, 300); c.line_to(1080, 1920); c.line_to(0, 1920)
    c.close_path(); g = cairo.LinearGradient(0, 300, 0, 1920); g.add_color_stop_rgba(0, 0.85, 0.82, 0.72, 0.55)
    g.add_color_stop_rgba(1, 0.35, 0.33, 0.3, 0.25); c.set_source(g); c.fill()
    vt = t >= TL['vers_toi']
    stagiaire_pied(c, t, 540, 1150, 0.62, 'peur' if t >= TL['fixe'] else 'debout', 'face',
                   expression='panique' if t >= TL['fixe'] else 'inquiet', regard=(0, 0.4), sueur=t >= TL['fixe'])
    u = eout(seg(t, TL['noir'], TL['noir'] + 1.4))
    s = 0.6 + 0.8*u + (0.15 if vt else 0)
    yb = 1250 + 450*u
    scp131.paire(c, 540, yb, s, t, ecart=230, regard=(0, 0.0), roule=t*5*(1 - u), oeil=1.0 + (0.12 if vt else 0))
    c.set_source_rgba(0, 0, 0, 0.18 + 0.08*math.sin(t*3)); c.paint()       # tout est sombre...
    for dx, qui in ((-230, 'A'), (230, 'B')):                               # ... sauf les yeux, qui brillent
        x = 540 + dx*s/2 + (0 if qui == 'A' else 0); y = yb - 118*s + (8*s if qui == 'B' else 0)
        gg = cairo.RadialGradient(x, y, 5, x, y, 150*s)
        gg.add_color_stop_rgba(0, 0.4, 0.7, 1, 0.6); gg.add_color_stop_rgba(1, 0.4, 0.7, 1, 0); c.set_source(gg); c.paint()
    obscurite(c, 540, 1250, 1150, 0.7)
    if t >= TL['fixe']: rouge(c, t, 0.25)

def scene(c, t):
    if t < TL['schema']: roulette.dessiner(c, t)
    elif t < TL['regle']: scene_schema(c, t)
    elif t < TL['talkie']: scene_regle(c, t)
    elif t < TL['couloir']: scene_talkie(c, t)
    elif t < TL['caresse']: scene_couloir(c, t)
    elif t < TL['suivi']: scene_caresse(c, t)
    elif t < TL['panique']: scene_suivi(c, t)
    elif t < TL['cafe']: scene_panique(c, t)
    elif t < TL['compris']: scene_cafe(c, t)
    elif t < TL['noir']: scene_ouverte(c, t)
    elif t < TL['breche']: scene_noir(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-████")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['schema'] <= t < TL['breche'] and not (TL['regle'] <= t < TL['talkie']): hud(c, t, JOUR, heure(t))
    if TL['talkie'] <= t < TL['breche']:
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

def babil(b, at, n=8, g=0.3, aigu=1.0, graine=1):
    """Babillage aigu des deux yeux (bips purs qui glissent), plus rapide et plus aigu quand ils paniquent."""
    r = random.Random(graine)
    for i in range(n):
        d = r.uniform(0.05, 0.11); L_ = int(d*SR); k = np.arange(L_)/SR
        f0 = r.uniform(1500, 2300)*aigu; f = f0 + r.uniform(-600, 600)*k/d
        b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*k/d), at + i*r.uniform(0.09, 0.16)/aigu, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    b.tampon(TL['schema'] + 0.35, 0.6); babil(b, TL['schema'] + 0.6, 6, 0.22)
    tictac(b, TL['oeil'], TL['oeil'] + 0.01, g=0.4)
    b.tampon(TL['regle'] + 0.3, 0.7); boing(b, TL['calin'] - 0.05, 0.35, 420); stinger(b, TL['calin'], 0.45)
    babil(b, TL['calin'] + 0.1, 8, 0.25, graine=2)
    bips(b, TL['talkie'] + 0.25, 6, 0.3); b.tics([TL['talkie'] + 0.5 + k*0.08 for k in range(18)], 0.12)
    babil(b, TL['mignon'] - 0.6, 10, 0.25, graine=3)
    boing(b, TL['coeur'] - 0.05, 0.4, 500); b.carillon(TL['coeur'], 0.35); babil(b, TL['coeur'] + 0.2, 10, 0.28, graine=4)
    cloche(b, TL['suivi'] + 0.1, 0.4); b.grincement(TL['suivi'] + 0.2, 0.7, 0.3)
    b.tics([TL['cou2'] + k*0.25 for k in range(4)], 0.25)
    b.battement(TL['porte'], n=int((TL['cafe'] - TL['porte'])/0.6), ecart=0.6, g=0.5)
    babil(b, TL['panique'] + 0.2, 10, 0.25, 1.1, graine=5); babil(b, TL['affole'], 22, 0.38, 1.4, graine=6)
    babil(b, TL['cafe'], 14, 0.35, 1.4, graine=7)
    boing(b, TL['renverse'] - 0.1, 0.45, 260); b.tampon(TL['renverse'] + 0.1, 0.7)
    montee(b, TL['ouverte'] - 1.0, 1.0, 0.35); stinger(b, TL['ouverte'], 0.9)
    b.musique(debut=TL['arret'], fin=TL['ouverte'])
    b.battement(TL['noir'] + 0.2, n=int((TL['vers_toi'] - TL['noir'] - 0.2)/0.45), ecart=0.45, g=0.6)
    stinger(b, TL['fixe'], 0.4); montee(b, TL['vers_toi'] - 0.8, 0.8, 0.3); stinger(b, TL['vers_toi'], 1.0)
    b.sirene(TL['breche'], 1.2); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "ILS TE SUIVENT\nPARTOUT…", "en": "THEY FOLLOW YOU\nEVERYWHERE…"}
MINI = {"fr": "ILS TE SUIVENT PARTOUT", "en": "THEY FOLLOW YOU EVERYWHERE"}

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour07-scp131-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : les deux yeux qui te fixent dans le noir, au centre (le titre est en bas)
            c.set_source_rgba(0.01, 0.01, 0.015, 1); c.paint(); projecteur(c, 540, 900, 800, 1.0)
            stagiaire_pied(c, t, 540, 1000, 0.36, 'peur', 'face', expression='panique', regard=(0, 0.4), sueur=True)
            scp131.paire(c, 540, 1290, 1.75, t, ecart=230, regard=(0, 0))
            for dx, dy in ((-201, -206), (201, -192)):
                gg = cairo.RadialGradient(540 + dx, 1290 + dy, 5, 540 + dx, 1290 + dy, 260)
                gg.add_color_stop_rgba(0, 0.4, 0.7, 1, 0.45); gg.add_color_stop_rgba(1, 0.4, 0.7, 1, 0); c.set_source(gg); c.paint()
            obscurite(c, 540, 1050, 1150, 0.6); rouge(c, t, 0.2)
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-131", TX['surnom'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=520)); sys.exit()
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['schema'] + 1.5, TL['cligne'] + 0.4, TL['regle'] + 1.0, TL['calin'] + 0.9,
            TL['talkie'] + 1.8, TL['mignon'], TL['coeur'] + 0.4, TL['suivi'] + 1.0, TL['cou2'] + 0.3, TL['porte'] + 0.3,
            TL['affole'] + 0.3, TL['renverse'] + 0.4, TL['ouverte'] + 0.4, TL['noir'] + 0.8, T_ACCROCHE, TL['breche'] + 0.5,
            TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

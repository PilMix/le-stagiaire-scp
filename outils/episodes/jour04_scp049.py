"""Jour 4 : SCP-049 « Le Docteur Peste » / « The Plague Doctor » — episode bilingue (SCP_LANGUE=fr|en), version courte
(test de duree : jour pair, 45-50 s). Decors differents des Jours 2-3 (ni talkie, ni CCTV, ni couloir) :
Roulette « presque » -> portrait (classe, poli) -> schema « comment on le confine » -> regle : sa main + moniteur
cardiaque qui s'aplatit (coup) -> carnet de stage (mission : lavande) -> ascenseur : cafe renverse sur la lavande (coup)
-> cellule : il renifle, « JE SENS… LA PESTILENCE. » -> il leve la main vers lui (coup) -> la lumiere se coupe (coup),
seul le masque reste -> BRECHE -> écran de fin.
Usage : SCP_LANGUE=fr python3 jour04_scp049.py controle|video DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp049

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 4
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE DOCTEUR PESTE", poli="« BONJOUR. »", carnet_titre="Carnet de stage — Jour 4",
            carnet=["MISSION :", "apporter lavande à 049", "NE PAS LE TOUCHER !!", "(même avec des gants ?)"],
            schema="COMMENT ON LE CONFINE", s1="Cellule humanoïde", s2="Sédatif avant transfert", s3="Lavande = calme",
            regle1="RÈGLE POUR SURVIVRE :", regle2="NE JAMAIS LE LAISSER", regle3="TE TOUCHER.", bpm="BPM",
            dit1="« JE SENS…", dit2="LA PESTILENCE. »", dit3="« JE SUIS", dit4="LE REMÈDE. »"),
 'en': dict(surnom="THE PLAGUE DOCTOR", poli="“GOOD DAY.”", carnet_titre="Intern notebook — Day 4",
            carnet=["MISSION:", "bring lavender to 049", "DO NOT TOUCH IT!!", "(even with gloves?)"],
            schema="HOW WE CONTAIN IT", s1="Humanoid cell", s2="Sedate before transfer", s3="Lavender = calm",
            regle1="HOW TO SURVIVE:", regle2="NEVER LET IT", regle3="TOUCH YOU.", bpm="BPM",
            dit1="“I SENSE…", dit2="THE PESTILENCE.”", dit3="“I AM", dit4="THE CURE.”"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.3)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.35)
TL['portrait'] = e + 0.25; e = dire('l3', TL['portrait'] + 0.2); TL['salut'] = V['l3'] + D['l3']*0.35
TL['schema'] = e + 0.3; e = dire('l4', TL['schema'] + 0.3)
TL['main'] = e + 0.2; e = dire('l5', TL['main'] + 0.2); TL['plat'] = V['l5'] + D['l5']*0.78                # COUP 1
TL['carnet'] = e + 0.4; e = dire('m1', TL['carnet'] + 0.5)
TL['asc'] = e + 0.3; e = dire('m2', TL['asc'] + 0.2); TL['dedans'] = TL['asc'] + 1.3
TL['renverse'] = V['m2'] + D['m2']*0.62                                                                    # COUP 2
TL['cellule'] = e + 0.4; e = dire('m3', TL['cellule'] + 0.4)
TL['renifle'] = V['m3'] + 0.1; TL['fixe'] = V['m3'] + D['m3']*0.5; TL['dit1'] = V['m3'] + D['m3']*0.55
e = dire('m4', e + 0.5); TL['leve'] = V['m4'] + 0.1; TL['proche'] = V['m4'] + D['m4']*0.7                  # COUP 3
TL['dit3'] = V['m4'] + D['m4']*0.3
T_ACCROCHE = e + 0.38                     # main levee, sans sous-titre
e = dire('m5', e + 0.6); TL['coupe'] = V['m5'] + D['m5']*0.8                                              # COUP 4
TL['breche'] = TL['coupe'] + 1.1; TL['fin'] = TL['breche'] + 1.3                                          # COUP 5
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6
SURVIE = [(TL['carnet'], 92), (TL['renverse'], 70), (TL['cellule'], 45), (TL['dit1'], 25), (TL['proche'], 8), (TL['coupe'], 2)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['plat'], 0.6), (TL['renverse'], 0.5), (TL['proche'], 1.0), (TL['coupe'], 0.9),
           (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-049", TX['surnom'], "EUCLIDE", lambda c, cx, fy: scp049.dessiner(c, cx, fy, 0.95), JOUR,
                           t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("quarante-neuf", "SCP-049"), ("forty-nine", "SCP-049")]
st = SousTitres(surligner={"SCP", "PRESQUE", "ALMOST", "EUCLIDE", "EUCLID", "POLI", "POLITE", "GUÉRIR", "CURE", "JAMAIS", "NEVER",
                           "TOUCHER.", "TOUCH", "MAIN", "HAND", "CŒUR", "HEART", "LAVANDE", "LAVENDER", "CAFÉ", "COFFEE",
                           "ASCENSEUR", "ELEVATOR", "FIXÉ…", "STARED", "VISAGE.", "FACE.", "LUMIÈRE", "LIGHTS", "COMMENTAIRE.",
                           "COMMENTS.", "?", "!"})
sous_titres_auto(st, {k: v for k, v in SPECS.items() if k != 'blocs'}, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    m = 23*60 + 41 + int(max(0, t - TL['carnet'])*0.8)
    return f"{(m // 60) % 24:02d}:{m % 60:02d}"

# ---------------------------------------------------------------- elements propres a l'episode
LAV, LAV2, TIGE, KRAFT, CAFE = hexc('9b7fd4'), hexc('6f52b0'), hexc('5e8a4a'), hexc('c9a46a'), hexc('5a3218')

def lavande(c, t, x, y, s=1.0, tache=0.0):
    """Bouquet de lavande dans un cornet de papier ; tache : 0 -> 1 cafe renverse dessus."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(7):
        a = -0.45 + i*0.15 + 0.02*math.sin(t*2 + i)
        x1, y1 = 260*math.sin(a), -260*math.cos(a)
        c.set_source_rgba(*TIGE); c.set_line_width(7); c.move_to(0, 0); c.line_to(x1, y1); c.stroke()
        for j in range(6):
            u = 0.62 + j*0.07; px, py = x1*u/0.97, y1*u/0.97
            c.set_source_rgba(*(LAV if j % 2 else LAV2)); c.save(); c.translate(px, py); c.rotate(a); c.scale(0.7, 1)
            c.arc(0, 0, 15 - j, 0, 2*math.pi); c.restore(); c.fill()
    def cornet(c, sh, a):
        c.move_to(-95, -120); c.line_to(95, -120); c.line_to(14, 120); c.line_to(-14, 120); c.close_path(); fillc(c, sh, KRAFT, a); c.fill()
    shadowed(c, cornet, 5, 6)
    if tache > 0:
        c.set_source_rgba(*CAFE[:3], 0.85*tache)
        c.save(); c.translate(10, -100); c.scale(1.3, 1); c.arc(0, 0, 80*tache, 0, 2*math.pi); c.restore(); c.fill()
        for k in range(5):
            c.arc(-60 + k*32, -40 + 40*((k*37) % 3) + 60*tache, 10, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*CAFE[:3], 0.55*tache); c.arc(-40, -200, 60*tache, 0, 2*math.pi); c.fill()
    c.restore()

def fond_sombre(c, t, f=1.0):
    c.set_source_rgba(*col(hexc('0d0a10'), k=f)); c.paint()
    g = cairo.RadialGradient(540, 300, 40, 540, 1000, 1100)
    g.add_color_stop_rgba(0, 1, 0.93, 0.8, 0.30*f); g.add_color_stop_rgba(1, 1, 0.93, 0.8, 0); c.set_source(g); c.paint()
    c.set_source_rgba(*col(hexc('17131a'), k=f)); c.rectangle(0, 1420, 1080, 500); c.fill()

def scene_portrait(c, t):
    fond_sombre(c, t)
    u = eout(seg(t, TL['portrait'], TL['portrait'] + 0.5))
    p = 0.32*math.sin(math.pi*seg(t, TL['salut'], TL['salut'] + 1.1))           # petite reverence polie
    c.save(); c.translate(540, 1460); s = 1.2 + 0.08*seg(t, TL['portrait'], TL['schema']); c.scale(s, s); c.translate(-540, -1460)
    scp049.dessiner(c, 540, 1460, 1.0, t=t, penche=p)
    c.restore()
    c.save(); c.translate(540, 250 - (1 - u)*300); c.rotate(-0.03)
    clr = CLASSES['EUCLIDE'][0]; c.set_source_rgba(*clr); rrect(c, -300, -60, 600, 110, 12); c.fill()
    text(c, T("classe") + T("EUCLIDE"), 0, 20, 62, INK, fnt='Archivo Black'); c.restore()
    if t >= TL['salut'] + 0.2:
        a = seg(t, TL['salut'] + 0.2, TL['salut'] + 0.4)
        text(c, TX['poli'], 540, 400, 58, col(BLANC, a=a), fnt='Archivo Black', stroke=8)

def scene_schema(c, t):
    schema(c, t, TL['schema'] + 0.1, TX['schema'], [
        ('rect', (60, 60, 880, 640), (TX['s1'], 60, 60)),
        ('cercle', (250, 260, 70), ("SCP-049", 250, 260)),
        ('rect', (700, 480, 140, 140), (TX['s3'], 770, 550)),
        ('ligne', (60, 960, 940, 960), (TX['s2'], 60, 960))])
    v = eout(seg(t, TL['schema'] + 2.1, TL['schema'] + 2.4))
    if v > 0:
        c.save(); c.translate(540, 1420); c.rotate(-0.06); c.scale(1.5 - 0.5*v, 1.5 - 0.5*v)
        c.set_source_rgba(*col(RED, a=v)); c.set_line_width(10); rrect(c, -400, -100, 800, 190, 14); c.stroke()
        text(c, TX['regle2'], 0, -12, 56, col(RED, a=v), fnt='Archivo Black')
        text(c, TX['regle3'], 0, 62, 56, col(RED, a=v), fnt='Archivo Black')
        c.restore()

def ecg(c, t, x0, y0, w, plat, a=1.0):
    """Moniteur cardiaque : battements reguliers puis ligne plate a `plat`."""
    c.save(); c.set_source_rgba(0.02, 0.06, 0.04, 0.9*a); rrect(c, x0 - 20, y0 - 170, w + 40, 300, 18); c.fill()
    vert = (0.45, 1, 0.6, a) if t < plat else (*RED[:3], a)
    c.set_source_rgba(*vert); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND)
    n = 180
    for i in range(n + 1):
        tt = t - (n - i)*0.012; x = x0 + w*i/n; yv = 0
        if tt < plat:
            ph = (tt % 0.75)/0.75
            if 0.10 < ph < 0.14: yv = 30
            elif 0.14 < ph < 0.18: yv = -120
            elif 0.18 < ph < 0.22: yv = 50
        c.line_to(x, y0 + yv) if i else c.move_to(x, y0 + yv)
    c.stroke()
    bpm = "0" if t >= plat else str(72 + int(t*3) % 5)
    text(c, f"{bpm} {TX['bpm']}", x0 + w, y0 - 110, 56, vert, fnt='DejaVu Sans Mono', align='r', bold=True)
    c.restore()

def scene_main(c, t):
    c.set_source_rgba(*hexc('120a0d')); c.paint()
    rouge(c, t, 0.25 if t < TL['plat'] else 0.8)
    text(c, TX['regle1'], 540, 210, 50, YEL, fnt='Archivo Black', stroke=8)
    text(c, TX['regle2'], 540, 320, 92, BLANC, stroke=12)
    text(c, TX['regle3'], 540, 425, 92, RED, stroke=12)
    u = eout(seg(t, TL['main'], TL['plat']))
    c.save(); c.translate(540, 830); s = 1.2 + 1.3*u; c.scale(s, s); c.rotate(-0.25 + 0.1*math.sin(t*1.5))
    def gant(c, sh, a):
        c.arc(0, 0, 70, 0, 2*math.pi); fillc(c, sh, scp049.GANT, a); c.fill()
        c.rectangle(-60, 30, 120, 230); fillc(c, sh, scp049.ROBE2, a); c.fill()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(30)
        for i, (ang, l) in enumerate(((-2.35, 120), (-1.85, 150), (-1.45, 155), (-1.05, 135), (-0.2, 105))):
            c.move_to(0, -10); c.line_to(l*math.cos(ang), l*math.sin(ang)); fillc(c, sh, scp049.GANT, a); c.stroke()
    shadowed(c, gant, 8, 10, 0.5)
    c.restore()
    ecg(c, t, 120, 1330, 840, TL['plat'])

def interieur_ascenseur(c, t):
    c.set_source_rgba(*hexc('59606c')); c.paint()
    for x in (0, 360, 720):
        c.set_source_rgba(*hexc('6a727f')); c.rectangle(x + 12, 140, 336, 1700); c.fill()
    c.set_source_rgba(*hexc('2d323a')); c.rectangle(0, 1180, 1080, 26); c.fill()        # main courante
    c.set_source_rgba(0.03, 0.03, 0.04, 1); rrect(c, 420, 160, 240, 80, 10); c.fill()
    text(c, "-4", 540, 220, 58, RED, fnt='DejaVu Sans Mono', bold=True)
    g = cairo.RadialGradient(540, 0, 30, 540, 700, 1200)
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, 0.35); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()

def scene_ascenseur(c, t):
    if t < TL['dedans']:
        etage = str(-1 - min(3, int(seg(t, TL['asc'], TL['dedans'])*4)))
        ascenseur(c, t, etage=etage, ouverture=0)
        return
    interieur_ascenseur(c, t)
    apres = t >= TL['renverse']
    stagiaire(c, t, regard=(0.7, 0.5) if not apres else (0.6, 0.7), expression='content' if t < TL['renverse'] - 0.6 else ('inquiet' if not apres else 'bouche_o'),
              sueur=TL['renverse'] + 0.2, gobelet_tombe=TL['renverse'] - 0.45, tremble=apres)
    lavande(c, t, 840, 1560, 1.0, tache=eout(seg(t, TL['renverse'], TL['renverse'] + 0.3)))

def scene_cellule(c, t):
    noir = t >= TL['coupe']
    f = 1.0 if t < V['m5'] else flicker(t, 0.35, 0.15)
    z = 1.0 + 0.25*seg(t, TL['cellule'], TL['leve']) + 0.35*eout(seg(t, TL['leve'], TL['proche']))
    c.save(); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000)
    cellule(c, t, f=f, porte=1.0, nom="SCP-049")
    pen = 0.28*math.sin(math.pi*seg(t, TL['renifle'], TL['renifle'] + 1.2))
    scp049.dessiner(c, 560, 1330, 0.95, t=t, main=eout(seg(t, TL['leve'], TL['proche'])), penche=pen,
                    yeux=seg(t, TL['fixe'], TL['fixe'] + 0.5))
    if t < V['m5']:
        stagiaire_pied(c, t, 260, 1900, 0.72, 'debout' if t < TL['proche'] else 'peur', 'dos')
        lavande(c, t, 420, 1420, 0.55, tache=1.0)
    c.restore()
    if t >= V['m5']: c.set_source_rgba(0, 0, 0, 1 - f); c.paint()
    if noir:
        c.set_source_rgba(0, 0, 0, 1); c.paint()
        y_tete = 1000 + (1330 - 0.95*650 - 1000)*z - 40
        a = 1 - seg(t, TL['breche'] - 0.3, TL['breche'])
        scp049.masque(c, 540 + 20*z, y_tete, 0.95*z, yeux=1.0, a=0.18*a)
        for sx in (-1, 1):
            c.set_source_rgba(0.85, 0.95, 0.9, 0.9*a); c.arc(540 + 20*z + sx*28*0.95*z + 5, y_tete - 56*0.95*z, 7, 0, 2*math.pi); c.fill()
        return
    if TL['dit1'] <= t < V['m4']:
        a = seg(t, TL['dit1'], TL['dit1'] + 0.2)
        text(c, TX['dit1'], 540, 330, 76, col(RED, a=a), fnt='Archivo Black', stroke=10)
        if t >= TL['dit1'] + 0.6: text(c, TX['dit2'], 540, 430, 76, col(RED, a=seg(t, TL['dit1'] + 0.6, TL['dit1'] + 0.8)), fnt='Archivo Black', stroke=10)
    if TL['dit3'] <= t < V['m4'] + D['m4'] + 0.2:
        text(c, TX['dit3'], 540, 330, 86, RED, fnt='Archivo Black', stroke=10)
        if t >= TL['dit3'] + 0.4: text(c, TX['dit4'], 540, 440, 86, RED, fnt='Archivo Black', stroke=10)

def scene(c, t):
    if t < TL['portrait']:
        roulette.dessiner(c, t)
    elif t < TL['schema']: scene_portrait(c, t)
    elif t < TL['main']: scene_schema(c, t)
    elif t < TL['carnet']: scene_main(c, t)
    elif t < TL['asc']:
        fond_sombre(c, t, 0.7); carnet(c, t, TL['carnet'], TX['carnet'], titre=TX['carnet_titre'])
        lavande(c, t, 820, 1250, 0.5)
    elif t < TL['cellule']: scene_ascenseur(c, t)
    elif t < TL['breche']: scene_cellule(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-049")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['portrait'] <= t < TL['coupe'] and not (TL['schema'] <= t < TL['carnet']): hud(c, t, JOUR, heure(t))
    if TL['carnet'] <= t < TL['coupe']:
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

def bip(b, at, f=1000, d=0.09, g=0.3):
    k = np.arange(int(d*SR))/SR
    b._add(b.sfx, np.sin(2*np.pi*f*k)*np.minimum(1, (d - k)/0.01), at, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    b.tampon(TL['portrait'] + 0.35, 0.6); b.grincement(TL['salut'], 0.9, 0.25)
    for i in range(4): b.tampon(TL['schema'] + 0.1 + i*0.45, 0.35)
    b.tampon(TL['schema'] + 2.1, 0.8)
    x = TL['main'] + 0.11
    while x < TL['plat']: bip(b, x); x += 0.75
    bip(b, TL['plat'], d=1.6, g=0.28); stinger(b, TL['plat'], 0.6)
    b.tics([TL['carnet'] + 0.5 + k*0.12 for k in range(12)], 0.15)
    cloche(b, TL['dedans'] - 0.15, 0.4)
    boing(b, TL['renverse'] - 0.1, 0.45, 260); b.tampon(TL['renverse'] + 0.1, 0.7)
    b.grincement(TL['cellule'], 1.2, 0.3)
    b.battement(TL['cellule'] + 0.4, n=int((TL['coupe'] - TL['cellule'] - 0.4)/0.55), ecart=0.55, g=0.6)
    montee(b, TL['proche'] - 1.2, 1.2, 0.35); stinger(b, TL['proche'])
    b.musique(debut=TL['arret'], fin=TL['coupe'])
    b.boum(TL['coupe'], 1.0)
    b.sirene(TL['breche'], 1.2); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "TU LE LAISSERAIS\nTE SOIGNER ?", "en": "WOULD YOU LET IT\nCURE YOU?"}
MINI = {"fr": "TU TE LAISSERAIS SOIGNER ?", "en": "WOULD YOU LET IT CURE YOU?"}

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2))
    nom = f"jour04-scp049-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        print(miniature(dessin, T_ACCROCHE, JOUR, "SCP-049", TX['surnom'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=1040)); sys.exit()
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['salut'] + 0.5, TL['schema'] + 2.6, TL['plat'] - 0.5, TL['plat'] + 0.3,
            TL['carnet'] + 2.0, TL['dedans'] - 0.5, TL['renverse'] + 0.4, TL['dit1'] + 1.0, TL['proche'] - 0.3, T_ACCROCHE,
            TL['coupe'] + 0.4, TL['breche'] + 0.5, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

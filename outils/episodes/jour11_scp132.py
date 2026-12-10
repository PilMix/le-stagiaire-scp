"""Jour 11 : SCP-132 « Le Desert brise » / « The Broken Desert » — episode bilingue (SCP_LANGUE=fr|en), version longue (>= 61 s,
cible 65-75 s). SCP demande en commentaire (YouTube FR, @Este-word). SCP-3006, demande le meme jour, est ecarte : l'article
met en scene un personnage de serie TV protege (interdit par la charte).
Lecons appliquees (etat/lecons.md) : accroche = menace directe au tutoiement (« IL SAIT QUE TU ES LA… ») ; le SCP et son danger
montres tot (tempete de sable dans un bureau avant 25 s).
Decors differents des Jours 9-10 (ni exterieur, ni GPS, ni jumelles, ni cellule capitonnee, ni post-it, ni horloge) :
Roulette « presque » -> une pyramide de verre sur velours noir, un desert vivant dedans -> le stagiaire derriere le verre, le
scorpion l'ignore (« IL NE TE VOIT PAS ») -> un bureau d'employe : la pyramide sert de deco, tombe, TEMPETE DE SABLE (coup)
-> regle -> quai de livraison : le carton sans expediteur -> l'etabli : le puzzle, les deserts se rejoignent, une caravane passe
d'une pyramide a l'autre -> l'etagere des 37 : treize deviennent rouges (coup) -> les treize assemblees : MARS, deux lunes
(coup) -> des traces de pas apparaissent une a une (coup) -> elles arrivent contre le verre : une main (coup) -> cafe
renverse, la pyramide bascule (coup) -> ralenti -> elle se brise : 0 km/h, rien -> une trace de pas sur NOTRE carrelage
(coup), puis d'autres -> BRECHE -> ecran de fin -> boucle. Rien de gore : seulement du sable et des empreintes.
Usage : SCP_LANGUE=fr python3 jour11_scp132.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json, random
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp132

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 11
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE DÉSERT BRISÉ", taille="10 CM", voit="IL NE TE VOIT PAS.", autorise="DÉCO AUTORISÉE", mug="JE ♥ LUNDI",
            tempete="TEMPÊTE DE SABLE", regle1="POUR SURVIVRE :", regle2="NE LA FAIS", regle2b="JAMAIS TOMBER.",
            hud="ZONE 23 · JOUR {n} · 14:{m:02d}", fragile="FRAGILE", etiq=["À TRIER", "37 PIÈCES", "EXPÉDITEUR :"], inconnu="INCONNU",
            sup=["SUPERVISEUR :", "« NE TOUCHE PAS", "À TON CAFÉ. »"], terre="TERRE", mars="MARS", vent="VENT", kmh="0 KM/H",
            rouges="13 / 37", clic="CLIC !"),
 'en': dict(surnom="THE BROKEN DESERT", taille="4 INCHES", voit="IT CAN'T SEE YOU.", autorise="APPROVED DECOR", mug="I ♥ MONDAYS",
            tempete="SANDSTORM", regle1="HOW TO SURVIVE:", regle2="NEVER EVER", regle2b="DROP ONE.",
            hud="AREA 23 · DAY {n} · 14:{m:02d}", fragile="FRAGILE", etiq=["TO SORT", "37 PIECES", "SENDER:"], inconnu="UNKNOWN",
            sup=["SUPERVISOR:", "“STAY AWAY FROM", "YOUR COFFEE.”"], terre="EARTH", mars="MARS", vent="WIND", kmh="0 MPH",
            rouges="13 / 37", clic="CLICK!"),
}[L]
# instants a l'interieur des repliques (part de la duree), mesures sur les voix generees (pauses)
REP = {'fr': dict(desert=.58, etiq=.64, touche=.60, agrandit=.82, rouge=.80, mars=.78, traces=.63, cafe=.64, rien=.42, trace=.15),
       'en': dict(desert=.58, etiq=.66, touche=.57, agrandit=.76, rouge=.72, mars=.78, traces=.78, cafe=.60, rien=.40, trace=.20)}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
def rep(k, cle): return V[k] + D[k]*REP[cle]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.3)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.35)
TL['pyr'] = e + 0.25; e = dire('l3', TL['pyr'] + 0.3); TL['classe'] = V['l3'] + D['l3']*0.08; TL['desert'] = rep('l3', 'desert')
TL['betes'] = e + 0.25; e = dire('l3b', TL['betes'] + 0.15)
TL['bureau'] = e + 0.4; e = dire('l4', TL['bureau'] + 0.2); TL['tombe'] = e - 0.35; TL['tempete'] = e + 0.4; e = dire('l4b', TL['tempete'] + 0.15)       # COUP 1
TL['regle'] = e + 0.4; e = dire('l5', TL['regle'] + 0.2)
TL['quai'] = e + 0.45; e = dire('m1', TL['quai'] + 0.2); TL['etiq'] = rep('m1', 'etiq')
TL['puzzle'] = e + 0.4; e = dire('m2', TL['puzzle'] + 0.2); TL['touche'] = rep('m2', 'touche'); TL['agrandit'] = rep('m2', 'agrandit')
TL['etagere'] = e + 0.85; e = dire('m3', TL['etagere'] + 0.2); TL['rouge'] = rep('m3', 'rouge')                                         # COUP 2
TL['mars'] = e + 0.35; e = dire('m4', TL['mars'] + 0.2); TL['titre'] = rep('m4', 'mars')                                                # COUP 3
TL['pas'] = e + 0.35; e = dire('m5', TL['pas'] + 0.15); TL['traces'] = rep('m5', 'traces')                                              # COUP 4
e = dire('m6', e + 0.35); TL['main'] = e + 0.3                                                                                          # COUP 5
T_ACCROCHE = TL['main'] + 0.85                                            # la main contre le verre, sans sous-titre
TL['recul'] = TL['main'] + 1.2; e = dire('m7', TL['recul'] + 0.15); TL['cafe'] = rep('m7', 'cafe')                                     # COUP 6
TL['vol'] = e + 0.2; TL['brise'] = TL['vol'] + 1.2                                                                                      # COUP 7
e = dire('m8', TL['brise'] + 0.6); TL['rien'] = rep('m8', 'rien')
TL['sol'] = e + 0.6; e = dire('m9', TL['sol'] + 0.1); TL['trace'] = rep('m9', 'trace')                                                  # COUP 8
TL['marche'] = e + 0.35; TL['breche'] = TL['marche'] + 1.3; TL['fin'] = TL['breche'] + 1.3
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6

SURVIE = [(TL['quai'], 98), (TL['puzzle'], 91), (TL['rouge'], 64), (TL['titre'], 51), (TL['traces'], 33), (TL['main'], 12),
          (TL['cafe'], 7), (TL['brise'], 4), (TL['trace'], 1)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['tempete'], 0.9), (TL['rouge'], 0.7), (TL['titre'], 0.7), (TL['traces'], 0.6), (TL['main'], 1.0),
           (TL['cafe'], 0.8), (TL['brise'], 1.0), (TL['trace'], 0.9), (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-132", TX['surnom'], "SUR", lambda c, cx, fy: scp132.dessiner(c, cx, fy - 10, 0.62, 0.0, ombre=False),
                           JOUR, t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("cent trente-deux", "SCP-132"), ("one thirty-two", "SCP-132")]
st = SousTitres(surligner={"SCP", "PRESQUE…", "ALMOST…", "SÛR.", "SAFE.", "PYRAMIDES", "PYRAMIDS", "DÉSERT", "DESERT", "VOIR.", "SEE",
                           "BUREAU", "OFFICE", "TOMBE.", "FELL.", "TOMBÉE.", "BUREAU.", "OFFICE.", "TEMPÊTE", "SANDSTORM", "JAMAIS", "TOMBER.", "NEVER", "DROP", "CARTON", "BOX",
                           "PERSONNE", "NOBODY", "PUZZLE", "S'AGRANDIT.", "BIGGER.", "TREIZE", "THIRTEEN", "ROUGE.", "RED", "TERRE.", "EARTH.",
                           "MARS.", "TRACES", "FOOTPRINTS.", "FOOTPRINT…", "MOI.", "TOWARD", "CAFÉ", "COFFEE", "BRISÉE.", "SHATTERED.",
                           "RIEN", "NOTHING", "TRACE", "MAUVAIS", "WRONG", "VERRE.", "GLASS.", "COMMENTAIRE.", "COMMENTS.", "?", "!"})
_SP = {k: v for k, v in SPECS.items() if k != 'blocs'}
if 'p1' not in _SP: _SP['p1'] = {"texte": [L == 'fr' and "Ah non... presque..." or "Oh no... almost..."]}
sous_titres_auto(st, _SP, VOIX, V, NUM, sauf=('l2',))

def hud0(c, t):
    c.set_source_rgba(0, 0, 0, 0.55); rrect(c, 40, 60, 570, 64, 10); c.fill()
    if int(t*2) % 2 == 0: c.set_source_rgba(*RED); c.arc(76, 92, 12, 0, 2*math.pi); c.fill()
    text(c, TX['hud'].format(n=JOUR, m=int(2 + max(0, t - TL['quai'])*0.12)), 100, 104, 32, hexc('f2f2f2'), fnt='DejaVu Sans Mono', align='l', bold=True)

def etiquette(c, t, t0, s, x, y, taille, fond, coul, rot=-0.05, fnt='Archivo Black'):
    """Bandeau qui « saute » a l'ecran a l'instant t0."""
    if t < t0: return
    a = eback(seg(t, t0, t0 + 0.3)); font(c, fnt, taille); w = c.text_extents(s).width
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(a, .01), max(a, .01))
    c.set_source_rgba(0, 0, 0, .35); rrect(c, -w/2 - 34, -taille*.82, w + 80, taille*1.35, 16); c.fill()
    c.set_source_rgba(*fond); rrect(c, -w/2 - 40, -taille*.9, w + 80, taille*1.35, 16); c.fill()
    text(c, s, 0, taille*.1, taille, coul, fnt=fnt); c.restore()

# ---------------------------------------------------------------- elements propres a l'episode
def scorp(x0, v, y, s):
    return lambda c, t: scp132.scorpion(c, x0 + v*t, y, s, t)

def tourbillon(c, t, u):
    """Tempete de sable plein ecran ; u : 0 -> 1 (force). Trainees qui filent + papiers qui volent."""
    c.set_source_rgba(0.85, 0.58, 0.26, 0.78*u); c.paint()
    r = random.Random(12)
    for k in range(150):
        v = r.uniform(1400, 3400); x = (r.uniform(0, 1900) + t*v) % 1900 - 400; y = r.uniform(-50, 1950) + 40*math.sin(t*5 + k)
        c.set_source_rgba(*hexc(r.choice(['f6d59a', 'c98a45', '8f5c2a', 'ffe9bf']), u*r.uniform(.3, .85))); c.set_line_width(r.uniform(3, 12))
        c.move_to(x, y); c.line_to(x + r.uniform(60, 260), y - r.uniform(-12, 30)); c.stroke()
    for k in range(9):
        v = r.uniform(900, 1700); x = (r.uniform(0, 1500) + t*v) % 1500 - 200; y = r.uniform(200, 1500) + 90*math.sin(t*4 + k*2)
        c.save(); c.translate(x, y); c.rotate(t*r.uniform(3, 8)); c.scale(1, .5 + .5*math.sin(t*7 + k)**2)
        c.set_source_rgba(*hexc('f8f4e8', u)); c.rectangle(-55, -75, 110, 150); c.fill()
        c.set_source_rgba(.4, .4, .45, u)
        for j in range(5): c.rectangle(-40, -55 + j*24, 80, 5); c.fill()
        c.restore()

def gobelet(c, x, y, s=1.0, rot=0.0, plein=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def g(c, sh, a):
        c.move_to(-48, -140); c.line_to(48, -140); c.line_to(38, 0); c.line_to(-38, 0); c.close_path(); fillc(c, sh, hexc('fbfbf7'), a); c.fill()
    shadowed(c, g, 5, 6); c.set_source_rgba(*hexc('7a4a2a')); c.rectangle(-45, -92, 90, 44); c.fill()
    c.restore()

def gouttes(c, x, y, u, n=12, g=5):
    r = random.Random(g); c.set_source_rgba(*hexc('6b3e22'))
    for k in range(n):
        a = r.uniform(-2.9, -0.2); v = r.uniform(120, 420)
        c.arc(x + math.cos(a)*v*u, y + math.sin(a)*v*u + 300*u*u, r.uniform(7, 18), 0, 2*math.pi); c.fill()

# ---------------------------------------------------------------- scenes
def scene_pyr(c, t):
    """Revelation : la pyramide sur velours noir, un vrai desert dedans ; la camera s'approche."""
    g = cairo.RadialGradient(540, 900, 60, 540, 900, 1100); g.add_color_stop_rgba(0, .16, .12, .20, 1); g.add_color_stop_rgba(1, .03, .025, .05, 1); c.set_source(g); c.paint()
    z = 0.92 + 0.34*eout(seg(t, TL['pyr'], TL['betes']))
    c.save(); zoom(c, z, 540, 980)
    c.set_source_rgba(*hexc('1a1422')); c.save(); c.translate(540, 1330); c.scale(1, .24); c.arc(0, 0, 440, 0, 2*math.pi); c.restore(); c.fill()
    c.set_source_rgba(*hexc('2c2438')); c.save(); c.translate(540, 1316); c.scale(1, .24); c.arc(0, 0, 430, 0, 2*math.pi); c.restore(); c.fill()
    scp132.dessiner(c, 520, 1370, 1.12, t, contenu=scorp(250, 0, 830, .9) if t > TL['desert'] else None, eclat=.35)
    c.restore()
    a = seg(t, TL['pyr'], TL['pyr'] + 0.3)
    text(c, "SCP-132", 540, 260, 150, col(RED, a=a), stroke=14)
    text(c, TX['surnom'], 540, 370, 70, col(BLANC, a=a), fnt='Archivo Black', stroke=10)
    etiquette(c, t, TL['classe'], T("classe") + T("SUR"), 540, 478, 46, GRN, INK, 0)
    if t >= TL['desert']: etiquette(c, t, TL['desert'] + .5, TX['taille'], 880, 1530, 64, YEL, INK, -.07, 'Anton')

def scene_betes(c, t):
    """Le stagiaire fait coucou derriere le verre : le scorpion ne le voit pas."""
    c.set_source_rgba(*hexc('1d2735')); c.paint()
    g = cairo.RadialGradient(540, 300, 30, 540, 700, 1100); g.add_color_stop_rgba(0, 1, .95, .8, .35); g.add_color_stop_rgba(1, 1, .95, .8, 0); c.set_source(g); c.paint()
    c.save(); c.translate(0, -170); stagiaire(c, t, regard=(0.2*math.sin(t*5), 0.9), expression='content', gobelet=False, inclinaison=.06*math.sin(t*6)); c.restore()
    x = 170 + 60*math.sin(t*9); c.save(); c.translate(170, 1250); c.rotate(.35*math.sin(t*11) - .1)     # main qui fait coucou
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*COAT); c.set_line_width(84); c.move_to(60, 420); c.line_to(0, 90); c.stroke()
    c.set_source_rgba(*SKIN); c.arc(0, 10, 58, 0, 2*math.pi); c.fill(); c.set_line_width(26)
    for k in range(4): an = -2.15 + k*.4; c.move_to(0, 0); c.line_to(112*math.cos(an), 10 + 112*math.sin(an)); c.stroke()
    c.set_line_width(26); c.move_to(20, 20); c.line_to(82, -14); c.stroke(); c.restore()
    c.set_source_rgba(*hexc('3a2d24')); c.rectangle(0, 1560, 1080, 360); c.fill(); c.set_source_rgba(*hexc('513f32')); c.rectangle(0, 1560, 1080, 20); c.fill()
    scp132.dessiner(c, 640, 1640, .98, t, contenu=scorp(150, 260*1, 830, 1.0) if False else (lambda c, tt: scp132.scorpion(c, 330 + 130*(tt - TL['betes']), 800, 1.0, tt)))
    etiquette(c, t, TL['betes'] + .5, TX['voit'], 540, 330, 72, YEL, INK, -.03)

def bureau_fond(c):
    c.set_source_rgba(*hexc('b9b29a')); c.paint()
    c.set_source_rgba(*hexc('a69f87'))
    for x in range(0, 1080, 180): c.rectangle(x, 0, 6, 1300); c.fill()
    def ecr(c, sh, a): rrect(c, 90, 640, 460, 340, 18); fillc(c, sh, hexc('2b2f36'), a); c.fill(); c.rectangle(290, 980, 60, 130); fillc(c, sh, hexc('2b2f36'), a); c.fill()
    shadowed(c, ecr)
    c.set_source_rgba(*hexc('3f6db0')); c.rectangle(112, 662, 416, 296); c.fill(); text(c, "SCP", 320, 850, 120, hexc('ffffff', .25), fnt='Anton')
    for x, y, h in ((640, 300, 'ffe066'), (780, 330, 'ff9fb0'), (900, 280, 'a0e6b0')):           # pense-betes au mur
        c.set_source_rgba(*hexc(h)); c.rectangle(x, y, 110, 110); c.fill(); c.set_source_rgba(.3, .3, .3, .7)
        for k in range(3): c.rectangle(x + 14, y + 26 + k*24, 80, 6); c.fill()
    c.set_source_rgba(*hexc('7b4f2c')); c.rectangle(0, 1110, 1080, 70); c.fill(); c.set_source_rgba(*hexc('5f3b20')); c.rectangle(0, 1180, 1080, 740); c.fill()
    c.set_source_rgba(*hexc('8c5c36')); c.rectangle(0, 1110, 1080, 14); c.fill()
    c.set_source_rgba(*hexc('4e2f19')); rrect(c, 80, 1260, 420, 200, 12); c.stroke(); rrect(c, 580, 1260, 420, 200, 12); c.stroke()
    def mug(c, sh, a): rrect(c, 590, 985, 130, 130, 14); fillc(c, sh, hexc('e0283a'), a); c.fill()
    c.set_source_rgba(*hexc('e0283a')); c.set_line_width(18); c.arc(590, 1050, 34, 1.6, 4.7); c.stroke(); shadowed(c, mug)
    text(c, TX['mug'].split(' ♥ ')[0] + " ♥", 655, 1045, 36, BLANC, fnt='DejaVu Sans Mono', bold=True); text(c, TX['mug'].split(' ♥ ')[1], 655, 1085, 26 if L == 'fr' else 21, BLANC, fnt='Archivo Black')

def scene_bureau(c, t):
    """Un bureau d'employe ; la pyramide sert de deco, glisse... et la tempete envahit la piece."""
    tb, tt_ = TL['tombe'], TL['tempete']
    c.save()
    if t >= tt_: secousse(c, t, 26)
    bureau_fond(c)
    if t < tt_:
        u = seg(t, tb, tb + .35); x = 850 + 110*u + 260*seg(t, tb + .35, tt_); rot = .9*seg(t, tb, tb + .5) + 2.4*seg(t, tb + .5, tt_)
        y = 1125 + 900*seg(t, tb + .35, tt_)**2
        scp132.dessiner(c, x, y, .46, t, angle=rot, ombre=t < tb)
    etiquette(c, t, TL['bureau'] + .35, TX['autorise'], 540, 500, 62, GRN, INK, -.06) if t < tb else None
    c.restore()
    if t >= tt_:
        tourbillon(c, t, clamp((t - tt_)/.25))
        etiquette(c, t, tt_ + .15, TX['tempete'], 540, 620, 96 if L == 'fr' else 130, RED, BLANC, -.05, 'Anton')

def scene_regle(c, t):
    """Panneau de la regle : la pyramide en equilibre au bord du vide."""
    c.set_source_rgba(*hexc('12151c')); c.paint()
    hazard(c, 0, 150, 1080, 40); hazard(c, 0, 690, 1080, 40)
    text(c, TX['regle1'], 540, 280, 58, YEL, fnt='Archivo Black', stroke=8)
    a = eback(seg(t, V['l5'] + D['l5']*.3, V['l5'] + D['l5']*.3 + .3))
    if a > 0: c.save(); c.translate(540, 440); c.scale(max(a, .01), max(a, .01)); text(c, TX['regle2'], 0, 0, 130, BLANC, stroke=12); c.restore()
    a = eback(seg(t, V['l5'] + D['l5']*.6, V['l5'] + D['l5']*.6 + .3))
    if a > 0: c.save(); c.translate(540, 610); c.scale(max(a, .01), max(a, .01)); text(c, TX['regle2b'], 0, 0, 140, RED, stroke=12); c.restore()
    def etag(c, sh, a): c.rectangle(0, 1430, 600, 60); fillc(c, sh, hexc('6c7584'), a); c.fill()
    shadowed(c, etag)
    scp132.dessiner(c, 520, 1440, .95, t, angle=.10 + .07*math.sin(t*4), ombre=False)

def carton(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (px, ps) in enumerate(((-190, .42), (170, .40), (-20, .52))): scp132.dessiner(c, px, -440 + (30 if k < 2 else 50), ps, 0.0, mars=False, ombre=False)
    def b(c, sh, a): c.rectangle(-340, -470, 680, 470); fillc(c, sh, hexc('b98a56'), a); c.fill()
    shadowed(c, b, 12, 14, .5)
    c.set_source_rgba(*hexc('a37645')); c.move_to(-340, -470); c.line_to(-430, -380); c.line_to(-430, -340); c.line_to(-340, -420); c.close_path(); c.fill()
    c.move_to(340, -470); c.line_to(430, -380); c.line_to(430, -340); c.line_to(340, -420); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('d8c08a', .8)); c.rectangle(-340, -110, 680, 60); c.fill()
    c.save(); c.translate(-180, -340); c.rotate(-.08); c.set_source_rgba(*RED); rrect(c, -130, -50, 260, 84, 10); c.fill(); text(c, TX['fragile'], 0, 14, 56, BLANC, fnt='Anton'); c.restore()
    c.set_source_rgba(*hexc('f6f3ea')); c.rectangle(0, -410, 300, 260); c.fill()
    for i, l in enumerate(TX['etiq']): text(c, l, 20, -360 + i*52, 34, INK, fnt='DejaVu Sans Mono', align='l', bold=True)
    c.set_source_rgba(*INK); c.rectangle(20, -232, 260, 54); c.fill(); text(c, TX['inconnu'], 150, -192, 38, YEL, fnt='DejaVu Sans Mono', bold=True)
    c.restore()

def scene_quai(c, t):
    """Quai de livraison : rideau metallique, tapis a rouleaux, le carton sans expediteur ; puis gros plan sur l'etiquette."""
    u = eout(seg(t, TL['etiq'] - .15, TL['etiq'] + .45))
    c.save(); zoom(c, 1 + .85*u, 1040, 1037)
    c.set_source_rgba(*hexc('232a35')); c.paint()
    c.set_source_rgba(*hexc('3a4454')); c.rectangle(120, 200, 840, 900); c.fill()
    for k in range(18): c.set_source_rgba(0, 0, 0, .28); c.rectangle(120, 200 + k*50, 840, 8); c.fill()
    hazard(c, 80, 180, 40, 940); hazard(c, 960, 180, 40, 940)
    g = cairo.RadialGradient(540, 180, 20, 540, 700, 1000); g.add_color_stop_rgba(0, 1, .93, .75, .4); g.add_color_stop_rgba(1, 1, .93, .75, 0); c.set_source(g); c.paint()
    c.set_source_rgba(*hexc('171b22')); c.rectangle(0, 1250, 1080, 670); c.fill()
    c.set_source_rgba(*hexc('596373')); c.rectangle(0, 1250, 1080, 40); c.fill()
    for k in range(12): c.set_source_rgba(*hexc('8b95a5')); c.arc(45 + k*92, 1300, 34, 0, 2*math.pi); c.fill(); c.set_source_rgba(*hexc('4a5261')); c.arc(45 + k*92, 1300, 12, 0, 2*math.pi); c.fill()
    x = 660 + 700*(1 - eout(seg(t, TL['quai'] - .1, TL['quai'] + .7)))
    stagiaire_pied(c, t, 200, 1800, 1.0, 'debout', 'face', expression='inquiet' if t > TL['etiq'] else 'neutre', regard=(.9, -.1), objet='cafe')
    carton(c, x, 1256, .95)
    c.restore()

PZ = scp132.grille(350, 540, 490)
ORDRE = [10, 5, 11, 6, 7, 12, 4, 9, 3, 8, 1, 0, 2]                        # ordre d'arrivee des pieces (5 = centre rangee 2)
DEP = [(-420, 700, -2.2), (460, 640, 1.9), (-620, 260, -1.6), (640, 160, 1.5), (-560, -520, 1.8), (600, -560, -1.7), (40, 860, 2.4),
       (-700, 520, 1.2), (700, 480, -1.3), (-300, -720, 2.0), (300, -760, -2.0), (-720, -160, 1.4), (720, -200, -1.4)]

def etabli(c):
    """Plan de travail vu de dessus : tapis de decoupe vert quadrille."""
    c.set_source_rgba(*hexc('1d4a45')); c.paint(); c.set_source_rgba(1, 1, 1, .09); c.set_line_width(2)
    for k in range(0, 1920, 60): c.move_to(0, k); c.line_to(1080, k); c.stroke()
    for k in range(0, 1080, 60): c.move_to(k, 0); c.line_to(k, 1920); c.stroke()
    c.set_source_rgba(*hexc('c8cdd4')); c.save(); c.translate(960, 1500); c.rotate(.5); c.rectangle(-18, -230, 36, 400); c.fill(); c.restore()   # regle
    c.set_source_rgba(*hexc('6b3e22', .5)); c.set_line_width(12); c.arc(120, 340, 70, 0, 5.6); c.stroke()                                    # rond de cafe

def caravane(x0, v):
    """Trois dromadaires qui traversent le desert, d'une pyramide a l'autre (repere de paysage)."""
    def f(c, t):
        for k in range(3):
            x = x0 + v*t - k*150; y = 705 + 8*math.sin(t*7 + k)
            c.save(); c.translate(x, y); c.scale(1.05, 1.05); c.set_source_rgba(*hexc('5a3a1e')); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(9)
            for j, xx in enumerate((-30, -18, 24, 36)): c.move_to(xx, 0); c.line_to(xx + 9*math.sin(t*9 + j*2), 52); c.stroke()
            c.save(); c.scale(1, .6); c.arc(0, -8, 46, 0, 2*math.pi); c.restore(); c.fill(); c.arc(-2, -30, 20, 0, 2*math.pi); c.fill()
            c.set_line_width(15); c.move_to(38, -8); c.curve_to(66, 0, 60, -40, 70, -62); c.stroke(); c.set_line_width(17); c.move_to(70, -62); c.line_to(90, -58); c.stroke()
            c.restore()
    return f

def scene_puzzle(c, t):
    """Les morceaux se rejoignent : clic, clic... le desert s'agrandit et une caravane passe d'une pyramide a l'autre."""
    etabli(c)
    t2 = TL['agrandit']
    av = caravane(150 - 260*TL['touche'], 260)
    for i, k in enumerate(ORDRE):
        t0 = TL['puzzle'] - .4 if i == 0 else TL['touche'] - .35 if i == 1 else t2 - .3 + (i - 2)*.085
        u = eout(seg(t, t0, t0 + .35)); dx, dy, rot = DEP[i]
        if i > 1 and t < t0: dx, dy = dx*1.0, dy*1.0
        scp132.piece(c, PZ[k], t, False, dx*(1 - u), dy*(1 - u), rot*(1 - u), contenu=av, bord=1 - .65*seg(t, t0 + .35, t0 + .9))
    for i in range(1, 13):
        t0 = TL['touche'] if i == 1 else t2 + .05 + (i - 2)*.085
        if t0 <= t < t0 + .25:
            tri = PZ[ORDRE[i]]; gx = sum(p[0] for p in tri)/3; gy = sum(p[1] for p in tri)/3
            c.set_source_rgba(1, 1, .8, .5*(1 - (t - t0)/.25)); c.move_to(*tri[0]); c.line_to(*tri[1]); c.line_to(*tri[2]); c.close_path(); c.fill()
    if TL['touche'] <= t < t2: etiquette(c, t, TL['touche'], TX['clic'], 540, 380, 90, YEL, INK, -.06, 'Anton')

ROUGES = {2, 5, 8, 11, 12, 16, 18, 21, 24, 27, 29, 33, 35}                 # les 13 pyramides martiennes de l'etagere
def scene_etagere(c, t):
    """Etagere des 37 pyramides (5 rangees) ; treize s'allument en rouge."""
    c.set_source_rgba(*hexc('1b1e26')); c.paint()
    rg = t >= TL['rouge']; n = 0
    for j, nb in enumerate((6, 6, 8, 8, 9)):
        y = 560 + j*225
        c.set_source_rgba(*hexc('4a3a2c')); c.rectangle(20, y, 1040, 26); c.fill(); c.set_source_rgba(*hexc('6a543f')); c.rectangle(20, y, 1040, 8); c.fill()
        for k in range(nb):
            x = (470 if j < 2 else 540) + (k - (nb - 1)/2)*110; r = n in ROUGES
            if r and rg:
                a = clamp((t - TL['rouge'])/.15); g = cairo.RadialGradient(x, y - 80, 5, x, y - 80, 130)
                g.add_color_stop_rgba(0, 1, .2, .1, .75*a*(.8 + .2*math.sin(t*12 + n))); g.add_color_stop_rgba(1, 1, .2, .1, 0); c.set_source(g); c.arc(x, y - 80, 130, 0, 2*math.pi); c.fill()
            mini(c, x, y + 2, .26, r, dim=rg and not r)
            n += 1
    if rg: etiquette(c, t, TL['rouge'] + .1, TX['rouges'], 540, 320, 120, RED, BLANC, -.04, 'Anton')

_MINI = {}
def mini(c, x, y, s, mars, dim=False):
    """Petite pyramide (mise en cache : elle est dessinee 37 fois par image)."""
    k = (mars, round(s, 3))
    if k not in _MINI:
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(720*s) + 8, int(620*s) + 8); cc = cairo.Context(S)
        scp132.dessiner(cc, 360*s, 600*s, s, 0.0, mars=mars, ombre=False); _MINI[k] = S
    c.set_source_surface(_MINI[k], x - 360*s, y - 600*s); c.paint()
    if dim: c.set_source_rgba(.08, .09, .12, .62); c.mask_surface(_MINI[k], x - 360*s, y - 600*s)

def n_traces(t):
    if t < TL['traces']: return 0
    return 3*seg(t, TL['traces'], TL['traces'] + .5) + 3*seg(t, TL['traces'] + .7, V['m6']) + 3*seg(t, V['m6'] + .1, TL['main'] - .1)

def mars_mur(c, t):
    """Les treize pyramides assemblees : un grand morceau de Mars."""
    c.set_source_rgba(*hexc('14090b')); c.paint()
    g = cairo.RadialGradient(540, 950, 100, 540, 950, 1000); g.add_color_stop_rgba(0, .55, .16, .08, .7); g.add_color_stop_rgba(1, .55, .16, .08, 0); c.set_source(g); c.paint()
    n = n_traces(t)
    for k, tri in enumerate(PZ): scp132.piece(c, tri, t, True, contenu=(lambda c, tt: scp132.traces(c, n)) if n > 0 else None, bord=.35)
    h = 350*math.sqrt(3)/2                                                # contour du bloc
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(1, .8, .7, .9); c.set_line_width(9)
    for i, (x, y) in enumerate(((365, 490), (540, 490), (715, 490))): pass
    if t >= TL['main']:
        a = clamp((t - TL['main'])/.06); sc = 1.35 - .35*eout(seg(t, TL['main'], TL['main'] + .18))
        scp132.main_vitre(c, 540, 1030, 1.2*sc, a)

def scene_mars(c, t):
    z = 1 + .06*seg(t, TL['mars'], TL['pas']) + .18*eout(seg(t, TL['pas'], V['m6'] + D['m6']))
    c.save(); zoom(c, z, 540, 1050)
    if t >= TL['main']: secousse(c, t, 10*clamp(1 - (t - TL['main'])/.5))
    mars_mur(c, t); c.restore()
    if t < TL['pas']:
        if V['m4'] <= t < TL['titre']:
            text(c, TX['terre'], 540, 350, 110, hexc('9fb6cc'), stroke=12)
            u = seg(t, V['m4'] + D['m4']*.28, V['m4'] + D['m4']*.28 + .2)
            c.set_source_rgba(*RED); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
            if u > 0 and t < TL['titre']: c.move_to(360, 330); c.line_to(360 + 360*u, 300); c.stroke()
        if t >= TL['titre']:
            etiquette(c, t, TL['titre'], TX['mars'], 540, 345, 170, RED, BLANC, -.04, 'Anton')
    if t >= TL['main']: rouge(c, t, .35*clamp(1 - (t - TL['main'])/1.2))

def scene_recul(c, t):
    """Buste : il recule ; son coude envoie le cafe sur la pyramide martienne posee au bord de l'etabli."""
    caf = t >= TL['cafe']; u = eout(seg(t, TL['recul'], TL['recul'] + .35))
    c.set_source_rgba(*hexc('1b1e26')); c.paint()
    g = cairo.RadialGradient(860, 1250, 40, 860, 1250, 900); g.add_color_stop_rgba(0, 1, .3, .15, .5); g.add_color_stop_rgba(1, 1, .3, .15, 0); c.set_source(g); c.paint()
    stagiaire(c, t, x=540 - 90*u, y=-100 + 20*u, echelle=1.06 - .12*u, regard=(.9, .5), expression='panique', sueur=TL['recul'], tremble=True, gobelet=False, inclinaison=-.10*u)
    c.set_source_rgba(*hexc('1d4a45')); c.rectangle(0, 1490, 1000, 60); c.fill(); c.set_source_rgba(*hexc('12302d')); c.rectangle(0, 1550, 1000, 370); c.fill()
    v = seg(t, TL['cafe'] - .25, TL['cafe']); w = seg(t, TL['cafe'], TL['vol'])
    gx = 520 + 150*v; gobelet(c, gx + 40*w, 1500 - 110*math.sin(v*math.pi)*.6 - 60*v, 1.1, 1.0*v + .9*w)
    if caf: gouttes(c, gx + 60, 1400, eout(clamp((t - TL['cafe'])/.5)) , 16)
    scp132.dessiner(c, 850 + 70*w, 1505 + 12*w, .5, t, mars=True, angle=.12*math.sin(t*16)*(1 - w) + .75*w**1.5 if caf else 0, ombre=not caf, eclat=.25)

def scene_vol(c, t):
    """Ralenti : la pyramide tombe, gouttes de cafe suspendues, le carrelage approche."""
    u = seg(t, TL['vol'], TL['brise'])
    c.set_source_rgba(*hexc('101319')); c.paint()
    g = cairo.RadialGradient(540, 800 + 300*u, 60, 540, 800 + 300*u, 900); g.add_color_stop_rgba(0, 1, .35, .2, .55); g.add_color_stop_rgba(1, 1, .35, .2, 0); c.set_source(g); c.paint()
    c.save(); c.translate(0, 620*(1 - eout(u))); carrelage(c, 1360); c.restore()
    r = random.Random(4); c.set_source_rgba(*hexc('6b3e22'))
    for k in range(16):
        c.save(); c.translate(r.uniform(60, 1020), r.uniform(250, 1500) + 60*u*(k % 3)); c.scale(1, 1.35); c.arc(0, 0, r.uniform(8, 22), 0, 2*math.pi); c.restore(); c.fill()
    gobelet(c, 220 - 40*u, 640 + 120*u, 1.2, -1.2 - 1.2*u)
    scp132.dessiner(c, 560, 1000 + 330*u**2, .98, t, mars=True, angle=.5 + 1.7*u, ombre=False, contenu=lambda c, tt: scp132.traces(c, 9))

def carrelage(c, y0=760, f=1.0):
    """Sol carrele en perspective (point de fuite en haut), a partir de y0."""
    c.save(); c.rectangle(0, y0, 1080, 1920 - y0 + 700); c.clip()
    c.set_source_rgba(*col(hexc('c3c8c9'), k=f)); c.paint()
    ys = [y0 + 1160*(k/11)**1.7 for k in range(18)]
    for j in range(17):
        for i in range(-9, 10):
            if (i + j) % 2: continue
            fa, fb = (.30 + .75*(ys[j] - y0)/1160), (.30 + .75*(ys[j + 1] - y0)/1160)
            c.move_to(540 + i*210*fa, ys[j]); c.line_to(540 + (i + 1)*210*fa, ys[j]); c.line_to(540 + (i + 1)*210*fb, ys[j + 1]); c.line_to(540 + i*210*fb, ys[j + 1]); c.close_path()
            c.set_source_rgba(*col(hexc('8f979b'), k=f)); c.fill()
    g = cairo.LinearGradient(0, y0, 0, y0 + 900); g.add_color_stop_rgba(0, 0, 0, 0, .75); g.add_color_stop_rgba(1, 0, 0, 0, .15); c.set_source(g); c.paint()
    c.restore()

def debris(c, t, u=1.0):
    """Tas de sable rouge et eclats de verre."""
    c.set_source_rgba(0, 0, 0, .3); c.save(); c.translate(550, 1015); c.scale(1, .3); c.arc(0, 0, 300*u, 0, 2*math.pi); c.restore(); c.fill()
    c.set_source_rgba(*hexc('a94a30')); c.save(); c.translate(540, 1010); c.scale(1, .3); c.arc(0, 0, 290*u, 0, 2*math.pi); c.restore(); c.fill()
    c.set_source_rgba(*hexc('c9603c')); c.move_to(310, 1005); c.curve_to(420, 985, 480, 900 + 90*(1 - u), 545, 895 + 100*(1 - u)); c.curve_to(610, 900 + 90*(1 - u), 660, 985, 770, 1005)
    c.curve_to(660, 1060, 420, 1060, 310, 1005); c.close_path(); c.fill()
    r = random.Random(21)
    for k in range(26):
        a = r.uniform(0, 6.28); d = r.uniform(120, 560)*u; x, y = 540 + d*math.cos(a), 1010 + d*.36*math.sin(a); s = r.uniform(14, 46)*(1 + (y - 1010)/500)
        c.save(); c.translate(x, y); c.rotate(r.uniform(0, 6.28)); c.move_to(0, -s); c.line_to(s*.8, s*.5); c.line_to(-s*.6, s*.35); c.close_path()
        c.set_source_rgba(.85, .95, 1, .45); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(3); c.stroke(); c.restore()

PAS = [(600, 1150, .62, 1), (500, 1270, .82, -1), (610, 1420, 1.08, 1), (470, 1640, 1.5, -1), (650, 1900, 2.0, 1)]
def scene_brise(c, t):
    """Le carrelage, le sable rouge, les eclats : aucun vent. Puis une trace de pas... puis d'autres, vers nous."""
    f = flicker(t, .30, .30) if t >= TL['trace'] else 1.0
    z = 1 + .10*seg(t, TL['sol'], TL['marche']) + .05*seg(t, TL['brise'], TL['sol'])
    c.save(); zoom(c, z, 540, 1100)
    c.set_source_rgba(*col(hexc('1c222c'), k=f)); c.paint()
    c.set_source_rgba(*col(hexc('2a3240'), k=f)); c.rectangle(0, 600, 1080, 130); c.fill(); hazard(c, 0, 690, 1080, 34)
    for x in (90, 930): c.set_source_rgba(*col(hexc('12302d'), k=f)); c.rectangle(x, 200, 60, 560); c.fill()
    c.set_source_rgba(*col(hexc('1d4a45'), k=f)); c.rectangle(-40, 170, 1160, 60); c.fill()
    carrelage(c, 724, f)
    debris(c, t, eout(seg(t, TL['brise'], TL['brise'] + .35)))
    if t >= TL['trace']:
        for k, (x, y, s, co) in enumerate(PAS):
            t0 = TL['trace'] if k == 0 else TL['marche'] + (k - 1)*.32
            if t >= t0:
                scp132.pied(c, x, y, s*(1.15 - .15*eout(seg(t, t0, t0 + .12))), .95, 'b4532c', co)
    c.restore()
    if t < TL['sol'] and t >= TL['rien'] - .2:
        a = eback(seg(t, TL['rien'] - .2, TL['rien'] + .1)); c.save(); c.translate(540, 440); c.scale(max(a, .01), max(a, .01))
        c.set_source_rgba(0, 0, 0, .75); rrect(c, -260, -110, 520, 200, 24); c.fill()
        text(c, TX['vent'], 0, -50, 44, hexc('9fb6cc'), fnt='DejaVu Sans Mono', bold=True); text(c, TX['kmh'], 0, 60, 110, GRN, fnt='Anton'); c.restore()
    if t >= TL['marche']: rouge(c, t, .5*seg(t, TL['marche'], TL['breche']))

def scene(c, t):
    if t < TL['pyr']: roulette.dessiner(c, t)
    elif t < TL['betes']: scene_pyr(c, t)
    elif t < TL['bureau']: scene_betes(c, t)
    elif t < TL['regle']: scene_bureau(c, t)
    elif t < TL['quai']: scene_regle(c, t)
    elif t < TL['puzzle']: scene_quai(c, t)
    elif t < TL['etagere']: scene_puzzle(c, t)
    elif t < TL['mars']: scene_etagere(c, t)
    elif t < TL['recul']: scene_mars(c, t)
    elif t < TL['vol']: scene_recul(c, t)
    elif t < TL['brise']: scene_vol(c, t)
    elif t < TL['breche']: scene_brise(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-132")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['quai'] <= t < TL['breche'] and not TL['main'] <= t < TL['recul']:
        hud0(c, t)
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

# ---------------------------------------------------------------- son (sons purs uniquement)
def verre(b, at, g=0.5, f0=1760.0):
    L_ = int(1.2*SR); k = np.arange(L_)/SR
    b._add(b.sfx, sum(np.sin(2*np.pi*f0*m*k)*a for m, a in ((1, .5), (1.5, .3), (2.24, .15)))*np.exp(-k/0.35), at, g)

def eclats(b, at, g=0.5):
    """Verre qui se brise : cascade de petites notes tres aigues (sinus purs)."""
    r = np.random.default_rng(6)
    for i in range(22):
        f = r.uniform(1900, 5200); L_ = int(0.25*SR); k = np.arange(L_)/SR
        b._add(b.sfx, np.sin(2*np.pi*f*k)*np.exp(-k/0.06)*0.3, at + abs(r.normal(0, .22)), g)

def accord(b, at, duree, g=0.3, fonds=(220.0, 277.2, 329.6, 440.0)):
    L_ = int(duree*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/(duree*0.4))*np.minimum(1, (duree - k)/(duree*0.4))
    b._add(b.sfx, sum(np.sin(2*np.pi*f*k)*(0.5 if i == 0 else 0.3) for i, f in enumerate(fonds))*env, at, g)

def bourrasque(b, at, duree, g=0.3):
    """Tempete : glissandos graves qui montent et descendent (sinus purs, pas de souffle)."""
    L_ = int(duree*SR); k = np.arange(L_)/SR; env = np.minimum(1, k/.1)*np.minimum(1, (duree - k)/.3)
    for m, w in ((1, 2.1), (1.34, 2.9), (1.78, 1.7)):
        f = 170*m + 70*m*np.sin(2*np.pi*w*k); b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*env*.33, at, g)

def pas_son(b, at, g=0.7): b.tampon(at, g); b.boum(at, g*.45)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    montee(b, TL['pyr'] - 0.6, 0.6, 0.2); verre(b, TL['pyr'], 0.35); accord(b, TL['pyr'], 2.2, 0.2); b.tampon(TL['classe'], .4); verre(b, TL['desert'], .25, 1320)
    for k in range(6): boing(b, TL['betes'] + .25 + k*.28, .10, 420)
    b.carillon(TL['bureau'] + .35, .3); b.tampon(TL['bureau'] + .35, .4)
    montee(b, TL['tombe'], max(.3, TL['tempete'] - TL['tombe']), .3); eclats(b, TL['tempete'], .5); stinger(b, TL['tempete'], .9); bourrasque(b, TL['tempete'], TL['regle'] - TL['tempete'] + .1, .35)
    accord(b, TL['regle'], 2.2, 0.22, (110.0, 164.8, 233.1)); b.tampon(V['l5'] + D['l5']*.3, .5); b.tampon(V['l5'] + D['l5']*.6, .7)
    b.tics([TL['quai'] + k*.07 for k in range(10)], .15); b.tampon(TL['quai'] + .7, .6); b.boum(TL['etiq'], .4)
    b.musique(debut=TL['arret'], fin=TL['traces'])
    verre(b, TL['touche'], .45, 1568); b.carillon(TL['touche'], .25)
    for i in range(11): verre(b, TL['agrandit'] + .05 + i*.085, .22, 1320*2**(i/12))
    accord(b, TL['agrandit'], 1.6, .18)
    montee(b, TL['rouge'] - .6, .6, .25); stinger(b, TL['rouge'], .8)
    stinger(b, TL['titre'], .7); accord(b, TL['titre'], 1.6, .2, (110.0, 138.6, 207.7))
    for a, n, d in ((TL['traces'], 3, .5), (TL['traces'] + .7, 3, V['m6'] - TL['traces'] - .7), (V['m6'] + .1, 3, TL['main'] - .2 - V['m6'])):
        for k in range(n): pas_son(b, a + k*d/n, .55)
    montee(b, TL['main'] - .7, .7, .35); stinger(b, TL['main'], 1.0); b.battement(TL['main'] + .3, n=3, ecart=.4, g=.6)
    boing(b, TL['cafe'] - .25, .35, 260); b.tampon(TL['cafe'], .6); stinger(b, TL['cafe'], .5); verre(b, TL['cafe'], .5)
    b.battement(TL['vol'], n=3, ecart=.4, g=.7); montee(b, TL['vol'], TL['brise'] - TL['vol'], .3)
    eclats(b, TL['brise'], .7); stinger(b, TL['brise'], .9)
    b.battement(TL['sol'], n=max(1, int((TL['trace'] - TL['sol'])/.5)), ecart=.5, g=.5)
    pas_son(b, TL['trace'], .7); stinger(b, TL['trace'], .45)
    for k in range(4): pas_son(b, TL['marche'] + k*.32, .8 + .12*k)
    montee(b, TL['marche'], TL['breche'] - TL['marche'], .3)
    b.sirene(TL['breche'], 1.2); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "IL SAIT QUE\nTU ES LÀ…", "en": "IT KNOWS\nYOU'RE HERE…"}
MINI = {"fr": "IL SAIT QUE TU ES LÀ…", "en": "IT KNOWS YOU'RE HERE…"}

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour11-scp132-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : la main contre le verre, sans HUD ni jauge
            c.save(); zoom(c, 1.1, 540, 1010); mars_mur(c, t); c.restore()
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-132", TX['surnom'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=500)); sys.exit()
    inst = [TL['arret'] + 0.9, TL['desert'] + 1.0, TL['betes'] + 1.2, TL['bureau'] + .9, TL['tombe'] + .45, TL['tempete'] + .5, V['l5'] + D['l5']*.9,
            TL['quai'] + 1.3, TL['etiq'] + 1.0, TL['touche'] + .2, TL['agrandit'] + .5, TL['agrandit'] + 1.5, TL['rouge'] + .5, TL['titre'] - .3, TL['titre'] + .5,
            TL['traces'] + .6, V['m6'] + .8, T_ACCROCHE, TL['recul'] + .6, TL['cafe'] + .3, TL['vol'] + .6, TL['rien'] + .4, TL['trace'] + .6, TL['marche'] + 1.2,
            TL['breche'] + .5, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

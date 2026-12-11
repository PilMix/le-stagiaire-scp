"""Jour 12 : SCP-035 « Le Masque possessif » / « The Possessive Mask » — PREMIER episode au style v2 (CLAUDE.md, 11/12/2026).
Bilingue (SCP_LANGUE=fr|en), >= 61 s (cible 65-75 s). SCP demande en commentaire (YouTube FR, @Daw-n3z, 10/12) ; a egalite
avec SCP-060/007/014/003 (1 demande chacun, le meme jour), departage par la liste de depart de la charte (035 y figure).
Lecons appliquees (etat/lecons.md) : accroche = menace directe au tutoiement (« IL VEUT TON VISAGE… ») sur l'image du SCP
lui-meme ; le SCP montre tres tot (revelation avant ~4,5 s, masque en gros plan avant 20 s) ; >= 61 s.
Structure v2 : roulette v2 -> coupure noire « TU TE REVEILLES » -> faux calme (poste de garde, hud_jeu « JOUR 12 ») -> la
vitrine (classe Keter) -> vue subjective a la lampe + un son (ton prenom) -> gros plan : le masque pleure, ce qu'il touche fond
-> la regle dans le decor (affiche) -> des mots dans ta tete (texte seulement : une seule voix) -> la vitre fond (etiquette
« a changer hier ») -> ta main se leve, compte a rebours « trois… deux… » -> noir -> vitrine vide (alarme) -> contre-jour :
le masque (devenu tragedie) sur le visage du gardien d'avant + jauge -> porte qui s'ouvre sur du noir « A TON TOUR. » ->
choix « ET TOI ? » (le mettre 1 seconde OU courir) -> ecran de fin -> boucle.
Decors differents des Jours 10-11 (ni bureau, ni quai, ni etabli, ni etagere, ni carrelage). Rien de gore : liquide noir
sur porcelaine, metal et verre qui fondent ; le porteur n'est qu'une silhouette.
Usage : SCP_LANGUE=fr python3 jour12_scp035.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json, random
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from style_v2 import *
import stagiaire_v2 as S2
from scp import v2 as SV2
from scp import scp035

LG = langue_env(); choisir_langue(LG)
import assets as _assets; _assets.LANGUE = LG
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 12
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE MASQUE POSSESSIF", ligne1="UN SCP T'A CHOISI.", ligne2="VOYONS LEQUEL…", aile="AILE 35", cam="CAM-35",
            regle=["NE JAMAIS", "LE PORTER.", "MÊME 1 SECONDE."], mots=["TU AS L'AIR FATIGUÉ…", "METS-MOI.", "JUSTE UNE SECONDE."],
            etiq=["VITRE À CHANGER LE :", "10/12"], tour="À TON TOUR.", toi="ET TOI ?", choixA="LE METTRE/1 SECONDE", choixB="COURIR"),
 'en': dict(surnom="THE POSSESSIVE MASK", ligne1="AN SCP PICKED YOU.", ligne2="LET'S SEE WHICH…", aile="WING 35", cam="CAM-35",
            regle=["NEVER", "WEAR IT.", "NOT EVEN 1 SEC."], mots=["YOU LOOK TIRED…", "PUT ME ON.", "JUST ONE SECOND."],
            etiq=["REPLACE GLASS BY:", "12/10"], tour="YOUR TURN.", toi="AND YOU?", choixA="WEAR IT/1 SECOND", choixB="RUN"),
}[LG]
# instants a l'interieur des repliques (part de la duree)
REP = {'fr': dict(classe=.62, prenom=.62, fond=.86, jamais=.55, hier=.78, deux=.5),
       'en': dict(classe=.60, prenom=.62, fond=.86, jamais=.60, hier=.80, deux=.5)}[LG]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
def rep(k, cle): return V[k] + D[k]*REP[cle]
e = dire('l1', 0.1); TL['presque'] = e - 0.25
e = dire('p1', TL['presque'] + 0.55); TL['arret'] = max(TL['presque'] + 1.1, e + 0.1)     # silence sur le cafe ; revelation vers 4,5 s (v2)
e = dire('l2', TL['arret'] + 0.3)
TL['noir'] = e + 0.45; e = dire('n1', TL['noir'] + 0.2)                                     # coupure noire
TL['poste'] = e + 0.15; e = dire('n2', TL['poste'] + 0.45)                                  # faux calme
TL['vitre'] = e + 0.3; e = dire('n3', TL['vitre'] + 0.25); TL['classe'] = rep('n3', 'classe')
TL['lampe'] = e + 0.35; e = dire('n4', TL['lampe'] + 0.3); TL['prenom'] = rep('n4', 'prenom')   # COUP
TL['pleure'] = e + 0.4; e = dire('n5', TL['pleure'] + 0.2); TL['fond'] = rep('n5', 'fond')      # COUP
TL['regle'] = e + 0.55; e = dire('n6', TL['regle'] + 0.2); TL['jamais'] = rep('n6', 'jamais')
e = dire('n7', e + 0.2)
TL['tete'] = e + 0.4; e = dire('n8', TL['tete'] + 0.2)
TL['mots'] = [e + 0.15 + i*1.0 for i in range(3)]                                           # COUP sur « METS-MOI »
TL['fondre'] = TL['mots'][2] + 1.3; e = dire('n9', TL['fondre'] + 0.2); TL['hier'] = rep('n9', 'hier')
TL['main'] = e + 0.35; e = dire('n10', TL['main'] + 0.2)
e = dire('n11', e + 0.2); TL['deux'] = rep('n11', 'deux')
TL['noir2'] = e + 0.25; TL['vide'] = TL['noir2'] + 0.3; e = dire('n12', TL['vide'] + 0.15)   # COUP
TL['pic'] = e + 0.3; e = dire('n13', TL['pic'] + 0.55)                                       # COUP
T_ACCROCHE = TL['pic'] + 0.3                                                                   # contre-jour, sans sous-titre
TL['porte'] = e + 0.4; TL['tour'] = TL['porte'] + 1.0
TL['choix'] = TL['porte'] + 2.4; e = dire('n14', TL['choix'] + 0.35)
TL['fin'] = e + 1.1
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6

C = Coups([(TL['arret'], 0.6), (TL['prenom'], 0.6), (TL['fond'], 0.5), (TL['mots'][1], 0.6), (TL['hier'], 0.5),
           (TL['vide'], 0.8), (TL['pic'], 1.0), (TL['tour'], 0.7)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RouletteV2("SCP-035", TX['surnom'], "KETER", lambda c, cx, fy: scp035.dessiner(c, cx, fy, .82, 0.0, 'comedie', .3),
                      JOUR, t_arret=TL['arret'], t_presque=TL['presque'],
                      ligne=lambda t: TX['ligne1'] if t < TL['presque']*0.5 else TX['ligne2'])
NUM = [("trente-cinq", "SCP-035"), ("thirty-five", "SCP-035")]
st = SousTitresV2(surligner={"PRESQUE", "ALMOST", "RÉVEILLES", "WAKE", "GARDIEN", "GUARD", "MASQUE", "MASK", "KETER", "SOURIT", "SMILING",
                             "LAMPE", "FLASHLIGHT", "PRÉNOM", "NAME", "PLEURE", "CRYING", "NOIR", "BLACK", "FOND", "MELTS",
                             "JAMAIS", "NEVER", "SECONDE", "SECOND", "TÊTE", "HEAD", "FONDRE", "MELTING", "HIER", "YESTERDAY",
                             "SEULE", "OWN", "TROIS", "THREE", "DEUX", "TWO", "VIDE", "EMPTY", "VISAGE", "FACE", "COURS", "RUN",
                             "COMMENTAIRE", "COMMENTS", "SCP"})
_SP = {k: v for k, v in SPECS.items() if k != 'blocs'}
if 'p1' not in _SP: _SP['p1'] = {"texte": [LG == 'fr' and "Ah non... presque..." or "Oh no... almost..."]}
sous_titres_auto(st, _SP, VOIX, V, NUM, sauf=('l2',))

def etiquette(c, t, t0, s, x, y, taille, fond, coul, rot=-0.05, fnt='Archivo Black'):
    """Bandeau qui « saute » a l'ecran a l'instant t0."""
    if t < t0: return
    a = eback(seg(t, t0, t0 + 0.3)); font(c, fnt, taille); w = c.text_extents(s).width
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(a, .01), max(a, .01))
    c.set_source_rgba(0, 0, 0, .35); rrect(c, -w/2 - 34, -taille*.82, w + 80, taille*1.35, 16); c.fill()
    c.set_source_rgba(*fond); rrect(c, -w/2 - 40, -taille*.9, w + 80, taille*1.35, 16); c.fill()
    text(c, s, 0, taille*.1, taille, coul, fnt=fnt); c.restore()

def pop(c, t, t0, x, y):
    """Echelle « qui saute » autour de (x, y) ; renvoie False avant t0."""
    if t < t0: return False
    a = max(eback(seg(t, t0, t0 + 0.3)), .01); c.translate(x, y); c.scale(a, a); c.translate(-x, -y); return True

# ---------------------------------------------------------------- decors
def salle(c, f=1.0):
    """Cellule de confinement : murs plaques de plomb rivetees, sol sombre, cone de lumiere sur la vitrine."""
    c.set_source_rgba(*col(hexc('171c25'), k=f)); c.paint()
    for x in range(0, 1081, 216):
        c.set_source_rgba(*col(hexc('0f131a'), k=f)); c.rectangle(x - 4, 0, 8, 1380); c.fill()
        c.set_source_rgba(*col(hexc('3a4352'), k=f))
        for y in range(90, 1380, 160): c.arc(x + 18, y, 7, 0, 2*math.pi); c.fill(); c.arc(x - 18, y, 7, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*col(hexc('0c0f14'), k=f)); c.rectangle(0, 1380, 1080, 540); c.fill()
    hazard(c, 0, 1370, 1080, 24)
    g = cairo.LinearGradient(0, 0, 0, 1500)
    g.add_color_stop_rgba(0, 1, .97, .88, .22*f); g.add_color_stop_rgba(1, 1, .97, .88, .04*f)
    c.move_to(470, 0); c.line_to(610, 0); c.line_to(860, 1480); c.line_to(220, 1480); c.close_path(); c.set_source(g); c.fill()
    c.set_source_rgba(1, .97, .88, .9*f); c.rectangle(470, 0, 140, 14); c.fill()

def plaque(c, y=300):
    c.set_source_rgba(.04, .04, .05, 1); rrect(c, 360, y - 52, 360, 80, 10); c.fill()
    text(c, "SCP-035", 540, y + 6, 54, RED, fnt='DejaVu Sans Mono', bold=True)

def mots_masque(c, t, s, x, y, taille, coul, t0, a=1.0):
    """Les « mots dans ta tete » : police a empattements, qui tremble un peu, halo froid."""
    if t < t0: return
    u = eout(seg(t, t0, t0 + .25)); sc = 1.3 - .3*u
    c.save(); c.translate(x + math.sin(t*37)*3, y + math.cos(t*31)*3); c.scale(sc, sc)
    for d, al in ((10, .10), (5, .18)):
        c.set_source_rgba(.8, .85, 1, al*u*a); font(c, 'DejaVu Serif', taille, True); w = c.text_extents(s).width
        rrect(c, -w/2 - d*3, -taille - d, w + d*6, taille*1.45 + d*2, 30); c.fill()
    text(c, s, 0, 0, taille, col(coul, a=u*a), fnt='DejaVu Serif', bold=True, stroke=8)
    c.restore()

# ---------------------------------------------------------------- scenes
def scene_noir(c, t):
    coupure_noir(c, t)

def scene_poste(c, t):
    """Faux calme : poste de garde, ecran de surveillance, cafe fumant ; les paupieres s'ouvrent."""
    c.set_source_rgba(*hexc('1b2230')); c.paint()
    g = cairo.RadialGradient(300, 700, 30, 300, 800, 900); g.add_color_stop_rgba(0, 1, .85, .55, .30); g.add_color_stop_rgba(1, 1, .85, .55, 0); c.set_source(g); c.paint()
    c.set_source_rgba(*hexc('141a25')); c.rectangle(620, 260, 360, 300); c.fill()                       # fenetre de nuit
    c.set_source_rgba(.8, .85, 1, .7)
    for (x, y) in ((680, 320), (900, 350), (760, 470), (950, 300)): c.arc(x, y, 3, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('2e3747')); c.set_line_width(14); c.rectangle(620, 260, 360, 300); c.stroke(); c.move_to(800, 260); c.line_to(800, 560); c.stroke()
    S2.dessiner(c, 760, 1640, .95, 'neutre', 'neutre', regard=(-.6, .1), t=t)
    # bureau
    c.set_source_rgba(*hexc('4b3a2c')); c.rectangle(0, 1180, 1080, 40); c.fill(); c.set_source_rgba(*hexc('33271e')); c.rectangle(0, 1220, 1080, 700); c.fill()
    # ecran de surveillance : la vitrine en vert
    def ecr(c, sh, a): rrect(c, 70, 760, 480, 400, 20); fillc(c, sh, hexc('2a2f37'), a); c.fill()
    shadowed(c, ecr)
    c.save(); c.rectangle(100, 790, 420, 320); c.clip()
    c.set_source_rgba(.02, .08, .04, 1); c.paint()
    scp035.dessiner(c, 310, 1130, .36, t, 'comedie', .2)
    c.set_source_rgba(.2, 1, .4, .22); c.paint()
    for y in range(790, 1110, 6): c.set_source_rgba(0, 0, 0, .25); c.rectangle(100, y, 420, 2); c.fill()
    c.restore()
    text(c, TX['cam'], 150, 830, 26, hexc('7dffa0'), fnt='DejaVu Sans Mono', align='l', bold=True)
    if int(t*2) % 2 == 0: c.set_source_rgba(*RED); c.arc(490, 820, 9, 0, 2*math.pi); c.fill()
    # paupieres qui s'ouvrent
    u = eout(seg(t, TL['poste'], TL['poste'] + .7))
    if u < 1:
        h = 980*(1 - u)
        c.set_source_rgba(0, 0, 0, 1)
        c.move_to(-50, 0); c.line_to(1130, 0); c.line_to(1130, h); c.curve_to(700, h + 120*(1 - u), 380, h + 120*(1 - u), -50, h); c.close_path(); c.fill()
        c.move_to(-50, 1920); c.line_to(1130, 1920); c.line_to(1130, 1920 - h); c.curve_to(700, 1920 - h - 120*(1 - u), 380, 1920 - h - 120*(1 - u), -50, 1920 - h); c.close_path(); c.fill()

def scene_vitre(c, t, f=1.0, zoom_=True):
    c.save()
    if zoom_: zoom(c, 1 + .08*seg(t, TL['vitre'], TL['lampe']), 540, 900)
    salle(c, f); scp035.dessiner(c, 540, 1480, 1.15, t, 'comedie', .15)
    plaque(c, 300)
    c.restore()
    etiquette(c, t, TL['classe'], T("classe") + T("KETER"), 540, 420, 52, RED, BLANC, -.04)

def scene_lampe(c, t):
    """Vue subjective : le noir, ta lampe qui gresille, la vitrine dans le faisceau ; « quelqu'un dit ton prenom »."""
    fl = flicker(t, .22, .25, graine=35)
    if TL['prenom'] <= t < TL['prenom'] + .25: fl = 0.0
    c.push_group(); salle(c, .8); scp035.dessiner(c, 540, 1480, 1.15, t, 'comedie', .25); plaque(c, 300); sc = c.pop_group()
    c.set_source_rgba(0, 0, 0, 1); c.paint()
    g = cairo.RadialGradient(540, 760, 60, 540, 760, 520); g.add_color_stop_rgba(0, 0, 0, 0, fl); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(sc); c.mask(g)
    c.set_source_rgba(0, 0, 0, .12*(1 - fl)); c.paint()
    if fl > 0: vue_lampe(c, t, cible=(540, 760))
    else:
        c.push_group(); vue_lampe(c, t, cible=(540, 760)); p = c.pop_group(); c.set_source(p); c.paint_with_alpha(.35)
    if t >= TL['prenom'] + .25:   # le masque s'est tourne vers toi : ses yeux brillent un instant
        a = clamp(1 - (t - TL['prenom'] - .25)/1.2)
        SV2.yeux_noir(c, 540, 1480 - 680*1.15 - 36, 1.0, (1, .95, .9), a*.8, ecart=56)

def scene_pleure(c, t):
    """Gros plan : le masque pleure un liquide noir ; la camera descend sur la plaque d'acier qui fond."""
    up = eout(seg(t, TL['fond'] - .5, TL['fond'] + .05)); dy = -900*up
    c.set_source_rgba(*hexc('10141b')); c.paint()
    g = cairo.RadialGradient(540, 700, 60, 540, 800, 900); g.add_color_stop_rgba(0, 1, .97, .9, .18); g.add_color_stop_rgba(1, 1, .97, .9, 0); c.set_source(g); c.paint()
    c.save(); c.translate(0, dy)
    co = .25 + .6*seg(t, TL['pleure'], TL['fond'] - .4)
    masque_y = 780
    c.set_source_rgba(.12, .12, .14, 1); c.rectangle(526, masque_y + 330, 28, 900); c.fill()        # tige
    scp035.masque(c, 540, masque_y, 2.0, t, 'comedie', co)
    # la plaque d'acier sous le masque (au fond de la vitrine)
    py = masque_y + 900; m = seg(t, TL['fond'], TL['fond'] + 1.4)
    c.set_source_rgba(.03, .025, .03, 1); c.save(); c.translate(540, py + 80); c.scale(1, .22); c.arc(0, 0, 60 + 300*m, 0, 2*math.pi); c.restore(); c.fill()
    c.save(); c.translate(540, py)
    c.move_to(-260, -70); c.curve_to(-120, -70 + 40*m, 120, -70 + 40*m, 260, -70)
    c.line_to(260, 70); c.curve_to(120, 70 + 70*m, -120, 70 + 70*m, -260, 70); c.close_path()
    g = cairo.LinearGradient(0, -70, 0, 70); g.add_color_stop_rgba(0, .55, .58, .63, 1); g.add_color_stop_rgba(1, .3, .32, .36, 1); c.set_source(g); c.fill()
    text(c, "SCP-035", 0, 22 + 20*m, 64, hexc('22252b'), fnt='DejaVu Sans Mono', bold=True)
    if m > 0:
        c.set_source_rgba(.03, .025, .03, 1)
        c.save(); c.scale(1, .55); c.arc(0, -20, 30 + 150*m, 0, 2*math.pi); c.restore(); c.fill()
        for k, x in enumerate((-60, 10, 70)):
            if 30 + 150*m > abs(x) + 20: c.rectangle(x - 9, 20, 18, 40 + 140*m*(1 + k % 2)); c.fill()
    c.restore()
    # la goutte qui tombe du menton jusqu'a la plaque
    u = seg(t, TL['fond'] - .5, TL['fond'])
    if 0 < u < 1: scp035.goutte(c, 540, masque_y + 360 + (py - 70 - masque_y - 360)*u*u, 1.6)
    c.restore()
    c.set_source_rgba(1, 1, 1, .07); c.set_line_width(60)                                            # reflets sur la vitre
    for x in (150, 300): c.move_to(x, 0); c.line_to(x - 400, 1920); c.stroke()

def scene_regle(c, t):
    """La regle dans le decor : une affiche collee pres de la porte ; le stagiaire la lit (cafe en main)."""
    c.set_source_rgba(*hexc('1d232e')); c.paint()
    for x in range(0, 1081, 270): c.set_source_rgba(*hexc('141920')); c.rectangle(x - 4, 0, 8, 1500); c.fill()
    c.set_source_rgba(*hexc('10141a')); c.rectangle(0, 1500, 1080, 420); c.fill(); hazard(c, 0, 1490, 1080, 20)
    g = cairo.RadialGradient(320, 650, 40, 320, 700, 700); g.add_color_stop_rgba(0, 1, .95, .8, .28); g.add_color_stop_rgba(1, 1, .95, .8, 0); c.set_source(g); c.paint()
    lg = [TX['regle'][0] if t >= TL['regle'] + .2 else "", TX['regle'][1] if t >= TL['jamais'] else "", TX['regle'][2] if t >= V['n7'] + .3 else ""]
    c.save(); c.translate(320, 720); c.scale(1.45, 1.45); affiche_regle(c, 0, 0, lg); c.restore()
    S2.dessiner(c, 790, 1640, .95, 'regarde', 'nerveux', regard=(-1, -.4), t=t)

def scene_tete(c, t):
    """Des mots apparaissent dans ta tete (le masque ne parle que par du texte). Gros plan du stagiaire."""
    g = cairo.RadialGradient(540, 700, 60, 540, 900, 1100); g.add_color_stop_rgba(0, .22, .12, .30, 1); g.add_color_stop_rgba(1, .04, .03, .07, 1); c.set_source(g); c.paint()
    c.push_group(); scp035.masque(c, 540, 560, 2.6, t, 'comedie', .5); c.pop_group_to_source(); c.paint_with_alpha(.10 + .06*math.sin(t*3))
    S2.dessiner(c, 540, 2100, 1.6, 'fige', 'peur', regard=(.5, -.7), t=t, sueur=True, tremble=.35)
    for i, (y, coul) in enumerate(((330, BLANC), (480, RED), (630, BLANC))):
        mots_masque(c, t, TX['mots'][i], 540, y, 66 if i != 1 else 96, coul, TL['mots'][i])

def scene_fondre(c, t):
    """La vitre fond ; l'etiquette : elle devait etre changee hier."""
    salle(c, .7)
    scp035.dessiner(c, 540, 1900, 1.9, t, 'comedie', .6 + .3*seg(t, TL['fondre'], TL['main']), fonte=.15 + .85*seg(t, TL['fondre'], TL['main']))
    if c.save() or pop(c, t, TL['hier'], 540, 1130):
        c.translate(540, 1130); c.rotate(.05)
        c.set_source_rgba(0, 0, 0, .4); rrect(c, -250, -90, 510, 200, 12); c.fill()
        c.set_source_rgba(*hexc('f6f3ea')); rrect(c, -256, -98, 510, 200, 12); c.fill()
        text(c, TX['etiq'][0], 0, -38, 36, INK, fnt='DejaVu Sans Mono', bold=True)
        text(c, TX['etiq'][1], 0, 70, 100, RED, fnt='Anton')
    c.restore()

def scene_main(c, t):
    """Ta main se leve toute seule vers la vitrine ; compte a rebours."""
    salle(c, .55)
    rouge(c, t, .25*seg(t, TL['main'], TL['noir2']))
    scp035.dessiner(c, 790, 1560, .75, t, 'comedie', .9, fonte=1.0)
    S2.dessiner(c, 330, 1640, .95, 'pointe', 'terreur', regard=(1, -.2), t=t, sueur=True, tremble=.5)
    if t >= V['n11']: compte_rebours(c, t, V['n11'], 3, TL['deux'] - V['n11'])

def scene_vide(c, t):
    """Les lumieres s'eteignent : alarme rouge, la vitrine percee, vide."""
    salle(c, .35)
    scp035.dessiner(c, 540, 1480, 1.15, t, 'comedie', 0, fonte=1.0, vide=True, flaque=.4 + .6*seg(t, TL['vide'], TL['pic']))
    plaque(c, 300)
    rouge(c, t, 1.0)

def _porteur(c, t):
    scp035.porteur(c, 540, 1150, .9, t)

def scene_pic(c, t, jauge=True):
    """Contre-jour : le gardien d'avant dans l'encadrement, le masque (devenu tragedie) sur son visage."""
    c.save(); zoom(c, 1 + .12*seg(t, TL['pic'], TL['porte']), 540, 420)
    contre_jour(c, t, _porteur, x=350, y=200, w=380, h=950)
    hx, hy = 540 + 8*.9, 1150 - 862*.9
    scp035.masque(c, hx, hy, .40, t, 'tragedie', .7, lueur=.8)
    c.restore()
    if jauge: jauge_v2(c, 40 - 37*eout(seg(t, TL['pic'], TL['pic'] + 1.3)))

def scene_porte(c, t):
    porte_suspens(c, t, "SCP-035", ouverture=eout(seg(t, TL['porte'], TL['porte'] + 1.1)))
    mots_masque(c, t, TX['tour'], 540, 920, 110, BLANC, TL['tour'])

def scene_choix(c, t):
    c.set_source_rgba(*hexc('0d0f14')); c.paint()
    c.push_group(); scp035.masque(c, 540, 1080, 1.5, t, 'comedie', .6); c.pop_group_to_source(); c.paint_with_alpha(.45)
    c.save()
    if pop(c, t, TL['choix'], 540, 390): text(c, TX['toi'], 540, 400, 140, YEL, stroke=14)
    c.restore()
    c.save()
    if pop(c, t, TL['choix'] + .3, 540, 620): choix(c, TX['choixA'], TX['choixB'])
    c.restore()

def scene(c, t):
    if t < TL['noir']: roulette.dessiner(c, t)
    elif t < TL['poste']: scene_noir(c, t)
    elif t < TL['vitre']: scene_poste(c, t)
    elif t < TL['lampe']: scene_vitre(c, t)
    elif t < TL['pleure']: scene_lampe(c, t)
    elif t < TL['regle']: scene_pleure(c, t)
    elif t < TL['tete']: scene_regle(c, t)
    elif t < TL['fondre']: scene_tete(c, t)
    elif t < TL['main']: scene_fondre(c, t)
    elif t < TL['noir2']: scene_main(c, t)
    elif t < TL['vide']: coupure_noir(c, t)
    elif t < TL['pic']: scene_vide(c, t)
    elif t < TL['porte']: scene_pic(c, t)
    elif t < TL['choix']: scene_porte(c, t)
    elif t < TL['fin']: scene_choix(c, t)
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

ETAPES = [(TL['poste'], 1), (TL['vitre'], 2), (TL['lampe'], 3), (TL['regle'], 4), (TL['fondre'], 5)]
def hud(c, t):
    n = 1
    for a, k in ETAPES:
        if t >= a: n = k
    heure = None if t >= V['n11'] else f"03:{11 + int((t - TL['poste'])/3):02d}"
    hud_jeu(c, f"{TX['aile']} · {n}/5", heure)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['poste'] + .7 <= t < TL['noir2']: hud(c, t)
    C.flash(c, t); st.dessiner(c, t)

# ---------------------------------------------------------------- son (sons purs uniquement)
def accord(b, at, duree, g=0.3, fonds=(220.0, 277.2, 329.6, 440.0)):
    L_ = int(duree*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/(duree*0.4))*np.minimum(1, (duree - k)/(duree*0.4))
    b._add(b.sfx, sum(np.sin(2*np.pi*f*k)*(0.5 if i == 0 else 0.3) for i, f in enumerate(fonds))*env, at, g)

def appel(b, at, g=0.35):
    """« Quelqu'un dit ton prenom » : deux notes descendantes, avec vibrato (sinus purs)."""
    for i, (f0, d) in enumerate(((622.3, .32), (466.2, .5))):
        L_ = int(d*SR); k = np.arange(L_)/SR; f = f0*(1 + .012*np.sin(2*np.pi*6*k))
        env = np.minimum(1, k/.04)*np.minimum(1, (d - k)/.12)
        b._add(b.sfx, (np.sin(2*np.pi*np.cumsum(f)/SR) + .3*np.sin(4*np.pi*np.cumsum(f)/SR))*env, at + i*.34, g)

def goutte_son(b, at, g=0.35):
    L_ = int(.12*SR); k = np.arange(L_)/SR; f = 1500 - 900*k/.12
    b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k/.04), at, g)

def fonte_son(b, at, duree=1.2, g=0.35):
    """Ce qui fond : glissando grave qui descend, tremolo lent."""
    L_ = int(duree*SR); k = np.arange(L_)/SR; f = 190 - 90*k/duree
    env = np.minimum(1, k/.05)*np.minimum(1, (duree - k)/.3)*(0.7 + 0.3*np.sin(2*np.pi*5*k))
    b._add(b.sfx, (np.sin(2*np.pi*np.cumsum(f)/SR) + .4*np.sin(2*np.pi*np.cumsum(f*1.5)/SR))*env, at, g)

def murmure(b, at, duree=0.8, g=0.3):
    """Les mots dans la tete : grappe de sinus graves, tremolo."""
    L_ = int(duree*SR); k = np.arange(L_)/SR; env = np.minimum(1, k/.06)*np.minimum(1, (duree - k)/.25)*(0.6 + 0.4*np.sin(2*np.pi*9*k))
    b._add(b.sfx, sum(np.sin(2*np.pi*f*k)*a for f, a in ((174.6, .5), (185.0, .4), (277.2, .3), (369.9, .15)))*env, at, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    accord(b, TL['arret'] + .1, 2.0, .18, (110.0, 155.6, 220.0))
    b.battement(TL['noir'], n=2, ecart=.55, g=.6)
    b.musique(debut=TL['poste'], fin=TL['noir2'])
    b.carillon(TL['poste'] + .7, .2)
    b.tampon(TL['classe'], .5); accord(b, TL['classe'], 1.6, .15, (110.0, 164.8, 233.1))
    for k in range(3): b.tics([TL['lampe'] + .3 + k*.9 + j*.05 for j in range(3)], .12)          # lampe qui gresille
    appel(b, TL['prenom'] - .05, .4); stinger(b, TL['prenom'] + .25, .5)
    for k in range(4): goutte_son(b, TL['pleure'] + .4 + k*.6, .3)
    montee(b, TL['fond'] - .5, .5, .25); goutte_son(b, TL['fond'], .5); fonte_son(b, TL['fond'] + .05, 1.4, .4)
    b.tampon(TL['regle'] + .2, .5); b.tampon(TL['jamais'], .7); b.tampon(V['n7'] + .3, .6)
    for i, a in enumerate(TL['mots']): murmure(b, a, .8, .35 if i != 1 else .5)
    stinger(b, TL['mots'][1], .5)
    b.grincement(TL['fondre'] + .3, 1.2, .3); fonte_son(b, TL['fondre'] + .2, 2.0, .25); b.tampon(TL['hier'], .6)
    b.battement(TL['main'], n=max(2, int((TL['noir2'] - TL['main'])/.42)), ecart=.42, g=.7)
    tictac(b, V['n11'], TL['noir2'], .25, .35); montee(b, V['n11'], TL['noir2'] - V['n11'], .3)
    b.boum(TL['vide'], .8); b.sirene(TL['vide'] + .1, 1.0, .45)
    stinger(b, TL['pic'], 1.0); b.sirene(TL['pic'] + .2, 1.0, .35); b.battement(TL['pic'] + .8, n=3, ecart=.5, g=.6)
    b.grincement(TL['porte'], 1.1, .45); murmure(b, TL['tour'], 1.0, .4); stinger(b, TL['tour'], .6)
    b.boum(TL['choix'], .6); accord(b, TL['choix'] + .3, 2.2, .14, (110.0, 130.8, 164.8))
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "IL VEUT\nTON VISAGE…", "en": "IT WANTS\nYOUR FACE…"}
MINI = {"fr": "IL VEUT TON VISAGE…", "en": "IT WANTS YOUR FACE…"}

if __name__ == "__main__":
    print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in TL.items()},
          "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour12-scp035-{LG}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : le gardien masque en contre-jour, sans jauge ni HUD
            c.save(); zoom(c, 1.25, 540, 740); c.translate(0, 360); scene_pic(c, t, jauge=False); c.restore()
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-035", TX['surnom'], f"{OUT}/mini-{LG}.png", accroche=MINI[LG], y_accroche=1330)); sys.exit()
    inst = [TL['presque'] - .5, TL['arret'] + 0.9, TL['noir'] + .4, TL['poste'] + .35, TL['poste'] + 1.5, TL['classe'] + .5, TL['lampe'] + .8,
            TL['prenom'] + .5, TL['pleure'] + 1.0, TL['fond'] + .8, TL['jamais'] + .4, V['n7'] + .8, TL['mots'][2] + .5, TL['hier'] + .5,
            TL['main'] + .8, TL['deux'] + .2, TL['vide'] + .6, T_ACCROCHE, TL['pic'] + 1.6, TL['tour'] + .5, TL['choix'] + 1.2, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

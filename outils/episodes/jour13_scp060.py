"""Jour 13 : SCP-060 « Le Squelette en feu » / « The Burning Skeleton » — style v2 (CLAUDE.md, 11/12/2026).
Bilingue (SCP_LANGUE=fr|en), >= 61 s (cible 65-75 s). SCP demande en commentaire (YouTube FR, @Daw-n3z, 10/12) ; a egalite
avec SCP-007/014/003 (1 demande chacun, le meme jour) : 060 est le seul Keter, avec la regle la plus claire et la plus
debattable (« aucune flamme ») — et Daw-n3z est le votant le plus fidele (002, 106, 035 deja faits).
Lecons appliquees (etat/lecons.md) : accroche = menace directe au tutoiement (« UNE ETINCELLE / ET IL TE TROUVE… ») sur
l'image du SCP lui-meme ; revelation avant ~4,5 s ; le squelette montre tot (~25 s) ; >= 61 s.
Structure v2 : roulette v2 -> coupure noire « TU TE REVEILLES » -> faux calme (serre de nuit, hud_jeu) -> 17 chenes sous verre
(Keter) -> arrosage (gros plan) -> vue a la lampe : branche brulee + craquement -> la regle sur la vitre (affiche + panneau
5 km) -> une brindille brulee : il revient (photo d'archive, plus grand qu'une porte) -> sa vitesse -> le courant saute ->
dans ta poche, un briquet -> derriere toi ca craque, « trois… deux… » -> noir -> contre-jour : le squelette dans la porte
+ jauge -> le gag de l'arrosoir (500 L / 10 L) -> porte sur le noir : « CLIC. » -> choix « ET TOI ? » -> fin -> boucle.
Decors differents des Jours 11-12 (ni vitrine, ni poste de garde, ni cellule plombee) : serre vitree, terre, arrosoir.
Rien de gore : des os propres et du feu blanc.
Usage : SCP_LANGUE=fr python3 jour13_scp060.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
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
from scp import scp060

LG = langue_env(); choisir_langue(LG)
import assets as _assets; _assets.LANGUE = LG
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 13
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE SQUELETTE EN FEU", ligne1="QUELQUE CHOSE BRÛLE.", ligne2="VOYONS QUOI…", lieu="SERRE 60",
            regle=["AUCUNE", "FLAMME.", "PAS DE BRIQUET."], zone=["ZONE SANS FEU", "5 KM"], nuit="2× PAR NUIT",
            archive="ARCHIVE · INCIDENT 060-A", porte="PORTE", taille="2,30 M", gr="20 G", vitesse="80 KM/H",
            faut="IL FAUT : 500 L", clic="CLIC.", toi="ET TOI ?", choixA="ALLUMER/LE BRIQUET", choixB="RESTER/DANS LE NOIR"),
 'en': dict(surnom="THE BURNING SKELETON", ligne1="SOMETHING IS BURNING.", ligne2="LET'S SEE WHAT…", lieu="GREENHOUSE 60",
            regle=["NO", "FLAMES.", "NO LIGHTERS."], zone=["NO-FIRE ZONE", "3 MILES"], nuit="TWICE A NIGHT",
            archive="ARCHIVE · INCIDENT 060-A", porte="DOOR", taille="7.5 FT", gr="0.7 OZ", vitesse="50 MPH",
            faut="NEEDED: 500 L", clic="CLICK.", toi="AND YOU?", choixA="FLICK/THE LIGHTER", choixB="STAY IN/THE DARK"),
}[LG]
# instants a l'interieur des repliques (part de la duree)
REP = {'fr': dict(classe=.45, nuit=.62, brule=.75, jamais=.75, km=.72, revient=.72, porte=.42, saute=.5, briquet=.42, deux=.5, litres=.42, dix=.9),
       'en': dict(classe=.70, nuit=.66, brule=.78, jamais=.72, km=.75, revient=.7, porte=.45, saute=.5, briquet=.45, deux=.5, litres=.45, dix=.9)}[LG]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
def rep(k, cle): return V[k] + D[k]*REP[cle]
e = dire('l1', 0.1); TL['presque'] = e - 0.25
e = dire('p1', TL['presque'] + 0.55); TL['arret'] = max(TL['presque'] + 1.1, e + 0.1)     # silence sur le cafe ; revelation vers 4,5 s (v2)
e = dire('l2', TL['arret'] + 0.3)
TL['noir'] = e + 0.45; e = dire('n1', TL['noir'] + 0.2)                                     # coupure noire
TL['serre'] = e + 0.15; e = dire('n2', TL['serre'] + 0.45)                                  # faux calme
TL['chenes'] = e + 0.3; e = dire('n3', TL['chenes'] + 0.2); TL['classe'] = rep('n3', 'classe')
TL['arrose'] = e + 0.3; e = dire('n4', TL['arrose'] + 0.2); TL['nuit'] = rep('n4', 'nuit')
TL['lampe'] = e + 0.35; e = dire('n5', TL['lampe'] + 0.3); TL['brule'] = rep('n5', 'brule')    # COUP (craquement)
TL['regle'] = e + 0.5; e = dire('n6', TL['regle'] + 0.2); TL['jamais'] = rep('n6', 'jamais')
e = dire('n7', e + 0.2); TL['km'] = rep('n7', 'km')
TL['brindille'] = e + 0.4; e = dire('n8', TL['brindille'] + 0.2); TL['revient'] = rep('n8', 'revient')   # COUP (flamme blanche)
TL['archive'] = e + 0.3; e = dire('n9', TL['archive'] + 0.25); TL['porte_'] = rep('n9', 'porte')
TL['vitesse'] = e + 0.25; e = dire('n10', TL['vitesse'] + 0.2)                               # COUP (passage)
TL['courant'] = e + 0.4; e = dire('n11', TL['courant'] + 0.2); TL['saute'] = rep('n11', 'saute')   # COUP (noir)
TL['briquet'] = e + 0.3; e = dire('n12', TL['briquet'] + 0.2); TL['poche'] = rep('n12', 'briquet')
TL['derriere'] = e + 0.35; e = dire('n13', TL['derriere'] + 0.2)
e = dire('n14', e + 0.25); TL['deux'] = rep('n14', 'deux')
TL['noir2'] = e + 0.25; TL['pic'] = TL['noir2'] + 0.35                                         # COUP
e = dire('n15', TL['pic'] + 0.55)
T_ACCROCHE = TL['pic'] + 0.3                                                                   # contre-jour, sans sous-titre
TL['gag'] = e + 0.3; e = dire('n16', TL['gag'] + 0.2); TL['litres'] = rep('n16', 'litres'); TL['dix'] = rep('n16', 'dix')
TL['porte'] = e + 0.4; TL['clic'] = TL['porte'] + 1.3
TL['choix'] = TL['porte'] + 2.5; e = dire('n17', TL['choix'] + 0.35)
TL['fin'] = e + 1.1
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6

C = Coups([(TL['arret'], 0.6), (TL['brule'], 0.5), (TL['revient'], 0.8), (TL['vitesse'] + .5, 0.6), (TL['saute'], 0.7),
           (TL['pic'], 1.0), (TL['dix'], 0.4), (TL['clic'], 0.7)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RouletteV2("SCP-060", TX['surnom'], "KETER", lambda c, cx, fy: scp060.dessiner(c, cx, fy, .72, 0.0),
                      JOUR, t_arret=TL['arret'], t_presque=TL['presque'],
                      ligne=lambda t: TX['ligne1'] if t < TL['presque']*0.5 else TX['ligne2'])
NUM = [("soixante", "SCP-060"), ("sixty", "SCP-060")]
st = SousTitresV2(surligner={"PRESQUE", "ALMOST", "RÉVEILLES", "WAKE", "JARDINIER", "GARDENER", "CHÊNES", "OAKS", "KETER",
                             "ARROSER", "WATER", "BRÛLÉE", "BURNT", "FLAMME", "FLAMES", "JAMAIS", "EVER", "BRIQUET", "LIGHTER",
                             "BRINDILLE", "TWIG", "REVIENT", "BACK", "SQUELETTE", "SKELETON", "PORTE", "DOOR", "BLANCHES", "WHITE",
                             "VOITURE", "CAR", "NOIR", "DARKNESS", "POCHE", "POCKET", "CRAQUE", "CRACKLES", "TROIS", "THREE",
                             "DEUX", "TWO", "LAMPE", "FLASHLIGHT", "LITRES", "LITERS", "DIX", "TEN", "COMMENTAIRE", "COMMENTS",
                             "DARK", "SCP"})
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
    if t < t0: return False
    a = max(eback(seg(t, t0, t0 + 0.3)), .01); c.translate(x, y); c.scale(a, a); c.translate(-x, -y); return True

def gros_texte(c, t, s, x, y, taille, coul, t0, a=1.0):
    """Texte « dans le noir » : leger tremblement, halo froid."""
    if t < t0: return
    u = eout(seg(t, t0, t0 + .25)); sc = 1.3 - .3*u
    c.save(); c.translate(x + math.sin(t*37)*3, y + math.cos(t*31)*3); c.scale(sc, sc)
    text(c, s, 0, 0, taille, col(coul, a=u*a), fnt='Archivo Black', stroke=10)
    c.restore()

# ---------------------------------------------------------------- decors
def serre(c, t, f=1.0, arbres=True, lune=1.0):
    """Serre vitree de nuit : armature, vitres bleutees, rayons de lune, plates-bandes de terre, rangee de chenes."""
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgba(0, .07*f, .11*f, .16*f, 1); g.add_color_stop_rgba(.7, .05*f, .08*f, .11*f, 1); g.add_color_stop_rgba(1, .03*f, .04*f, .05*f, 1)
    c.set_source(g); c.paint()
    c.set_source_rgba(.6, .75, .9, .05*f)                                    # vitres
    for x in range(0, 1081, 180):
        for y in range(120, 1200, 260): c.rectangle(x + 10, y + 10, 160, 240); c.fill()
    c.set_source_rgba(*col(hexc('2c3744'), k=f)); c.set_line_width(12)       # armature
    for x in range(0, 1081, 180): c.move_to(x, 0); c.line_to(x, 1250); c.stroke()
    for y in range(120, 1250, 260): c.move_to(0, y); c.line_to(1080, y); c.stroke()
    c.move_to(-40, 260); c.line_to(540, -80); c.line_to(1120, 260); c.stroke()
    if lune > 0:                                                            # rayons de lune
        c.set_source_rgba(.75, .85, 1, .07*f*lune)
        for x0 in (150, 520, 860):
            c.move_to(x0, 0); c.line_to(x0 + 130, 0); c.line_to(x0 - 150, 1300); c.line_to(x0 - 330, 1300); c.close_path(); c.fill()
    c.set_source_rgba(*col(hexc('1a140f'), k=f)); c.rectangle(0, 1240, 1080, 680); c.fill()      # terre
    c.set_source_rgba(*col(hexc('3b3f45'), k=f)); c.rectangle(0, 1240, 1080, 22); c.fill()       # bordure beton
    c.set_source_rgba(*col(hexc('596270'), k=f)); c.set_line_width(8); c.move_to(0, 160); c.line_to(1080, 160); c.stroke()   # tuyau d'arrosage
    if arbres:
        for (x, s_) in ((120, .5), (400, .55), (690, .5), (960, .55)): scp060.chene(c, x, 1250, s_, t, nuit=.7*f)

def paupieres(c, t, t0):
    u = eout(seg(t, t0, t0 + .7))
    if u >= 1: return
    h = 980*(1 - u); c.set_source_rgba(0, 0, 0, 1)
    c.move_to(-50, 0); c.line_to(1130, 0); c.line_to(1130, h); c.curve_to(700, h + 120*(1 - u), 380, h + 120*(1 - u), -50, h); c.close_path(); c.fill()
    c.move_to(-50, 1920); c.line_to(1130, 1920); c.line_to(1130, 1920 - h); c.curve_to(700, 1920 - h - 120*(1 - u), 380, 1920 - h - 120*(1 - u), -50, 1920 - h); c.close_path(); c.fill()

def main_briquet(c, t, x, y, s=1.0, ouvert=False, flamme=0.0):
    """TA main (manche de blouse) qui tient le briquet."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*COAT); c.save(); c.rotate(-.35); rrect(c, 30, 150, 300, 700, 70); c.restore(); c.fill()
    c.set_source_rgba(*SKIN); rrect(c, -120, 40, 250, 200, 80); c.fill()                   # paume
    c.restore()
    scp060.briquet(c, x, y, s, t, ouvert, flamme)
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(4):                                                                     # doigts replies devant
        c.set_source_rgba(*SKIN); rrect(c, -96, -20 + i*48, 150, 46, 22); c.fill()
        c.set_source_rgba(*hexc('d9a882')); c.set_line_width(4); c.move_to(20, -10 + i*48); c.line_to(20, 18 + i*48); c.stroke()
    c.set_source_rgba(*SKIN); c.save(); c.translate(60, -60); c.rotate(-.5); rrect(c, -20, -30, 50, 120, 24); c.restore(); c.fill()   # pouce
    c.restore()

# ---------------------------------------------------------------- scenes
def scene_serre(c, t):
    """Faux calme : la serre de nuit, le stagiaire (cafe en main) au milieu des chenes ; les paupieres s'ouvrent."""
    serre(c, t)
    S2.dessiner(c, 700, 1640, .95, 'neutre', 'neutre', regard=(-.6, -.2), t=t)
    paupieres(c, t, TL['serre'])

def scene_chenes(c, t):
    """Plan large : 17 chenes sous verre ; compteur, classe Keter."""
    c.save(); zoom(c, 1.12 - .1*seg(t, TL['chenes'], TL['arrose']), 540, 900)
    serre(c, t, arbres=False)
    for (x, fy, s_) in ((90, 1100, .32), (290, 1100, .32), (490, 1100, .32), (690, 1100, .32), (890, 1100, .32),
                        (170, 1250, .45), (540, 1250, .5), (900, 1250, .45)):
        scp060.chene(c, x, fy, s_, t, nuit=.8)
    c.restore()
    n = min(17, int(1 + 16*seg(t, TL['chenes'] + .2, TL['chenes'] + 1.6)))
    text(c, f"{n}/17", 540, 360, 120, BLANC, fnt='Anton', stroke=12)
    etiquette(c, t, TL['classe'], T("classe") + T("KETER"), 540, 520, 52, RED, BLANC, -.04)

def scene_arrose(c, t):
    """Gros plan : l'arrosoir verse au pied d'un tronc."""
    serre(c, t, arbres=False, lune=.6)
    scp060.chene(c, 330, 1500, 1.6, t, nuit=.8)
    v = eout(seg(t, TL['arrose'], TL['arrose'] + .6))
    scp060.arrosoir(c, 860, 1100 + 30*math.sin(t*2), 1.0, t, verse=v)
    if v > .3:
        for k in range(4):
            u = ((t - TL['arrose'])*1.3 + k/4) % 1
            c.set_source_rgba(.75, .88, 1, .5*(1 - u)); c.save(); c.translate(500, 1490); c.scale(1, .25); c.arc(0, 0, 40 + 140*u, 0, 2*math.pi); c.restore()
            c.set_line_width(5); c.stroke()
    etiquette(c, t, TL['nuit'], TX['nuit'], 540, 420, 64, YEL, INK, .04)

def scene_lampe(c, t):
    """Vue subjective : ta lampe trouve une branche noircie ; un craquement."""
    fl = flicker(t, .2, .3, graine=60)
    c.push_group(); serre(c, t, .6, arbres=False, lune=.3); scp060.branche(c, t=t, x=470, y=700, s=1.0, brule=1.0)
    c.set_source_rgba(1, .97, .85, .10); c.paint(); sc = c.pop_group()
    c.set_source_rgba(0, 0, 0, 1); c.paint()
    g = cairo.RadialGradient(470, 700, 120, 470, 700, 720); g.add_color_stop_rgba(0, 0, 0, 0, .5 + .5*fl); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(sc); c.mask(g)
    vue_lampe(c, t, cible=(470, 700))

def scene_regle(c, t):
    """La regle dans le decor : affiche collee sur la vitre + panneau « zone sans feu » ; le stagiaire la lit."""
    serre(c, t, .8, arbres=False)
    scp060.chene(c, 900, 1250, .55, t, nuit=.6)
    lg = [TX['regle'][0] if t >= TL['regle'] + .2 else "", TX['regle'][1] if t >= TL['jamais'] - .3 else "", TX['regle'][2] if t >= V['n7'] + .3 else ""]
    c.save(); c.translate(300, 640); c.scale(1.45, 1.45); affiche_regle(c, 0, 0, lg); c.restore()
    c.save()
    if pop(c, t, TL['km'], 780, 360):                                           # panneau rond : flamme barree + 5 km
        c.set_source_rgba(0, 0, 0, .4); c.arc(788, 368, 120, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*BLANC); c.arc(780, 360, 120, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*RED); c.set_line_width(22); c.arc(780, 360, 104, 0, 2*math.pi); c.stroke()
        c.set_source_rgba(1, .55, .15, 1); c.move_to(750, 420); c.curve_to(730, 360, 790, 330, 780, 270); c.curve_to(830, 320, 820, 400, 810, 420); c.close_path(); c.fill()
        c.set_source_rgba(*RED); c.move_to(708, 288); c.line_to(852, 432); c.stroke()
        etiquette(c, t, TL['km'], TX['zone'][1], 780, 540, 50, RED, BLANC, .05)
    c.restore()
    S2.dessiner(c, 760, 1640, .95, 'regarde', 'nerveux', regard=(-1, -.4), t=t)

def scene_brindille(c, t):
    """Une seule brindille, au sol ; « et il revient » : elle s'embrase d'un feu BLANC."""
    c.set_source_rgba(*hexc('0d0f13')); c.paint()
    g = cairo.RadialGradient(540, 980, 30, 540, 980, 700); g.add_color_stop_rgba(0, 1, .97, .9, .16); g.add_color_stop_rgba(1, 1, .97, .9, 0); c.set_source(g); c.paint()
    c.set_source_rgba(*hexc('1a140f')); c.rectangle(0, 1080, 1080, 840); c.fill()
    c.save(); zoom(c, 1 + .25*seg(t, TL['brindille'], TL['archive']), 540, 1000)
    scp060.branche(c, 540, 1060, .55, t, brule=0)
    f = eout(seg(t, TL['revient'] - .1, TL['revient'] + .5))
    if f > 0:
        g = cairo.RadialGradient(700, 1000, 10, 700, 1000, 700*f); g.add_color_stop_rgba(0, 1, 1, 1, .9); g.add_color_stop_rgba(1, .7, .85, 1, 0)
        c.set_source(g); c.paint()
        scp060.flammes(c, 700, 1180, .35 + .35*f, t, f, derriere=True); scp060.flammes(c, 700, 1180, .35 + .35*f, t, f, derriere=False)
    c.restore()
    etiquette(c, t, TL['brindille'] + .5, TX['gr'], 330, 760, 60, YEL, INK, -.05)

def scene_archive(c, t):
    """Photo d'archive (scotchee, tamponnee) : le squelette en flammes blanches, plus grand que la porte a cote."""
    c.set_source_rgba(*hexc('1d2129')); c.paint()
    c.save(); c.translate(540, 820); c.rotate(-.03)
    c.set_source_rgba(0, 0, 0, .5); c.rectangle(-410, -560, 840, 1110); c.fill()
    c.set_source_rgba(*hexc('efeadf')); c.rectangle(-420, -570, 840, 1110); c.fill()
    c.rectangle(-380, -530, 760, 880); c.clip()
    c.set_source_rgba(.04, .05, .07, 1); c.paint()
    up = eout(seg(t, TL['archive'], TL['archive'] + 1.2))                       # travelling des pieds vers le crane
    c.translate(0, -200 + 260*(1 - up))
    c.set_source_rgba(.3, .33, .38, 1); c.set_line_width(14)                     # porte (2 m) a cote
    if t >= TL['porte_']:
        c.rectangle(-340, 60, 220, 460); c.stroke()
        text(c, TX['porte'], -230, 40, 34, hexc('9aa3ad'), fnt='DejaVu Sans Mono', bold=True)
    scp060.squelette(c, 110, 520, .58, t, feu=1.0)
    c.reset_clip()
    c.restore()
    c.save(); c.translate(540, 820); c.rotate(-.03)
    text(c, TX['archive'], 0, 470, 40, INK, fnt='DejaVu Sans Mono', bold=True)
    c.set_source_rgba(.95, .9, .6, .75); c.save(); c.rotate(.3); c.rectangle(-480, -640, 220, 60); c.restore(); c.fill()   # scotch
    c.save(); c.rotate(-.3); c.rectangle(270, -500, 220, 60); c.restore(); c.fill()
    c.restore()
    etiquette(c, t, TL['porte_'] + .3, TX['taille'], 760, 330, 60, RED, BLANC, .06)

def scene_vitesse(c, t):
    """Couloir : une trainee blanche passe (le squelette en course), « 80 km/h »."""
    couloir_v2(c, t)
    u = seg(t, TL['vitesse'] + .2, TL['vitesse'] + .9)
    if 0 < u < 1:
        x = 1500 - 2000*u
        for k in range(6):
            c.set_source_rgba(.85, .92, 1, .12*(6 - k)/6); c.rectangle(x + k*60, 700, 500, 700); c.fill()
        scp060.squelette(c, x, 1500, .8, t, feu=1.0, pose='court')
    elif u >= 1:
        c.set_source_rgba(1, 1, 1, .06); c.paint()
        for k in range(3):                                                    # braises restees au sol
            c.set_source_rgba(1, 1, 1, .5); c.arc(300 + k*220, 1520 + k*30, 6, 0, 2*math.pi); c.fill()
    etiquette(c, t, TL['vitesse'] + .7, TX['vitesse'], 540, 450, 96, RED, BLANC, -.05, fnt='Anton')

def scene_courant(c, t):
    """Retour dans la serre ; le courant saute : noir, seule reste la lune."""
    noir = t >= TL['saute']
    serre(c, t, .25 if noir else .9, lune=1.0 if not noir else .7)
    S2.dessiner(c, 540, 1640, .95, 'fige' if noir else 'neutre', 'peur' if noir else 'nerveux', regard=(0, -.5), t=t, sueur=noir)
    if noir: c.set_source_rgba(0, 0, 0, .55); c.paint()

def scene_briquet(c, t):
    """Dans le noir, ta main sort le briquet de la poche (« celui du stagiaire d'avant », NIV. 0)."""
    c.set_source_rgba(.02, .025, .035, 1); c.paint()
    c.set_source_rgba(.75, .85, 1, .05)
    c.move_to(300, 0); c.line_to(430, 0); c.line_to(200, 1300); c.line_to(20, 1300); c.close_path(); c.fill()
    u = eout(seg(t, TL['briquet'], TL['poche']))
    main_briquet(c, t, 560, 1500 - 520*u, 1.5)
    vignette(c, 560, 980, 900, .85)

def scene_derriere(c, t):
    """Gros plan du stagiaire fige ; derriere lui, une lueur blanche grandit ; compte a rebours."""
    c.set_source_rgba(.02, .025, .035, 1); c.paint()
    k = seg(t, TL['derriere'], TL['noir2'])
    g = cairo.RadialGradient(120, 900, 20, 120, 900, 300 + 600*k); g.add_color_stop_rgba(0, 1, 1, 1, .15 + .45*k); g.add_color_stop_rgba(1, .7, .85, 1, 0)
    c.set_source(g); c.paint()
    S2.dessiner(c, 600, 2100, 1.6, 'fige', 'terreur', regard=(-1, 0), t=t, sueur=True, tremble=.3 + .4*k, rim=(.85, .92, 1, .7*k))
    if t >= V['n14']: compte_rebours(c, t, V['n14'], 3, TL['deux'] - V['n14'])

def _squelette_porte(c, t):
    scp060.squelette(c, 540, 1300, 1.12, t, feu=0, pose='tend', lueur_yeux=0)

def scene_pic(c, t, jauge=True):
    """Contre-jour : la porte de la serre, blanche ; le squelette en silhouette, plus grand qu'elle ; ses yeux brillent."""
    c.save(); zoom(c, 1 + .12*seg(t, TL['pic'], TL['gag']), 540, 600)
    contre_jour(c, t, _squelette_porte, x=330, y=330, w=420, h=970)
    scp060.flammes(c, 540, 1300, 1.12, t, .8, 'tend', derriere=True)          # feu blanc autour de la silhouette
    c.push_group(); _squelette_porte(c, t); pat = c.pop_group(); c.set_source_rgba(.02, .02, .03, 1); c.mask(pat)
    g = cairo.RadialGradient(540, 800, 200, 540, 800, 800); g.add_color_stop_rgba(0, .8, .9, 1, .25); g.add_color_stop_rgba(1, .8, .9, 1, 0); c.set_source(g); c.paint()
    for sx in (-1, 1):
        X, Y = 540 + (0 + sx*22)*1.12, 1300 + (-930 + 4)*1.12
        g = cairo.RadialGradient(X, Y, 0, X, Y, 40); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, .7, .85, 1, 0)
        c.set_source(g); c.arc(X, Y, 40, 0, 2*math.pi); c.fill()
    c.restore()
    if jauge: jauge_v2(c, 40 - 37*eout(seg(t, TL['pic'], TL['pic'] + 1.3)))

def scene_gag(c, t):
    """500 litres... ton arrosoir en fait 10."""
    c.set_source_rgba(.02, .025, .035, 1); c.paint()
    g = cairo.RadialGradient(0, 700, 50, 0, 700, 1100); g.add_color_stop_rgba(0, 1, 1, 1, .55); g.add_color_stop_rgba(1, .7, .85, 1, 0); c.set_source(g); c.paint()
    S2.dessiner(c, 720, 1640, .95, 'recule', 'terreur', regard=(-1, -.1), t=t, sueur=True, tremble=.4, rim=(.9, .95, 1, .8))
    scp060.arrosoir(c, 330, 1130, .9, t, 0)
    etiquette(c, t, TL['litres'], TX['faut'], 540, 420, 70, RED, BLANC, -.04)
    c.save()
    if pop(c, t, TL['dix'], 330, 1000):
        c.set_source_rgba(*YEL); c.set_line_width(12); c.arc(330, 1040, 190, 0, 2*math.pi); c.stroke()
    c.restore()
    jauge_v2(c, 3)

def scene_porte(c, t):
    porte_suspens(c, t, "SCP-060", ouverture=eout(seg(t, TL['porte'], TL['porte'] + 1.1)))
    if t >= TL['clic']:
        a = eout(seg(t, TL['clic'], TL['clic'] + .3))
        g = cairo.RadialGradient(540, 980, 0, 540, 980, 160); g.add_color_stop_rgba(0, 1, .8, .4, .6*a); g.add_color_stop_rgba(1, 1, .6, .2, 0)
        c.set_source(g); c.arc(540, 980, 160, 0, 2*math.pi); c.fill()
        c.set_source_rgba(1, .65, .2, a); c.move_to(530, 1000); c.curve_to(525, 970, 545, 950, 540, 925 + 4*math.sin(t*9)); c.curve_to(555, 960, 552, 985, 550, 1000); c.close_path(); c.fill()
    gros_texte(c, t, TX['clic'], 540, 700, 120, BLANC, TL['clic'])

def scene_choix(c, t):
    c.set_source_rgba(*hexc('0d0f14')); c.paint()
    c.push_group(); scp060.briquet(c, 540, 1100, 1.4, t, True, 1.0); c.pop_group_to_source(); c.paint_with_alpha(.4)
    c.save()
    if pop(c, t, TL['choix'], 540, 390): text(c, TX['toi'], 540, 400, 140, YEL, stroke=14)
    c.restore()
    c.save()
    if pop(c, t, TL['choix'] + .3, 540, 620): choix(c, TX['choixA'], TX['choixB'])
    c.restore()

def scene(c, t):
    if t < TL['noir']: roulette.dessiner(c, t)
    elif t < TL['serre']: coupure_noir(c, t)
    elif t < TL['chenes']: scene_serre(c, t)
    elif t < TL['arrose']: scene_chenes(c, t)
    elif t < TL['lampe']: scene_arrose(c, t)
    elif t < TL['regle']: scene_lampe(c, t)
    elif t < TL['brindille']: scene_regle(c, t)
    elif t < TL['archive']: scene_brindille(c, t)
    elif t < TL['vitesse']: scene_archive(c, t)
    elif t < TL['courant']: scene_vitesse(c, t)
    elif t < TL['briquet']: scene_courant(c, t)
    elif t < TL['derriere']: scene_briquet(c, t)
    elif t < TL['noir2']: scene_derriere(c, t)
    elif t < TL['pic']: coupure_noir(c, t)
    elif t < TL['gag']: scene_pic(c, t)
    elif t < TL['porte']: scene_gag(c, t)
    elif t < TL['choix']: scene_porte(c, t)
    elif t < TL['fin']: scene_choix(c, t)
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

ETAPES = [(TL['serre'], 1), (TL['arrose'], 2), (TL['lampe'], 3), (TL['regle'], 4), (TL['courant'], 5)]
def hud(c, t):
    n = 1
    for a, k in ETAPES:
        if t >= a: n = k
    heure = f"02:{14 + int((t - TL['serre'])/3):02d}"
    hud_jeu(c, f"{TX['lieu']} · {n}/5", heure)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if (TL['serre'] + .7 <= t < TL['brindille']) or (TL['courant'] <= t < TL['saute']): hud(c, t)
    C.flash(c, t); st.dessiner(c, t)

# ---------------------------------------------------------------- son (sons purs uniquement)
def accord(b, at, duree, g=0.3, fonds=(220.0, 277.2, 329.6, 440.0)):
    L_ = int(duree*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/(duree*0.4))*np.minimum(1, (duree - k)/(duree*0.4))
    b._add(b.sfx, sum(np.sin(2*np.pi*f*k)*(0.5 if i == 0 else 0.3) for i, f in enumerate(fonds))*env, at, g)

def craque(b, at, n=6, g=0.35, graine=1):
    """Craquement de bois : petits clics secs (sinus tres courts), espaces irreguliers."""
    r = random.Random(graine); L_ = int(.025*SR); k = np.arange(L_)/SR; x = at
    for i in range(n):
        f = r.uniform(1800, 3200)
        b._add(b.sfx, np.sin(2*np.pi*f*k)*np.exp(-k/.003), x, g*r.uniform(.6, 1)); x += r.uniform(.04, .16)

def feu(b, at, duree, g=0.3):
    """Ronflement du feu : grappe de sinus graves, tremolo irregulier (aucun bruit)."""
    L_ = int(duree*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/.15)*np.minimum(1, (duree - k)/.4)*(0.65 + 0.2*np.sin(2*np.pi*7*k) + 0.15*np.sin(2*np.pi*11.3*k))
    b._add(b.sfx, sum(np.sin(2*np.pi*f*k)*a for f, a in ((55.0, .5), (82.4, .4), (110.0, .3), (164.8, .15)))*env, at, g)

def coupure(b, at, g=0.5):
    """Le courant saute : tonalite qui s'effondre."""
    L_ = int(.6*SR); k = np.arange(L_)/SR; f = 420*np.exp(-k*5) + 40
    b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k/.25), at, g)

def gouttes(b, at, n=6, g=0.25):
    L_ = int(.1*SR); k = np.arange(L_)/SR
    for i in range(n):
        f = 1300 - 700*k/.1 + 80*(i % 3)
        b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k/.03), at + i*.22, g)

def clic(b, at, g=0.6):
    L_ = int(.03*SR); k = np.arange(L_)/SR
    for d, f in ((0, 2600), (.06, 1900)): b._add(b.sfx, np.sin(2*np.pi*f*k)*np.exp(-k/.004), at + d, g)

def passage(b, at, g=0.45):
    """La trainee blanche qui passe : glissando rapide haut -> bas."""
    L_ = int(.7*SR); k = np.arange(L_)/SR; f = 900*np.exp(-k*3) + 120
    env = np.minimum(1, k/.05)*np.exp(-k/.3)
    b._add(b.sfx, (np.sin(2*np.pi*np.cumsum(f)/SR) + .4*np.sin(2*np.pi*np.cumsum(f*1.5)/SR))*env, at, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    accord(b, TL['arret'] + .1, 2.0, .18, (110.0, 155.6, 220.0)); feu(b, TL['arret'] + .1, 2.2, .25)
    b.battement(TL['noir'], n=2, ecart=.55, g=.6)
    b.musique(debut=TL['serre'], fin=TL['saute'])
    b.carillon(TL['serre'] + .7, .2)
    b.tampon(TL['classe'], .5); accord(b, TL['classe'], 1.6, .15, (110.0, 164.8, 233.1))
    gouttes(b, TL['arrose'] + .5, 7, .2); b.tampon(TL['nuit'], .4)
    for k in range(2): b.tics([TL['lampe'] + .3 + k*.9 + j*.05 for j in range(3)], .12)
    craque(b, TL['brule'] - .1, 7, .45, 2); stinger(b, TL['brule'] + .1, .4)
    b.tampon(TL['regle'] + .2, .5); b.tampon(TL['jamais'] - .3, .7); b.tampon(V['n7'] + .3, .6); b.tampon(TL['km'], .5)
    craque(b, TL['brindille'] + .3, 3, .25, 3); montee(b, TL['revient'] - .6, .55, .25)
    stinger(b, TL['revient'], .8); feu(b, TL['revient'], 2.4, .45)
    feu(b, TL['archive'], TL['vitesse'] - TL['archive'], .25); b.tampon(TL['porte_'] + .3, .5)
    passage(b, TL['vitesse'] + .2, .5); b.tampon(TL['vitesse'] + .7, .5)
    coupure(b, TL['saute'], .6); b.boum(TL['saute'], .7)
    clic(b, TL['poche'], .25)
    b.battement(TL['briquet'], n=max(2, int((TL['derriere'] - TL['briquet'])/.6)), ecart=.6, g=.45)
    craque(b, V['n13'] + D['n13']*.8, 8, .5, 4)
    b.battement(TL['derriere'], n=max(2, int((TL['noir2'] - TL['derriere'])/.42)), ecart=.42, g=.7)
    tictac(b, V['n14'], TL['noir2'], .25, .35); montee(b, V['n14'], TL['noir2'] - V['n14'], .3)
    stinger(b, TL['pic'], 1.0); b.sirene(TL['pic'] + .2, 1.0, .35); feu(b, TL['pic'], TL['porte'] - TL['pic'], .35)
    b.battement(TL['pic'] + .8, n=3, ecart=.5, g=.6)
    b.tampon(TL['litres'], .5); boing(b, TL['dix'], .35)
    b.grincement(TL['porte'], 1.1, .45); clic(b, TL['clic'], .8); stinger(b, TL['clic'] + .05, .6)
    b.boum(TL['choix'], .6); accord(b, TL['choix'] + .3, 2.2, .14, (110.0, 130.8, 164.8))
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "UNE ÉTINCELLE\nET IL TE TROUVE…", "en": "ONE SPARK\nAND IT FINDS YOU…"}
MINI = {"fr": "UNE ÉTINCELLE SUFFIT…", "en": "ONE SPARK IS ENOUGH…"}

if __name__ == "__main__":
    print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in TL.items()},
          "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour13-scp060-{LG}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : le squelette en contre-jour dans la porte, sans jauge ni HUD
            c.save(); zoom(c, 1.1, 540, 700); c.translate(0, 200); scene_pic(c, t, jauge=False); c.restore()
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-060", TX['surnom'], f"{OUT}/mini-{LG}.png", accroche=MINI[LG], y_accroche=1330)); sys.exit()
    inst = [TL['presque'] - .5, TL['arret'] + 0.9, TL['noir'] + .4, TL['serre'] + .35, TL['serre'] + 1.5, TL['classe'] + .5, TL['nuit'] + .3,
            TL['lampe'] + .8, TL['brule'] + .4, TL['jamais'] + .4, TL['km'] + .6, TL['brindille'] + .6, TL['revient'] + .5,
            TL['porte_'] + .6, TL['vitesse'] + .6, TL['vitesse'] + 1.2, TL['saute'] - .4, TL['saute'] + .5, TL['poche'] + .3,
            V['n13'] + .5, TL['deux'] + .2, T_ACCROCHE, TL['pic'] + 1.6, TL['dix'] + .3, TL['clic'] + .5, TL['choix'] + 1.2, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

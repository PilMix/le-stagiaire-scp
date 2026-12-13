"""Jour 14 : SCP-939 « Aux mille voix » / « With Many Voices » — style v2 (CLAUDE.md, 11/12/2026).
Bilingue (SCP_LANGUE=fr|en), >= 61 s (cible 65-75 s). SCP demande en commentaire (YouTube FR, @Sillylily-t1j, 12/12) ;
a egalite (1 demande) avec SCP-2317 et SCP-100, le meme jour (demandes les plus recentes) : premier de la liste, comme pour
les Jours 12-13 ; c'est aussi un Keter avec une regle tres debattable (tiree des procedures de l'article : si les deux
moniteurs de pouls d'un collegue s'arretent, ne plus tenir compte de ce que dit sa voix).
Lecons appliquees (etat/lecons.md) : accroche = menace directe au tutoiement (« IL A DEJA / TA VOIX… ») sur l'image du SCP
lui-meme ; revelation avant ~4,5 s ; la creature montree tot (~27 s) ; >= 61 s.
Structure v2 : roulette v2 -> coupure noire « TU TE REVEILLES » -> faux calme (sas de la zone bio, hud_jeu) -> gag du badge
(niveau 4 requis / niveau 0) -> les deux bracelets de pouls (gros plan) -> vue a la lampe : cellule vide, trappe ouverte ->
dans le noir, une voix dit ton prenom (texte caviarde) -> la regle sur le mur -> photo d'archive (imite les voix) -> debout :
pas d'yeux, 2,2 m, dents qui luisent -> la meute (Keter) -> ta collegue entre la premiere (talkie) -> l'ecran : ses
bracelets s'aplatissent -> le talkie : « TOUT VA BIEN. VIENS. » -> le couloir : elle t'appelle, plus pres -> « trois…
deux… » -> noir -> contre-jour : la creature dans la porte + jauge -> gag du gobelet (« CLAC », puis le meme bruit derriere
la porte) -> porte sur le noir : « C'EST MOI… » -> choix « ET TOI ? » -> fin -> boucle.
Decors differents des Jours 12-13 (ni serre, ni cellule plombee) : sas de decontamination, lecteur de badge, poignet,
salle de suivi. Les autres personnages ne parlent que par du texte (talkie, bulle). Rien de gore : des dents qui luisent,
une silhouette, du cafe renverse.
Usage : SCP_LANGUE=fr python3 jour14_scp939.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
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
from scp import scp939

LG = langue_env(); choisir_langue(LG)
import assets as _assets; _assets.LANGUE = LG
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 14
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="AUX MILLE VOIX", ligne1="QUELQU'UN T'APPELLE.", ligne2="MAIS QUOI ?…", lieu="ZONE BIO-14",
            requis="NIVEAU 4 REQUIS", badge="NIV. 0", postit=["EN PANNE.", "POUSSEZ."], bracelets="2 BRACELETS",
            regle=["BRACELETS À 0 ?", "N'ÉCOUTE PLUS", "SA VOIX."], archive="ARCHIVE · 939 · IMITATION",
            yeux="AUCUN ŒIL", taille="2,2 M", meute="EN GROUPE", nom="██████ ?",
            talkie1=["L. : J'ENTRE", "LA PREMIÈRE.", "RESTE LÀ."], talkie2=["L. : TOUT VA", "BIEN… VIENS.", "██████…"],
            pouls="POULS", clac="CLAC !", clac2="…CLAC.", moi="C'EST MOI…", toi="ET TOI ?",
            choixA="TU/RÉPONDS", choixB="TU TE/TAIS"),
 'en': dict(surnom="WITH MANY VOICES", ligne1="SOMEONE IS CALLING YOU.", ligne2="BUT WHAT?…", lieu="BIO ZONE 14",
            requis="LEVEL 4 REQUIRED", badge="LVL 0", postit=["BROKEN.", "JUST PUSH."], bracelets="2 MONITORS",
            regle=["MONITORS AT 0?", "STOP LISTENING", "TO THEIR VOICE."], archive="ARCHIVE · 939 · MIMICRY",
            yeux="NO EYES", taille="7 FT", meute="PACK HUNTERS", nom="██████?",
            talkie1=["L.: I'LL GO", "IN FIRST.", "STAY HERE."], talkie2=["L.: ALL GOOD…", "COME IN.", "██████…"],
            pouls="PULSE", clac="CLACK!", clac2="…CLACK.", moi="IT'S ME…", toi="AND YOU?",
            choixA="YOU/ANSWER", choixB="YOU STAY/SILENT"),
}[LG]
# instants a l'interieur des repliques (part de la duree)
REP = {'fr': dict(niv0=.62, yeux=.12, taille=.40, dents=.70, classe=.30, meute=.75, zero=.85, deux=.5, clac=.38, meme=.85),
       'en': dict(niv0=.62, yeux=.12, taille=.40, dents=.72, classe=.30, meute=.75, zero=.85, deux=.5, clac=.36, meme=.85)}[LG]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
def rep(k, cle): return V[k] + D[k]*REP[cle]
e = dire('l1', 0.1); TL['presque'] = e - 0.25
e = dire('p1', TL['presque'] + 0.55); TL['arret'] = max(TL['presque'] + 1.1, e + 0.1)     # silence sur le cafe ; revelation vers 4,5 s (v2)
e = dire('l2', TL['arret'] + 0.3)
TL['noir'] = e + 0.45; e = dire('n1', TL['noir'] + 0.2)                                     # coupure noire
TL['sas'] = e + 0.15; e = dire('n2', TL['sas'] + 0.45)                                      # faux calme
TL['poignet'] = e + 0.35;   # (gag du badge n3 coupe au montage : episode trop long)
e = dire('n4', TL['poignet'] + 0.2)
TL['lampe'] = e + 0.35; e = dire('n5', TL['lampe'] + 0.3)
TL['appel'] = e + 0.3; e = dire('n6', TL['appel'] + 0.3); TL['nom'] = V['n6'] + D['n6']*.45   # COUP (ton prenom)
TL['regle'] = e + 0.45; e = dire('n7', TL['regle'] + 0.2)
e = dire('n8', e + 0.15)
TL['archive'] = e + 0.4; e = dire('n9', TL['archive'] + 0.2)
TL['debout'] = e + 0.3; e = dire('n10', TL['debout'] + 0.2)
TL['yeux'] = rep('n10', 'yeux'); TL['taille'] = rep('n10', 'taille'); TL['dents'] = rep('n10', 'dents')
TL['meute'] = e + 0.3; e = dire('n11', TL['meute'] + 0.2); TL['classe'] = rep('n11', 'classe'); TL['meute_'] = rep('n11', 'meute')
TL['collegue'] = e + 0.35; e = dire('n12', TL['collegue'] + 0.3)
TL['ecran'] = e + 0.3; e = dire('n13', TL['ecran'] + 0.2); TL['plat'] = V['n13'] + D['n13']*.55   # COUP (lignes plates)
TL['talkie'] = e + 0.35; e = dire('n14', TL['talkie'] + 0.2)
TL['derriere'] = e + 1.3;   # (couloir n15 coupe au montage : episode trop long)
e = dire('n16', TL['derriere'] + 0.4); TL['deux'] = rep('n16', 'deux')
TL['noir2'] = e + 0.25; TL['pic'] = TL['noir2'] + 0.35                                         # COUP
e = dire('n17', TL['pic'] + 0.55)
T_ACCROCHE = TL['pic'] + 0.3                                                                   # contre-jour, sans sous-titre
TL['gag'] = e + 0.3; e = dire('n18', TL['gag'] + 0.2); TL['clac'] = rep('n18', 'clac'); TL['meme'] = rep('n18', 'meme')
TL['porte'] = e + 0.4; TL['moi'] = TL['porte'] + 1.3
TL['choix'] = TL['porte'] + 2.6; e = dire('n19', TL['choix'] + 0.35)
TL['fin'] = e + 1.1
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6

C = Coups([(TL['arret'], 0.6), (TL['nom'], 0.6), (TL['debout'] + .1, 0.6), (TL['dents'], 0.5), (TL['plat'], 0.8),
           (TL['pic'], 1.0), (TL['clac'], 0.4), (TL['meme'], 0.7), (TL['moi'], 0.6)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RouletteV2("SCP-939", TX['surnom'], "KETER", lambda c, cx, fy: scp939.dessiner(c, cx, fy, .78, 0.0),
                      JOUR, t_arret=TL['arret'], t_presque=TL['presque'],
                      ligne=lambda t: TX['ligne1'] if t < TL['presque']*0.5 else TX['ligne2'])
NUM = [("neuf cent trente-neuf", "SCP-939"), ("nine thirty-nine", "SCP-939")]
st = SousTitresV2(surligner={"PRESQUE", "ALMOST", "RÉVEILLES", "WAKE", "NETTOYAGE", "CLEANING", "QUATRE", "FOUR", "ZÉRO", "ZERO",
                             "BRACELETS", "MONITORS", "CŒUR", "HEART", "VIDE", "EMPTY", "TRAPPE", "HATCH", "PRÉNOM", "NAME",
                             "SURVIVRE", "SURVIVE", "JAMAIS", "NEVER", "IMITENT", "COPY", "VICTIMES", "VICTIMS", "YEUX", "EYES",
                             "DENTS", "TEETH", "KÉTER", "KETER", "MEUTE", "GROUPE", "PACKS", "PREMIÈRE", "FIRST", "ÉCRAN", "SCREEN",
                             "TALKIE", "RADIO", "PRÈS", "CLOSER", "TROIS", "THREE", "DEUX", "TWO", "ELLE", "HER", "GOBELET", "CUP",
                             "BRUIT", "SOUND", "TAIS", "SILENT", "COMMENTAIRE", "COMMENTS", "SCP"})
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
    """Texte « dans le noir » : leger tremblement."""
    if t < t0: return
    u = eout(seg(t, t0, t0 + .25)); sc = 1.3 - .3*u
    c.save(); c.translate(x + math.sin(t*37)*3, y + math.cos(t*31)*3); c.scale(sc, sc)
    text(c, s, 0, 0, taille, col(coul, a=u*a), fnt='Archivo Black', stroke=10)
    c.restore()

def bulle(c, t, t0, s, x, y, taille=64, a=1.0, queue=(-1, 1)):
    """Bulle de parole venue du noir (une voix qui n'est pas la tienne) : contour rouge qui tremble."""
    if t < t0: return
    u = eback(seg(t, t0, t0 + .3)); font(c, 'Archivo Black', taille); w = c.text_extents(s).width
    c.save(); c.translate(x + math.sin(t*41)*3, y + math.cos(t*29)*2); c.scale(max(u, .01), max(u, .01))
    c.set_source_rgba(.95, .93, .9, .92*a); rrect(c, -w/2 - 40, -taille*.95, w + 80, taille*1.5, 40); c.fill()
    c.move_to(queue[0]*40, taille*.5); c.line_to(queue[0]*90, taille*1.3); c.line_to(queue[0]*90 + 50, taille*.5); c.close_path(); c.fill()
    c.set_source_rgba(*RED[:3], .9*a); c.set_line_width(6); rrect(c, -w/2 - 40, -taille*.95, w + 80, taille*1.5, 40); c.stroke()
    if '█' in s:                                                    # prenom caviarde : barre noire + le reste du texte
        n = s.count('█'); reste = s.replace('█', '').strip()
        wb = c.text_extents('M'*n).width*.8; wr = c.text_extents(' ' + reste).x_advance if reste else 0
        x0 = -(wb + wr)/2
        c.set_source_rgba(.05, .05, .06, a); rrect(c, x0, -taille*.62, wb, taille*.9, 8); c.fill()
        if reste: text(c, reste, x0 + wb + 14, taille*.15, taille, col(INK, a=a), fnt='Archivo Black', align='l')
    else:
        text(c, s, 0, taille*.15, taille, col(INK, a=a), fnt='Archivo Black')
    c.restore()

# ---------------------------------------------------------------- decors
def sas(c, t, f=1.0, lum=1.0):
    """Sas de decontamination de la zone bio : murs carreles, rampes de lumiere, buses au plafond, rayures au sol."""
    c.set_source_rgba(*col(hexc('1b2430'), k=f)); c.paint()
    c.set_source_rgba(*col(hexc('233041'), k=f))
    for x in range(0, 1081, 120):
        for y in range(200, 1300, 120): rrect(c, x + 6, y + 6, 108, 108, 8); c.fill()
    for x in (180, 540, 900):                                                  # buses
        c.set_source_rgba(*col(hexc('5d6878'), k=f)); rrect(c, x - 40, 140, 80, 50, 10); c.fill()
        c.set_source_rgba(.6, .9, .7, .05*f*lum); c.move_to(x - 30, 190); c.line_to(x + 30, 190); c.line_to(x + 140, 1300); c.line_to(x - 140, 1300); c.close_path(); c.fill()
    c.set_source_rgba(*col(hexc('11161d'), k=f)); c.rectangle(0, 1300, 1080, 620); c.fill()
    hazard(c, 0, 1300, 1080, 40)
    c.set_source_rgba(.75, 1, .8, .5*f*lum); c.rectangle(40, 120, 1000, 10); c.fill()       # rampe lumineuse
    c.set_source_rgba(*col(hexc('0d1117'), k=f)); rrect(c, 360, 260, 360, 90, 12); c.fill()
    text(c, TX['lieu'], 540, 322, 52, col(GRN, k=f), fnt='DejaVu Sans Mono', bold=True)

def paupieres(c, t, t0):
    u = eout(seg(t, t0, t0 + .7))
    if u >= 1: return
    h = 980*(1 - u); c.set_source_rgba(0, 0, 0, 1)
    c.move_to(-50, 0); c.line_to(1130, 0); c.line_to(1130, h); c.curve_to(700, h + 120*(1 - u), 380, h + 120*(1 - u), -50, h); c.close_path(); c.fill()
    c.move_to(-50, 1920); c.line_to(1130, 1920); c.line_to(1130, 1920 - h); c.curve_to(700, 1920 - h - 120*(1 - u), 380, 1920 - h - 120*(1 - u), -50, 1920 - h); c.close_path(); c.fill()

def cellule_noire(c, t, f=1.0):
    """Cellule 10 m x 10 m, murs d'acier, trappe de transfert ouverte au fond (carre noir, volet rabattu)."""
    c.set_source_rgba(*col(hexc('2a2f37'), k=f)); c.paint()
    c.set_source_rgba(*col(hexc('22262d'), k=f)); c.move_to(0, 1250); c.line_to(1080, 1250); c.line_to(1080, 1920); c.line_to(0, 1920); c.fill()
    c.set_source_rgba(*col(hexc('3a404a'), k=f)); c.set_line_width(6)
    for x in range(0, 1081, 180): c.move_to(x, 0); c.line_to(x, 1250); c.stroke()
    c.set_source_rgba(.01, .01, .015, 1); c.rectangle(560, 860, 260, 260); c.fill()             # trappe
    c.set_source_rgba(*col(hexc('5a616d'), k=f)); c.move_to(560, 1120); c.line_to(820, 1120); c.line_to(860, 1200); c.line_to(520, 1200); c.close_path(); c.fill()
    hazard(c, 560, 830, 260, 30)
    c.set_source_rgba(*col(hexc('3a4049'), k=f))                                               # raclures de griffes au sol
    c.set_line_width(5)
    for i in range(3): c.move_to(420 + i*22, 1400); c.line_to(560 + i*22, 1250); c.stroke()

def obscur_lampe(c, scene_fn, t, cible, r0=120, r1=720, fl=1.0):
    c.push_group(); scene_fn(c, t); c.set_source_rgba(1, .97, .85, .08); c.paint(); sc = c.pop_group()
    c.set_source_rgba(0, 0, 0, 1); c.paint()
    g = cairo.RadialGradient(cible[0], cible[1], r0, cible[0], cible[1], r1); g.add_color_stop_rgba(0, 0, 0, 0, .45 + .55*fl); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(sc); c.mask(g)

# ---------------------------------------------------------------- scenes
def scene_sas(c, t):
    """Faux calme : le sas, le stagiaire (cafe en main) ; les paupieres s'ouvrent."""
    sas(c, t)
    S2.dessiner(c, 620, 1640, .95, 'neutre', 'neutre', regard=(-.6, -.2), t=t)
    paupieres(c, t, TL['sas'])

def scene_badge(c, t):
    """Gag : le lecteur veut le niveau 4 ; ton badge dit NIV. 0 ; un post-it « EN PANNE. POUSSEZ. »."""
    c.set_source_rgba(*hexc('1d2430')); c.paint()
    hazard(c, 0, 200, 1080, 40)
    c.set_source_rgba(0, 0, 0, .45); rrect(c, 300, 430, 500, 640, 30); c.fill()
    c.set_source_rgba(*hexc('3a414d')); rrect(c, 280, 410, 500, 640, 30); c.fill()
    c.set_source_rgba(*hexc('0b0f0c')); rrect(c, 330, 460, 400, 190, 14); c.fill()
    refuse = t >= TL['niv0']
    text(c, TX['requis'], 530, 545, 40 if LG == 'fr' else 38, RED if refuse else GRN, fnt='DejaVu Sans Mono', bold=True)
    if refuse and int(t*5) % 2 == 0: text(c, "✕", 530, 625, 60, RED, fnt='DejaVu Sans', bold=True)
    c.set_source_rgba(*hexc('1a1d22')); rrect(c, 380, 720, 300, 260, 20); c.fill()
    c.set_source_rgba(*(RED if refuse else hexc('2a5a3a'))); c.arc(530, 1010, 14, 0, 2*math.pi); c.fill()
    # le badge jaune approche (ta main)
    u = eout(seg(t, TL['badge'] + .2, TL['badge'] + .9))
    c.save(); c.translate(650 + 300*(1 - u), 950 + 250*(1 - u)); c.rotate(-.15)
    c.set_source_rgba(*SKIN); rrect(c, 60, 60, 260, 200, 70); c.fill()
    c.set_source_rgba(0, 0, 0, .4); rrect(c, -110, -150, 260, 330, 18); c.fill()
    c.set_source_rgba(*YEL); rrect(c, -120, -160, 260, 330, 18); c.fill()
    c.set_source_rgba(*INK); rrect(c, -90, -120, 200, 50, 8); c.fill()
    text(c, "STAGIAIRE" if LG == 'fr' else "INTERN", 10, -82, 34, YEL, fnt='Archivo Black')
    text(c, TX['badge'], 10, 40, 92, RED if refuse else INK, fnt='Anton')
    c.restore()
    if t >= TL['niv0'] + .6:                                                    # post-it
        c.save()
        if pop(c, t, TL['niv0'] + .6, 300, 380):
            c.translate(300, 380); c.rotate(-.12)
            c.set_source_rgba(0, 0, 0, .35); rrect(c, -125, -95, 250, 210, 6); c.fill()
            c.set_source_rgba(1, .9, .35, 1); rrect(c, -130, -100, 250, 210, 6); c.fill()
            for i, l in enumerate(TX['postit']): text(c, l, -5, -20 + i*70, 44, INK, fnt='Archivo Black')
        c.restore()

def scene_poignet(c, t):
    """Gros plan : ton poignet, deux bracelets de pouls ; le coeur s'accelere."""
    sas(c, t, .45)
    c.save(); c.translate(540, 1050); c.rotate(-.18)
    c.set_source_rgba(*COAT); rrect(c, -700, -210, 560, 420, 60); c.fill()                       # manche
    c.set_source_rgba(*COATSH); rrect(c, -170, -210, 40, 420, 10); c.fill()
    c.set_source_rgba(*SKIN); rrect(c, -160, -150, 760, 300, 140); c.fill()                       # avant-bras
    c.restore()
    bpm = 88 + 40*seg(t, TL['poignet'], TL['lampe'])
    scp939.bracelet(c, 400, 1010, 1.15, t*bpm/80, bpm)
    scp939.bracelet(c, 720, 950, 1.0, t*bpm/80 + .3, bpm)
    etiquette(c, t, TL['poignet'] + .5, TX['bracelets'], 540, 560, 70, YEL, INK, .04)

def _cellule_vide(c, t): cellule_noire(c, t)

def scene_lampe(c, t):
    """Vue subjective : ta lampe balaie la cellule vide ; la trappe est ouverte."""
    k = seg(t, TL['lampe'], TL['appel'] - .3)
    cx = 300 + 400*eout(k); cy = 1100 - 100*k
    obscur_lampe(c, _cellule_vide, t, (cx, cy), fl=flicker(t, .15, .4, graine=939))
    vue_lampe(c, t, cible=(cx, cy))

def scene_appel(c, t):
    """Noir ; une bulle sort de l'obscurite : ton prenom (caviarde). Le stagiaire se fige."""
    c.set_source_rgba(.02, .025, .035, 1); c.paint()
    g = cairo.RadialGradient(540, 1200, 50, 540, 1200, 700); g.add_color_stop_rgba(0, .6, .7, .9, .12); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()
    peur = t >= TL['nom']
    S2.dessiner(c, 700, 1640, .95, 'fige' if peur else 'neutre', 'peur' if peur else 'nerveux', regard=(-1, -.3), t=t, sueur=peur,
                tremble=.3 if peur else 0, lampe=True)
    bulle(c, t, TL['nom'], TX['nom'], 300, 560, 70, queue=(1, 1))

def scene_regle(c, t):
    """La regle sur le mur du sas : affiche jaune ; le stagiaire la lit."""
    sas(c, t, .8)
    lg = [TX['regle'][0] if t >= TL['regle'] + .2 else "", TX['regle'][1] if t >= V['n8'] - .1 else "", TX['regle'][2] if t >= V['n8'] + D['n8']*.6 else ""]
    c.save(); c.translate(330, 700); c.scale(1.55, 1.55); affiche_regle(c, 0, 0, lg); c.restore()
    S2.dessiner(c, 790, 1640, .9, 'regarde', 'nerveux', regard=(-1, -.4), t=t)

def scene_archive(c, t):
    """Photo d'archive : la creature a quatre pattes, la gueule ouverte ; une onde de voix en surimpression."""
    c.set_source_rgba(*hexc('1d2129')); c.paint()
    c.save(); c.translate(540, 820); c.rotate(-.03)
    c.set_source_rgba(0, 0, 0, .5); c.rectangle(-410, -460, 840, 900); c.fill()
    c.set_source_rgba(*hexc('efeadf')); c.rectangle(-420, -470, 840, 900); c.fill()
    c.rectangle(-380, -430, 760, 700); c.clip()
    c.set_source_rgba(.05, .04, .05, 1); c.paint()
    z = 1 + .15*seg(t, TL['archive'], TL['debout'])
    c.scale(z, z)
    scp939.rampe(c, -60, 200, .62, t, sens=1, bouche=.9)
    c.reset_clip(); c.restore()
    c.save(); c.translate(540, 820); c.rotate(-.03)
    text(c, TX['archive'], 0, 380, 36, INK, fnt='DejaVu Sans Mono', bold=True)
    c.set_source_rgba(.95, .9, .6, .75); c.save(); c.rotate(.3); c.rectangle(-480, -540, 220, 60); c.restore(); c.fill()
    c.save(); c.rotate(-.3); c.rectangle(270, -400, 220, 60); c.restore(); c.fill()
    c.restore()
    # onde de voix (imitation)
    c.set_source_rgba(*RED); c.set_line_width(7)
    for i in range(60):
        x = 120 + i*14; h = 70*abs(math.sin(i*.7 + t*9))*math.sin(i/60*math.pi)
        c.move_to(x, 1330 - h); c.line_to(x, 1330 + h); c.stroke()

def scene_debout(c, t):
    """Elle se dresse dans le noir : pas d'yeux, 2,2 m, des dents rouges qui luisent."""
    c.set_source_rgba(.02, .02, .03, 1); c.paint()
    u = eout(seg(t, TL['debout'], TL['debout'] + .8))
    c.save(); zoom(c, 1 + .08*seg(t, TL['debout'], TL['meute']), 540, 700)
    c.push_group(); scp939.debout(c, 520, 1560, 1.12, t, bouche=.4 + .6*seg(t, TL['dents'] - .2, TL['dents'] + .3)); pat = c.pop_group()
    c.set_source(pat); c.paint_with_alpha(.25 + .55*u)
    c.restore()
    vignette(c, 540, 900, 850, .9)
    hx = 520
    etiquette(c, t, TL['yeux'], TX['yeux'], 790, 300, 56, RED, BLANC, .05)
    if t >= TL['taille']:                                                       # toise
        a = eout(seg(t, TL['taille'], TL['taille'] + .4))
        c.set_source_rgba(*YEL[:3], a); c.set_line_width(6)
        c.move_to(170, 1560); c.line_to(170, 1560 - 1060*a); c.stroke()
        for y in (1560, 1560 - 1060*a): c.move_to(140, y); c.line_to(200, y); c.stroke()
        etiquette(c, t, TL['taille'], TX['taille'], 210, 820, 60, YEL, INK, -.05)

def scene_meute(c, t):
    """La meute : plusieurs machoires luisent dans le noir ; classe Keter."""
    c.set_source_rgba(.01, .01, .015, 1); c.paint()
    pos = [(540, 980, .9, 0), (240, 1180, .55, .5), (850, 1150, .6, .9), (380, 760, .4, 1.3), (760, 740, .42, 1.6)]
    for i, (x, y, s, d) in enumerate(pos):
        a = eout(seg(t, TL['meute'] + d*.5, TL['meute'] + d*.5 + .4))
        if a > 0: scp939.dents(c, x, y + 5*math.sin(t*2 + i), s, t, a*(.7 + .3*math.sin(t*3 + i)), .6 + .3*math.sin(t*1.5 + i))
    etiquette(c, t, TL['classe'], T("classe") + T("KETER"), 540, 420, 56, RED, BLANC, -.04)
    etiquette(c, t, TL['meute_'], TX['meute'], 540, 1300 - 40, 60, YEL, INK, .04)

def scene_collegue(c, t):
    """La porte de la cellule entrouverte ; le talkie : ta collegue entre la premiere (texte seulement)."""
    porte_blindee(c, t, "SCP-939", "KETER", 0, .8)
    c.set_source_rgba(0, 0, 0, 1); c.rectangle(520, 320, 40*eout(seg(t, TL['collegue'], TL['collegue'] + 1)), 1000); c.fill()
    talkie(c, t, TL['collegue'] + .3, TX['talkie1'])

def scene_ecran(c, t):
    """Salle de suivi : l'ecran des bracelets de ta collegue ; les deux traces s'aplatissent."""
    plat = t >= TL['plat']
    c.set_source_rgba(*hexc('12161d')); c.paint()
    if plat: c.set_source_rgba(.9, .05, .1, .22 + .12*math.sin(t*14)); c.paint()
    c.save(); zoom(c, 1 + .1*seg(t, TL['ecran'], TL['talkie']), 540, 900)
    scp939.moniteur(c, 90, 520, 900, 760, t, TL['plat'], nom="L.", titre=TX['pouls'])
    c.restore()
    S2.dessiner(c, 540, 2250, 1.5, 'fige', 'terreur' if plat else 'nerveux', regard=(0, -1), t=t, sueur=plat, tremble=.4 if plat else 0,
                rim=(1, .3, .3, .6) if plat else None)

def scene_talkie(c, t):
    """Le talkie : « TOUT VA BIEN… VIENS. » — sa voix, alors que ses bracelets sont a zero."""
    c.set_source_rgba(*hexc('0e1116')); c.paint()
    c.set_source_rgba(.9, .05, .1, .12 + .08*math.sin(t*14)); c.paint()
    talkie(c, t, TL['talkie'] + .2, TX['talkie2'], rouges=(2,))
    if t >= TL['talkie'] + .3:
        c.save(); c.translate(540, 1300); text(c, "0  ·  0", 0, 0, 70, RED, fnt='DejaVu Sans Mono', bold=True); c.restore()

def scene_couloir(c, t):
    """Le couloir : au fond, la porte noire ; les bulles « ton prenom » se rapprochent."""
    couloir_v2(c, t)
    k = seg(t, TL['couloir'], TL['derriere'])
    for i in range(3):
        t0 = TL['couloir'] + .2 + i*D['n15']*.33
        s_ = .55 + .3*i
        bulle(c, t, t0, TX['nom'], 540 + (-1)**i*120, 860 - i*130 + i*i*40, int(40 + 26*i), a=.6 + .2*i, queue=((-1)**(i + 1), 1))
    S2.dessiner(c, 540, 2300, 1.6, 'recule', 'peur', regard=(0, -1), t=t, sueur=True, tremble=.3*k, rim=(.8, .85, 1, .4))

def scene_derriere(c, t):
    """Gros plan du stagiaire fige ; derriere lui, une lueur rouge grandit (les dents) ; compte a rebours."""
    c.set_source_rgba(.02, .025, .035, 1); c.paint()
    k = seg(t, TL['derriere'], TL['noir2'])
    scp939.dents(c, 170, 700, .5 + .5*k, t, .3 + .7*k, .5 + .5*k)
    S2.dessiner(c, 620, 2100, 1.6, 'fige', 'terreur', regard=(-1, 0), t=t, sueur=True, tremble=.3 + .4*k, rim=(1, .4, .35, .7*k))
    if t >= V['n16']: compte_rebours(c, t, V['n16'], 3, TL['deux'] - V['n16'])

def _creature_porte(c, t):
    scp939.debout(c, 540, 1300, .98, t, bouche=0, lueur=0)

def scene_pic(c, t, jauge=True):
    """Contre-jour : la porte, blanche ; la creature dressee en silhouette ; seules ses dents luisent."""
    c.save(); zoom(c, 1 + .12*seg(t, TL['pic'], TL['gag']), 540, 600)
    contre_jour(c, t, _creature_porte, x=330, y=330, w=420, h=970)
    scp939.dents(c, 540, 1300 - 866*.98 + 6*math.sin(t*1.4), .28, t, 1.0, .7)
    c.restore()
    if jauge: jauge_v2(c, 40 - 37*eout(seg(t, TL['pic'], TL['pic'] + 1.3)))

def scene_gag(c, t):
    """Ton gobelet tombe : CLAC ! … et derriere la porte, le meme bruit."""
    c.set_source_rgba(.02, .025, .035, 1); c.paint()
    g = cairo.RadialGradient(1080, 700, 50, 1080, 700, 1000); g.add_color_stop_rgba(0, 1, .3, .3, .35); g.add_color_stop_rgba(1, 1, .2, .2, 0); c.set_source(g); c.paint()
    S2.dessiner(c, 420, 1640, .95, 'terreur', 'terreur', regard=(1, -.1), t=t, sueur=True, tremble=.4, rim=(1, .45, .4, .8))
    u = eout(seg(t, TL['gag'], TL['clac']))
    c.save(); c.translate(560 + 40*u, 1100 + 520*u); c.rotate(2.2*u)
    cafe(c, 0, 0, .26); c.restore()
    if t >= TL['clac']:
        a = eout(seg(t, TL['clac'], TL['clac'] + .4))
        c.set_source_rgba(.42, .24, .12, .9); c.save(); c.translate(620, 1640); c.scale(1, .22); c.arc(0, 0, 230*a, 0, 2*math.pi); c.restore(); c.fill()
        etiquette(c, t, TL['clac'], TX['clac'], 700, 1250, 70, YEL, INK, .06)
    if t >= TL['meme']:
        bulle(c, t, TL['meme'], TX['clac2'], 820, 560, 64, queue=(-1, 1))
    jauge_v2(c, 3)

def scene_porte(c, t):
    porte_suspens(c, t, "SCP-939", ouverture=eout(seg(t, TL['porte'], TL['porte'] + 1.1)))
    if t >= TL['moi']:
        a = eout(seg(t, TL['moi'], TL['moi'] + .3))
        scp939.dents(c, 540, 900, .3, t, a*.9, .5)
    bulle(c, t, TL['moi'], TX['moi'], 540, 640, 80, queue=(-1, 1))

def scene_choix(c, t):
    c.set_source_rgba(*hexc('0d0f14')); c.paint()
    scp939.dents(c, 540, 1150, .6, t, .35, .6)
    c.save()
    if pop(c, t, TL['choix'], 540, 390): text(c, TX['toi'], 540, 400, 140, YEL, stroke=14)
    c.restore()
    c.save()
    if pop(c, t, TL['choix'] + .3, 540, 620): choix(c, TX['choixA'], TX['choixB'])
    c.restore()

def scene(c, t):
    if t < TL['noir']: roulette.dessiner(c, t)
    elif t < TL['sas']: coupure_noir(c, t)
    elif t < TL['poignet']: scene_sas(c, t)
    elif t < TL['lampe']: scene_poignet(c, t)
    elif t < TL['appel']: scene_lampe(c, t)
    elif t < TL['regle']: scene_appel(c, t)
    elif t < TL['archive']: scene_regle(c, t)
    elif t < TL['debout']: scene_archive(c, t)
    elif t < TL['meute']: scene_debout(c, t)
    elif t < TL['collegue']: scene_meute(c, t)
    elif t < TL['ecran']: scene_collegue(c, t)
    elif t < TL['talkie']: scene_ecran(c, t)
    elif t < TL['derriere']: scene_talkie(c, t)
    elif t < TL['noir2']: scene_derriere(c, t)
    elif t < TL['pic']: coupure_noir(c, t)
    elif t < TL['gag']: scene_pic(c, t)
    elif t < TL['porte']: scene_gag(c, t)
    elif t < TL['choix']: scene_porte(c, t)
    elif t < TL['fin']: scene_choix(c, t)
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

ETAPES = [(TL['sas'], 1), (TL['poignet'], 2), (TL['lampe'], 3), (TL['regle'], 4), (TL['collegue'], 5)]
def hud(c, t):
    n = 1
    for a, k in ETAPES:
        if t >= a: n = k
    heure = f"03:{9 + int((t - TL['sas'])/3):02d}"
    hud_jeu(c, f"{TX['lieu']} · {n}/5", heure)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if (TL['sas'] + .7 <= t < TL['appel']) or (TL['regle'] <= t < TL['archive']) or (TL['collegue'] <= t < TL['ecran']): hud(c, t)
    C.flash(c, t); st.dessiner(c, t)

# ---------------------------------------------------------------- son (sons purs uniquement)
def accord(b, at, duree, g=0.3, fonds=(220.0, 277.2, 329.6, 440.0)):
    L_ = int(duree*SR); k = np.arange(L_)/SR
    env = np.minimum(1, k/(duree*0.4))*np.minimum(1, (duree - k)/(duree*0.4))
    b._add(b.sfx, sum(np.sin(2*np.pi*f*k)*(0.5 if i == 0 else 0.3) for i, f in enumerate(fonds))*env, at, g)

def bip_ecg(b, debut, fin, ecart=.7, g=.25, f=1000.0):
    """Bips du moniteur cardiaque (sinus purs)."""
    L_ = int(.08*SR); k = np.arange(L_)/SR
    for at in np.arange(debut, fin, ecart): b._add(b.sfx, np.sin(2*np.pi*f*k)*np.minimum(1, (.08 - k)/.02), at, g)

def bip_continu(b, at, duree, g=.3, f=1000.0):
    """Ligne plate : un seul bip continu."""
    L_ = int(duree*SR); k = np.arange(L_)/SR
    b._add(b.sfx, np.sin(2*np.pi*f*k)*np.minimum(1, k/.02)*np.minimum(1, (duree - k)/.1), at, g)

def refus(b, at, g=.4):
    L_ = int(.18*SR); k = np.arange(L_)/SR
    for d in (0, .22): b._add(b.sfx, np.sign(np.sin(2*np.pi*220*k))*.5*np.minimum(1, (.18 - k)/.02), at + d, g)

def clac(b, at, g=.6):
    """Gobelet qui tombe : deux petits chocs (sinus tres courts, graves puis aigus)."""
    L_ = int(.06*SR); k = np.arange(L_)/SR
    for d, f in ((0, 520), (.05, 1400), (.11, 900)): b._add(b.sfx, np.sin(2*np.pi*f*k)*np.exp(-k/.01), at + d, g)

def voix_lointaine(b, at, g=.22):
    """Une « voix » qui n'en est pas une : deux notes glissees, comme un appel (sinus purs, aucun effet sur la voix off)."""
    L_ = int(.9*SR); k = np.arange(L_)/SR
    f = np.where(k < .4, 330 + 40*k/.4, 370 - 90*(k - .4)/.5)
    env = np.minimum(1, k/.08)*np.minimum(1, (.9 - k)/.25)
    b._add(b.sfx, (np.sin(2*np.pi*np.cumsum(f)/SR) + .3*np.sin(2*np.pi*np.cumsum(2*f)/SR))*env, at, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    accord(b, TL['arret'] + .1, 2.0, .18, (110.0, 155.6, 220.0)); voix_lointaine(b, TL['arret'] + .6, .2)
    b.battement(TL['noir'], n=2, ecart=.55, g=.6)
    b.musique(debut=TL['sas'], fin=TL['plat'])
    b.carillon(TL['sas'] + .7, .2)
    bip_ecg(b, TL['poignet'] + .2, TL['lampe'], .55, .18)
    for k in range(2): b.tics([TL['lampe'] + .3 + k*.9 + j*.05 for j in range(3)], .12)
    voix_lointaine(b, TL['nom'] - .1, .3); stinger(b, TL['nom'], .5)
    b.tampon(TL['regle'] + .2, .5); b.tampon(V['n8'] - .1, .7); b.tampon(V['n8'] + D['n8']*.6, .6)
    for k in range(3): voix_lointaine(b, TL['archive'] + .3 + k*.8, .14)
    stinger(b, TL['debout'] + .1, .6); b.tampon(TL['yeux'], .4); b.tampon(TL['taille'], .4); montee(b, TL['dents'] - .5, .5, .2)
    b.boum(TL['dents'], .5)
    b.tampon(TL['classe'], .5); accord(b, TL['classe'], 1.6, .15, (110.0, 164.8, 233.1)); b.tampon(TL['meute_'], .4)
    b.grincement(TL['collegue'], 1.0, .3); bips(b, TL['collegue'] + .3, 5, .25)
    bip_ecg(b, TL['ecran'], TL['plat'], .5, .22); bip_continu(b, TL['plat'], TL['talkie'] - TL['plat'], .25); stinger(b, TL['plat'], .7)
    b.sirene(TL['plat'] + .2, .8, .2)
    bips(b, TL['talkie'] + .2, 6, .3)
    for i in range(2): voix_lointaine(b, TL['talkie'] + 1.6 + i*.8, .15 + .08*i)
    b.battement(TL['derriere'], n=max(2, int((TL['noir2'] - TL['derriere'])/.42)), ecart=.42, g=.7)
    tictac(b, V['n16'], TL['noir2'], .25, .35); montee(b, V['n16'], TL['noir2'] - V['n16'], .3)
    stinger(b, TL['pic'], 1.0); b.sirene(TL['pic'] + .2, 1.0, .35)
    b.battement(TL['pic'] + .8, n=3, ecart=.5, g=.6)
    clac(b, TL['clac'], .6); clac(b, TL['meme'], .45); stinger(b, TL['meme'] + .05, .5)
    b.grincement(TL['porte'], 1.1, .45); voix_lointaine(b, TL['moi'], .3); stinger(b, TL['moi'] + .05, .5)
    b.boum(TL['choix'], .6); accord(b, TL['choix'] + .3, 2.2, .14, (110.0, 130.8, 164.8))
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "IL A DÉJÀ\nTA VOIX…", "en": "IT ALREADY\nHAS YOUR VOICE…"}
MINI = {"fr": "IL A DÉJÀ TA VOIX…", "en": "IT ALREADY HAS YOUR VOICE…"}

if __name__ == "__main__":
    print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in TL.items()},
          "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour14-scp939-{LG}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : la creature en contre-jour dans la porte, sans jauge ni HUD
            c.save(); zoom(c, 1.1, 540, 700); c.translate(0, 200); scene_pic(c, t, jauge=False); c.restore()
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-939", TX['surnom'], f"{OUT}/mini-{LG}.png", accroche=MINI[LG], y_accroche=1330)); sys.exit()
    inst = [TL['presque'] - .5, TL['arret'] + 0.9, TL['noir'] + .4, TL['sas'] + .35, TL['sas'] + 1.5, TL['poignet'] + 1.2,
            TL['lampe'] + .8, TL['nom'] + .5, TL['regle'] + 1.0, V['n8'] + D['n8']*.8, TL['archive'] + .8, TL['taille'] + .5, TL['dents'] + .4,
            TL['meute_'] + .3, TL['collegue'] + 1.5, TL['plat'] + .4, TL['talkie'] + 1.5,
            TL['deux'] + .2, T_ACCROCHE, TL['pic'] + 1.6, TL['meme'] + .3, TL['moi'] + .5, TL['choix'] + 1.2, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

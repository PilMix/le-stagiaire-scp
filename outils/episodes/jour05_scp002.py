"""Jour 5 : SCP-002 « La Chambre Vivante » / « The Living Room » — episode bilingue (SCP_LANGUE=fr|en), version longue
(test de duree : jour impair, 65-75 s). Decors differents des Jours 3-4 (ni schema, ni carnet, ni ascenseur, ni cellule) :
Roulette « presque » -> hangar : la masse de chair et son ecoutille (cable d'alimentation) -> CCTV de l'appartement interieur
-> regle : deux mains qui se tiennent (« seul = deco ») -> salle de controle (message du superviseur) -> l'ecoutille s'ouvre
-> l'appartement : inventaire (2 lampes, tapis, tele, radio, pouf) -> cafe renverse (coup) -> il lache la main (coup)
-> il se retourne : l'agent a disparu -> dans le coin, un 2e pouf avec un badge (coup) -> le courant saute, l'ecoutille
se ferme (coup) -> BRECHE -> ecran de fin. Rien de gore : on ne voit jamais ce que devient l'agent, seulement le badge.
Usage : SCP_LANGUE=fr python3 jour05_scp002.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp002

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 5
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LA CHAMBRE VIVANTE", courant="ALIMENTATION", courant2="NE JAMAIS DÉBRANCHER", lieu="SCP-002 · INTÉRIEUR",
            regle1="RÈGLE POUR SURVIVRE :", regle2="NE JAMAIS LÂCHER", regle3="LA MAIN DE TON BINÔME.", seul="SEUL = DÉCO",
            msg=["> SUPERVISEUR :", "MISSION : INVENTAIRE SCP-002", "ENTRÉE EN BINÔME", "NE LÂCHE PAS SA MAIN."],
            inv="INVENTAIRE", items=["2 lampes", "1 tapis", "1 télé", "1 radio", "1 pouf"], pouf2="2 POUFS ?!",
            seconde="1 SECONDE", agent="AGENT"),
 'en': dict(surnom="THE LIVING ROOM", courant="POWER SUPPLY", courant2="NEVER UNPLUG", lieu="SCP-002 · INSIDE",
            regle1="HOW TO SURVIVE:", regle2="NEVER LET GO OF", regle3="YOUR PARTNER'S HAND.", seul="ALONE = DECOR",
            msg=["> SUPERVISOR:", "MISSION: SCP-002 INVENTORY", "ENTER IN PAIRS", "DO NOT LET GO OF HIS HAND."],
            inv="INVENTORY", items=["2 lamps", "1 rug", "1 TV", "1 radio", "1 beanbag"], pouf2="2 BEANBAGS?!",
            seconde="1 SECOND", agent="AGENT"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.3)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.35)
TL['ext'] = e + 0.25; e = dire('l3', TL['ext'] + 0.3); TL['zoom'] = V['l3'] + D['l3']*0.5
TL['cctv'] = e + 0.35; e = dire('l3b', TL['cctv'] + 0.3); TL['meuble'] = V['l3b'] + D['l3b']*0.75             # COUP 1
TL['regle'] = e + 0.45; e = dire('l4', TL['regle'] + 0.3)
e = dire('l5', e + 0.3); TL['seul'] = V['l5'] + D['l5']*0.45                                                 # COUP 2
TL['ctrl'] = e + 0.45; e = dire('m1', TL['ctrl'] + 0.4); TL['ecoutille'] = V['m1'] + D['m1']*0.55
TL['piece'] = e + 0.4; e = dire('m2', TL['piece'] + 0.5)
TL['items'] = [V['m2'] + D['m2']*(0.04 + 0.19*k) for k in range(5)]
TL['cafe'] = e + 0.45; e = dire('m3', TL['cafe'] + 0.2); TL['renverse'] = V['m3'] + D['m3']*0.62            # COUP 3
TL['mains'] = e + 0.35; e = dire('m4', TL['mains'] + 0.2); TL['lache'] = V['m4'] + D['m4']*0.22             # COUP 4
TL['seul2'] = e + 0.4; e = dire('m5', TL['seul2'] + 0.3); TL['vide'] = V['m5'] + D['m5']*0.6
TL['coin'] = e + 0.4; e = dire('m6', TL['coin'] + 0.2); TL['badge'] = V['m6'] + D['m6']*0.72              # COUP 5
T_ACCROCHE = e + 0.3                      # le 2e pouf et son badge, sans sous-titre
e = dire('m7', e + 0.65); TL['coupe'] = V['m7'] + D['m7']*0.32; TL['ferme'] = V['m7'] + D['m7']*0.55         # COUP 6
TL['breche'] = e + 0.5; TL['fin'] = TL['breche'] + 1.3
e = dire('f1', TL['fin'] + 0.5)
DUREE = e + 1.6
SURVIE = [(TL['ctrl'], 90), (TL['piece'], 82), (TL['renverse'], 60), (TL['lache'], 22), (TL['vide'], 12), (TL['badge'], 5),
          (TL['coupe'], 2)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['meuble'], 0.5), (TL['seul'], 0.6), (TL['renverse'], 0.5), (TL['lache'], 0.8),
           (TL['badge'], 1.0), (TL['coupe'], 0.9), (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['vide'] - 0.05, TL['vide'] + 0.12, 0.6), (TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-002", TX['surnom'], "EUCLIDE", lambda c, cx, fy: scp002.dessiner(c, cx, fy, 0.72, ecoutille=True),
                           JOUR, t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("deux", "SCP-002"), ("two", "SCP-002")]
st = SousTitres(surligner={"SCP", "PRESQUE", "ALMOST", "EUCLIDE", "EUCLID", "CHAIR", "FLESH", "ÉCOUTILLE", "HATCH", "MEUBLES.",
                           "FURNITURE.", "SEULS…", "ALONE…", "ALONE,", "SEUL,", "JAMAIS", "NEVER", "MAIN", "HAND.", "HAND", "DÉCO.",
                           "DECOR.", "LAMPES.", "LAMPS.", "POUF.", "BEANBAG.", "CAFÉ.", "COFFEE.", "SECONDE.", "SECOND.",
                           "DISPARU.", "VANISHED.", "POUF…", "BEANBAG…", "BADGE", "BADGE.", "COURANT", "POWER", "PORTE", "DOOR",
                           "COMMENTAIRE.", "COMMENTS.", "?", "!"})
sous_titres_auto(st, {k: v for k, v in SPECS.items() if k != 'blocs'}, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    m = 2*60 + 13 + int(max(0, t - TL['ext'])*0.8)
    return f"{(m // 60) % 24:02d}:{m % 60:02d}"

# ---------------------------------------------------------------- elements propres a l'episode
OS, OS2, CHEVEU, PAPIER, ROSE, SUIT, SUIT2, PEAU2 = (hexc('e6dcc4'), hexc('bfb293'), hexc('5b3f2c'), hexc('cdb9a0'),
                                                    hexc('c49a8c'), hexc('1f232b'), hexc('2c313b'), hexc('d9a982'))
BLEU = hexc('3d7fd9')

def hangar(c, t, f=1.0):
    c.set_source_rgba(*col(hexc('101318'), k=f)); c.paint()
    c.set_source_rgba(*col(hexc('1a1e25'), k=f)); c.rectangle(0, 1450, 1080, 470); c.fill()
    for k in range(9):
        c.set_source_rgba(0, 0, 0, 0.3); c.rectangle(0, 1450 + k*55, 1080, 3); c.fill()
    hazard(c, 0, 1420, 1080, 34)
    g = cairo.RadialGradient(540, 200, 30, 540, 1100, 1000)
    g.add_color_stop_rgba(0, 1, 0.94, 0.82, 0.32*f); g.add_color_stop_rgba(1, 1, 0.94, 0.82, 0); c.set_source(g); c.paint()

def boitier(c, t, x, y, f=1.0):
    """Boitier d'alimentation au mur + cable vers la masse (procedure : toujours branche)."""
    c.set_source_rgba(*col(hexc('2b3039'), k=f)); rrect(c, x - 95, y - 120, 190, 240, 12); c.fill()
    hazard(c, x - 95, y - 120, 190, 24)
    c.set_source_rgba(*(GRN if int(t*2) % 2 == 0 else hexc('1d4a2a'))); c.arc(x, y - 40, 16, 0, 2*math.pi); c.fill()
    text(c, "⚡", x, y + 60, 70, YEL, fnt='DejaVu Sans', bold=True)

def scene_exterieur(c, t):
    hangar(c, t)
    boitier(c, t, 170, 900)
    c.set_source_rgba(*hexc('111111')); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(170, 1020); c.curve_to(170, 1380, 260, 1440, 330, 1380); c.stroke()
    z = 1.0 + 0.45*eout(seg(t, TL['zoom'], TL['zoom'] + 1.6))
    c.save(); c.translate(700, 1180); c.scale(z, z); c.translate(-700, -1180)
    scp002.dessiner(c, 610, 1450, 1.3, t=t)
    c.restore()
    u = eout(seg(t, TL['ext'], TL['ext'] + 0.5))
    c.save(); c.translate(540, 250 - (1 - u)*300); c.rotate(-0.03)
    c.set_source_rgba(*CLASSES['EUCLIDE'][0]); rrect(c, -300, -60, 600, 110, 12); c.fill()
    text(c, T("classe") + T("EUCLIDE"), 0, 20, 62, INK, fnt='Archivo Black'); c.restore()
    a = seg(t, TL['ext'] + 0.6, TL['ext'] + 0.9)
    if a > 0:
        text(c, TX['courant'], 200, 720, 34, col(YEL, a=a), fnt='Archivo Black', align='c', stroke=6)
        text(c, TX['courant2'], 200, 762, 24, col(BLANC, a=a), fnt='Archivo Black', align='c', stroke=5)

# ---- l'appartement interieur
FX0, FY0, FX1, FY1 = 190, 470, 890, 1160      # mur du fond

def lampe_pied(c, x, y, s, f, allume=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col(OS2, k=f)); c.set_line_width(16); c.move_to(0, 0); c.line_to(0, -520); c.stroke()
    for k in range(5): c.arc(0, -90 - k*95, 14, 0, 2*math.pi); c.fill()                      # pied noueux
    c.save(); c.scale(1, 0.25); c.arc(0, 0, 70, 0, 2*math.pi); c.restore(); c.fill()
    def abat(c, sh, a):
        c.move_to(-70, -640); c.line_to(70, -640); c.line_to(120, -500); c.line_to(-120, -500); c.close_path()
        fillc(c, sh, col(OS, k=f), a); c.fill()
    shadowed(c, abat, 4, 5)
    c.set_source_rgba(*col(OS2, k=f)); c.set_line_width(3)
    for xx in (-40, 0, 40): c.move_to(xx*0.6, -640); c.line_to(xx, -500); c.stroke()            # coutures
    if allume > 0:
        g = cairo.RadialGradient(0, -520, 10, 0, -520, 420)
        g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.35*allume*f); g.add_color_stop_rgba(1, 1, 0.85, 0.55, 0); c.set_source(g); c.paint()
    c.restore()

def pouf(c, x, y, s, f, badge=False, t=0.0):
    s = max(s, 0.01); c.save(); c.translate(x, y); c.scale(s, s)
    def corps(c, sh, a):
        c.move_to(-150, 0); c.curve_to(-170, -120, -90, -200, 0, -190); c.curve_to(100, -200, 170, -110, 150, 0)
        c.close_path(); fillc(c, sh, col(ROSE, k=f), a); c.fill()
    shadowed(c, corps, 6, 8)
    c.set_source_rgba(*col(hexc('a87c70'), k=f)); c.set_line_width(5)
    c.move_to(-60, -185); c.curve_to(-40, -120, -50, -60, -70, 0); c.stroke()
    c.move_to(50, -185); c.curve_to(70, -120, 60, -60, 80, 0); c.stroke()
    if badge:
        c.set_source_rgba(*col(hexc('202020'), k=f)); c.set_line_width(5); c.move_to(-20, -175); c.line_to(0, -110); c.line_to(20, -175); c.stroke()
        c.save(); c.translate(0, -80); c.rotate(0.12 + 0.03*math.sin(t*2))
        c.set_source_rgba(*col(BLEU, k=f)); rrect(c, -56, -34, 112, 68, 6); c.fill()
        c.set_source_rgba(*col(BLANC, k=f)); c.rectangle(-48, -24, 26, 32); c.fill()
        text(c, TX['agent'], 14, 6, 17, col(BLANC, k=f), fnt='Archivo Black')
        c.restore()
    c.restore()

def piece(c, t, f=1.0, pouf2=0.0, surligne=None, fenetre=1.0):
    """Petit appartement miteux (d'apres l'article) : fenetre sans dehors, 2 lampes, tapis, tele, radio, pouf, plante, jouets."""
    c.set_source_rgba(*col(hexc('0e0b0c'), k=f)); c.paint()
    murs = [((0, 0), (1080, 0), (FX1, FY0), (FX0, FY0), hexc('2a2220')),
            ((0, 1920), (1080, 1920), (FX1, FY1), (FX0, FY1), hexc('4a3528')),
            ((0, 0), (FX0, FY0), (FX0, FY1), (0, 1920), hexc('6b5a48')),
            ((1080, 0), (FX1, FY0), (FX1, FY1), (1080, 1920), hexc('625342'))]
    for a, b, cc, d, coul in murs:
        c.move_to(*a); c.line_to(*b); c.line_to(*cc); c.line_to(*d); c.close_path(); c.set_source_rgba(*col(coul, k=f)); c.fill()
    c.rectangle(FX0, FY0, FX1 - FX0, FY1 - FY0); c.set_source_rgba(*col(hexc('7a6650'), k=f)); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12)                                         # papier peint fane
    for i in range(7):
        for j in range(7): c.arc(FX0 + 50 + i*100, FY0 + 50 + j*100, 14, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(3)                    # lames du parquet
    for k in range(1, 9):
        u = k/9; c.move_to(FX0 + (FX1 - FX0)*u, FY1); c.line_to(1080*u, 1920); c.stroke()
    # fenetre... sans dehors
    c.set_source_rgba(*col(hexc('3c2f25'), k=f)); rrect(c, 420, 560, 240, 300, 8); c.fill()
    c.set_source_rgba(0, 0, 0, 1); c.rectangle(436, 576, 208, 268); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08*fenetre); c.set_line_width(4); c.move_to(460, 820); c.line_to(520, 600); c.stroke()
    c.set_source_rgba(*col(hexc('3c2f25'), k=f)); c.rectangle(536, 576, 8, 268); c.fill(); c.rectangle(436, 706, 208, 8); c.fill()
    for sx in (-1, 1):                                                       # rideaux
        c.set_source_rgba(*col(hexc('8a5f52'), k=f))
        x0 = 540 + sx*150; c.move_to(x0, 540); c.line_to(x0 - sx*60, 540); c.curve_to(x0 - sx*40, 700, x0 - sx*70, 820, x0 - sx*30, 900)
        c.line_to(x0, 900); c.close_path(); c.fill()
    # tapis tisse
    c.save(); c.translate(540, 1460); c.scale(1, 0.32)
    c.set_source_rgba(*col(CHEVEU, k=f)); c.arc(0, 0, 330, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*col(hexc('7a5a40'), k=f)); c.set_line_width(14)
    for r in (110, 200, 280): c.arc(0, 0, r, 0, 2*math.pi); c.stroke()
    c.restore()
    # tele sur un meuble (fond droit)
    c.set_source_rgba(*col(hexc('3a2a20'), k=f)); c.rectangle(650, 1020, 200, 140); c.fill()
    def tele(c, sh, a): rrect(c, 640, 860, 220, 170, 16); fillc(c, sh, col(OS2, k=f), a); c.fill()
    shadowed(c, tele, 4, 5)
    r = random.Random(int(t*12))
    c.set_source_rgba(*col(hexc('9aa3a0'), k=f*(0.8 + 0.2*r.random()))); rrect(c, 660, 880, 150, 125, 12); c.fill()
    c.set_source_rgba(*col(OS, k=f)); c.set_line_width(5); c.move_to(700, 860); c.line_to(670, 800); c.move_to(760, 860); c.line_to(800, 790); c.stroke()
    # radio sur une petite table (gauche)
    c.set_source_rgba(*col(hexc('3a2a20'), k=f)); c.rectangle(250, 1080, 170, 20); c.fill(); c.rectangle(265, 1100, 14, 120); c.rectangle(392, 1100, 14, 120); c.fill()
    def radio(c, sh, a): rrect(c, 265, 990, 140, 90, 18); fillc(c, sh, col(OS, k=f), a); c.fill()
    shadowed(c, radio, 3, 4)
    c.set_source_rgba(*col(CHEVEU, k=f)); c.arc(305, 1035, 26, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*col(OS2, k=f)); c.arc(370, 1035, 12, 0, 2*math.pi); c.fill()
    # plante (coin gauche du fond)
    c.set_source_rgba(*col(hexc('6b4a35'), k=f)); c.rectangle(210, 1100, 70, 70); c.fill()
    c.set_source_rgba(*col(hexc('4f6b3a'), k=f))
    for k in range(5):
        a = -2.2 + k*0.4; c.save(); c.translate(245, 1100); c.rotate(a + math.pi/2); c.scale(1, 0.35); c.arc(0, -60, 55, 0, 2*math.pi); c.restore(); c.fill()
    # jouets
    for (x, y, cc) in ((640, 1560, hexc('b5523b')), (690, 1590, hexc('3b6fb5')), (665, 1530, hexc('d8b03a'))):
        c.set_source_rgba(*col(cc, k=f*0.85)); c.rectangle(x - 22, y - 22, 44, 44); c.fill()
    c.set_source_rgba(*col(hexc('b5523b'), k=f*0.8)); c.arc(360, 1600, 30, 0, 2*math.pi); c.fill()
    # lampes
    lampe_pied(c, 120, 1700, 1.05, f, allume=f)
    lampe_pied(c, 900, 1250, 0.6, f, allume=f)
    # pouf
    pouf(c, 290, 1700, 1.1, f)
    if pouf2 > 0:
        c.save(); c.set_source_rgba(0, 0, 0, 0); pouf(c, 830, 1700, 1.1*eout(clamp(pouf2)), f, badge=True, t=t); c.restore()
    if surligne is not None:                                                 # inventaire : l'objet compte s'entoure
        zones = [(120, 1300, 150), (540, 1460, 200), (750, 950, 140), (335, 1040, 110), (290, 1600, 160)]
        x, y, rr = zones[surligne]
        c.set_source_rgba(*YEL[:3], 0.9); c.set_line_width(8); c.arc(x, y, rr, 0, 2*math.pi); c.stroke()
    g = cairo.RadialGradient(540, 700, 60, 540, 1100, 1100)                  # lumiere jaunatre
    g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.10*f); g.add_color_stop_rgba(1, 0, 0, 0, 0.25); c.set_source(g); c.paint()

def agent_dos(c, t, x, y, s, main_x=None):
    """Agent de securite vu de dos (costume sombre). Il ne parle jamais (une seule voix)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 160, 0, 2*math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.set_source_rgba(*SUIT); c.rectangle(-75, -420, 60, 420); c.fill(); c.rectangle(15, -420, 60, 420); c.fill()
    def corps(c, sh, a):
        c.move_to(-140, -700); c.line_to(140, -700); c.line_to(120, -380); c.line_to(-120, -380); c.close_path(); fillc(c, sh, SUIT2, a); c.fill()
    shadowed(c, corps, 6, 8)
    c.set_source_rgba(*SUIT); c.set_line_width(56); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(125, -660); c.line_to(150, -400); c.stroke()
    if main_x is None: c.move_to(-125, -660); c.line_to(-150, -400); c.stroke()
    else: c.move_to(-125, -660); c.line_to(main_x, -380); c.stroke()
    c.set_source_rgba(*PEAU2); c.rectangle(-34, -770, 68, 80); c.fill()
    c.set_source_rgba(*hexc('2a1d16')); c.arc(0, -830, 88, 0, 2*math.pi); c.fill()
    c.restore()

def duo(c, t, x_st, x_ag, s, y=1900, ensemble=True):
    """Stagiaire (dos) et agent (dos) qui se tiennent la main."""
    if ensemble:
        agent_dos(c, t, x_ag, y, s, main_x=(x_st - x_ag)/s + 150)
    stagiaire_pied(c, t, x_st, y, s*0.95, 'debout', 'dos')
    if ensemble:
        c.set_source_rgba(*SKIN); c.arc(x_st + 140*s, y - 375*s, 30*s, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*PEAU2); c.arc(x_st + 160*s, y - 385*s, 28*s, 0, 2*math.pi); c.fill()

def scene_cctv_piece(c, t):
    piece(c, t, f=flicker(t, 0.25, 0.4) if t >= TL['meuble'] - 0.3 else 1.0)
    if TL['meuble'] - 0.3 <= t:
        a = seg(t, TL['meuble'], TL['meuble'] + 0.3)
        pouf(c, 820, 1560, 0.9*a, 1.0)          # un meuble de plus apparait d'un coup

def mains(c, t, sep, rouge_=0.0):
    """Gros plan : deux mains qui se tiennent ; sep 0 -> 1 elles se separent."""
    d = 260*eout(clamp(sep))
    for cote in (-1, 1):
        c.save(); c.translate(540 + cote*(d + 10), 1000); c.scale(cote, 1)
        manche = COAT if cote < 0 else hexc('3d4556')
        peau = SKIN if cote < 0 else PEAU2
        def bras(c, sh, a):
            c.move_to(-700, -150); c.line_to(-180, -90); c.line_to(-180, 90); c.line_to(-700, 170); c.close_path(); fillc(c, sh, manche, a); c.fill()
            rrect(c, -200, -95, 70, 190, 20); fillc(c, sh, COATSH if cote < 0 else hexc('2c3240'), a); c.fill()
            c.move_to(-140, -80); c.curve_to(-60, -100, 20, -80, 40, -20); c.line_to(40, 60); c.curve_to(0, 90, -80, 90, -140, 70)
            c.close_path(); fillc(c, sh, peau, a); c.fill()
        shadowed(c, bras, 8, 10, 0.5)
        c.set_source_rgba(*peau); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(38)
        for k in range(4):
            yy = -50 + k*38; c.move_to(20, yy); c.line_to(80 - 60*clamp(sep*2), yy + 6); c.stroke()
        c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(3)
        for k in range(4):
            yy = -31 + k*38; c.move_to(30, yy); c.line_to(75, yy + 3); c.stroke()
        c.restore()
    if rouge_ > 0: c.set_source_rgba(0.9, 0.05, 0.1, 0.35*rouge_); c.paint()

def scene_regle(c, t):
    c.set_source_rgba(*hexc('120d12')); c.paint()
    sep = 0.35*math.sin(math.pi*seg(t, TL['seul'] - 0.1, TL['seul'] + 0.9)) if t < V['l5'] + D['l5'] + 0.3 else 0
    mains(c, t, sep, rouge_=1.0 if TL['seul'] <= t < TL['seul'] + 0.9 else 0)
    text(c, TX['regle1'], 540, 300, 50, YEL, fnt='Archivo Black', stroke=8)
    text(c, TX['regle2'], 540, 410, 88 if L == 'fr' else 84, BLANC, stroke=12)
    text(c, TX['regle3'], 540, 515, 70 if L == 'fr' else 72, RED, stroke=12)
    if t >= TL['seul']:
        u = eback(seg(t, TL['seul'], TL['seul'] + 0.3)); c.save(); c.translate(540, 1420); c.rotate(-0.08); c.scale(max(u, 0.01), max(u, 0.01))
        c.set_source_rgba(*RED); c.set_line_width(12); rrect(c, -360, -80, 720, 150, 16); c.stroke()
        text(c, TX['seul'], 0, 30, 84, RED, fnt='Archivo Black'); c.restore()

def message(c, t, t0, lignes):
    """Message du superviseur sur l'ecran du pupitre (il ne parle que par texte)."""
    u = eout(seg(t, t0, t0 + 0.3)); c.save(); c.translate(540, 1500 + (1 - u)*600)
    c.set_source_rgba(*hexc('05100a')); rrect(c, -480, -200, 960, 400, 18); c.fill()
    c.set_source_rgba(*hexc('7dffa0')); c.set_line_width(4); rrect(c, -480, -200, 960, 400, 18); c.stroke()
    n = int(max(0, t - t0 - 0.2)*45); k = 0
    for i, l in enumerate(lignes):
        s = l[:max(0, n - k)]; k += len(l)
        text(c, s, -440, -120 + i*80, 40, RED if i == 3 else hexc('7dffa0'), fnt='DejaVu Sans Mono', align='l', bold=True)
    c.restore()

def mini_ext(c, t, w, h):
    c.set_source_rgba(0.1, 0.12, 0.12, 1); c.paint(); scp002.dessiner(c, w/2, h - 30, 0.4, t=t)
def mini_piece(c, t, w, h):
    c.save(); c.scale(w/1080, h/1920*1.0); piece(c, t); c.restore()

def scene_controle(c, t):
    salle_controle(c, t, flux=(mini_ext, mini_piece))
    message(c, t, TL['ctrl'] + 0.2, TX['msg'])

def scene_ecoutille(c, t):
    hangar(c, t, 0.8)
    o = seg(t, TL['ecoutille'] + 0.2, TL['ecoutille'] + 1.2)
    z = 1.0 + 0.3*seg(t, TL['ecoutille'], TL['piece'])
    c.save(); c.translate(700, 1100); c.scale(z, z); c.translate(-700, -1100)
    scp002.dessiner(c, 560, 1450, 1.6, t=t, ouverture=o)
    c.restore()
    duo(c, t, 400, 640, 0.62)

def scene_piece(c, t):
    k = None
    for i, a in enumerate(TL['items']):
        if a <= t: k = i
    piece(c, t, surligne=k if t < V['m2'] + D['m2'] + 0.3 else None)
    duo(c, t, 450, 680, 0.55)
    # fiche d'inventaire
    c.save(); c.translate(300, 380); c.rotate(-0.04)
    c.set_source_rgba(*hexc('f4efe0')); rrect(c, -190, -150, 380, 330, 10); c.fill()
    text(c, TX['inv'], 0, -100, 34, INK, fnt='Archivo Black')
    for i, it in enumerate(TX['items']):
        if k is not None and i <= k:
            text(c, "✓ " + it, -160, -40 + i*46, 32, hexc('2a2a8a'), fnt='DejaVu Sans', align='l', bold=True)
    c.restore()

def scene_cafe(c, t):
    c.save(); zoom(c, 1.5, 540, 1150); piece(c, t, f=0.55); c.restore()
    apres = t >= TL['renverse']
    stagiaire(c, t, regard=(0.5, 0.6) if apres else (-0.3, 0.2), expression='content' if t < TL['renverse'] - 0.5 else ('inquiet' if not apres else 'bouche_o'),
              sueur=TL['renverse'] + 0.2, gobelet_tombe=TL['renverse'] - 0.4, tremble=apres)

def scene_mains(c, t):
    c.set_source_rgba(*hexc('120d12')); c.paint()
    sep = seg(t, TL['lache'] - 0.1, TL['lache'] + 0.5)
    mains(c, t, sep, rouge_=0.6 if t >= TL['lache'] else 0)
    if t >= TL['lache']:
        u = eback(seg(t, TL['lache'], TL['lache'] + 0.25))
        c.save(); c.translate(540, 520); c.scale(max(u, 0.01), max(u, 0.01)); text(c, TX['seconde'], 0, 0, 130, RED, stroke=14); c.restore()
        text(c, f"00:0{min(1, int((t - TL['lache'])*1.2))}", 540, 1420, 80, BLANC, fnt='DejaVu Sans Mono', bold=True, stroke=8)

def scene_seul(c, t):
    f = flicker(t, 0.2, 0.35, graine=11) if t >= TL['vide'] else 1.0
    pan = eout(seg(t, TL['vide'] - 0.2, TL['vide'] + 0.6))
    c.save(); zoom(c, 1.15 + 0.1*pan, 540 + 120*pan, 1300); piece(c, t, f=f); c.restore()
    stagiaire_pied(c, t, 380 - 60*pan, 1880, 0.72, 'debout' if t < TL['vide'] else 'peur', 'face',
                   expression='inquiet' if t < TL['vide'] else 'panique', regard=(0.6, 0) if t < TL['vide'] else (0.9, 0.1),
                   sueur=t >= TL['vide'])
    if t >= TL['vide']:                                          # la place vide de l'agent : juste son ombre au sol
        a = seg(t, TL['vide'], TL['vide'] + 0.3)
        c.save(); c.translate(780, 1880); c.scale(1, 0.18); c.arc(0, 0, 120, 0, 2*math.pi); c.restore()
        c.set_source_rgba(0, 0, 0, 0.3*a); c.fill()
        text(c, "?", 780, 1300, 220, col(RED, a=a), stroke=14)

def scene_coin(c, t):
    z = 1.0 + 0.9*eout(seg(t, TL['coin'], TL['badge'])) + 0.25*eout(seg(t, TL['badge'], TL['badge'] + 0.5))
    f = flicker(t, 0.18, 0.4, graine=5)
    c.save(); zoom(c, z, 830, 1560); piece(c, t, f=f, pouf2=1.0); c.restore()
    if t >= TL['badge']:
        rouge(c, t, 0.6)
        u = eback(seg(t, TL['badge'], TL['badge'] + 0.3))
        c.save(); c.translate(540, 360); c.rotate(-0.05); c.scale(max(u, 0.01), max(u, 0.01))
        c.set_source_rgba(*hexc('f4efe0')); rrect(c, -330, -80, 660, 150, 10); c.fill()
        text(c, TX['pouf2'], 0, 30, 76 if L == 'fr' else 66, RED, fnt='Archivo Black'); c.restore()

def scene_noir(c, t):
    """Le courant saute : noir, lumiere de secours rouge ; l'ecoutille (vue de l'interieur) se referme sur la lumiere du dehors."""
    if t < TL['coupe']:
        c.save(); zoom(c, 2.15, 830, 1560); piece(c, t, f=flicker(t, 0.3, 0.3, graine=3), pouf2=1.0); c.restore(); return
    c.set_source_rgba(0.03, 0.0, 0.01, 1); c.paint()
    p = 0.5 + 0.5*math.sin(t*9); c.set_source_rgba(0.6, 0.02, 0.05, 0.25 + 0.25*p); c.paint()
    o = 1 - eout(seg(t, TL['ferme'], TL['breche'] - 0.1))
    c.save(); c.translate(540, 900)
    c.set_source_rgba(*hexc('3c424d')); c.arc(0, 0, 330, 0, 2*math.pi); c.fill()
    g = cairo.RadialGradient(0, 0, 10, 0, 0, 300); g.add_color_stop_rgba(0, 1, 0.97, 0.9, 1); g.add_color_stop_rgba(1, 0.7, 0.75, 0.8, 1)
    c.arc(0, 0, 300, 0, 2*math.pi); c.set_source(g); c.fill()
    c.save(); c.translate(-300, 0); c.scale(max(0.02, 1 - 0.95*o), 1); c.translate(300, 0)   # le battant revient
    c.set_source_rgba(*hexc('5d6573')); c.arc(0, 0, 300, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('8a93a3')); c.set_line_width(26)
    for j in range(4):
        a = j*math.pi/4 + t*3; c.move_to(-170*math.cos(a), -170*math.sin(a)); c.line_to(170*math.cos(a), 170*math.sin(a)); c.stroke()
    c.restore(); c.restore()
    stagiaire_pied(c, t, 540, 1900, 0.7, 'course', 'dos')

def scene(c, t):
    if t < TL['ext']: roulette.dessiner(c, t)
    elif t < TL['cctv']: scene_exterieur(c, t)
    elif t < TL['regle']: cctv(c, t, scene_cctv_piece, cam="CAM-02", lieu=TX['lieu'])
    elif t < TL['ctrl']: scene_regle(c, t)
    elif t < TL['ecoutille']: scene_controle(c, t)
    elif t < TL['piece']: scene_ecoutille(c, t)
    elif t < TL['cafe']: scene_piece(c, t)
    elif t < TL['mains']: scene_cafe(c, t)
    elif t < TL['seul2']: scene_mains(c, t)
    elif t < TL['coin']: scene_seul(c, t)
    elif t < V['m7']: scene_coin(c, t)
    elif t < TL['breche']: scene_noir(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-002")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['ext'] <= t < TL['coupe'] and not (TL['cctv'] <= t < TL['ctrl']): hud(c, t, JOUR, heure(t))
    if TL['ctrl'] <= t < TL['coupe']:
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    b.tampon(TL['ext'] + 0.35, 0.6); b.battement(TL['ext'] + 0.6, n=int((TL['cctv'] - TL['ext'] - 0.6)/0.9), ecart=0.9, g=0.35)
    b.tics([TL['cctv'] + 0.2], 0.5); stinger(b, TL['meuble'], 0.5)
    b.tampon(TL['regle'] + 0.3, 0.7); stinger(b, TL['seul'], 0.6)
    bips(b, TL['ctrl'] + 0.2, 6, 0.3); b.tics([TL['ctrl'] + 0.4 + k*0.08 for k in range(20)], 0.12)
    b.grincement(TL['ecoutille'] + 0.2, 1.1, 0.45)
    for a in TL['items']: b.tics([a], 0.4)
    boing(b, TL['renverse'] - 0.1, 0.45, 260); b.tampon(TL['renverse'] + 0.1, 0.7)
    montee(b, TL['lache'] - 0.8, 0.8, 0.3); stinger(b, TL['lache'], 0.8)
    b.battement(TL['seul2'] + 0.2, n=int((TL['badge'] - TL['seul2'] - 0.2)/0.5), ecart=0.5, g=0.6)
    stinger(b, TL['vide'], 0.5)
    montee(b, TL['badge'] - 1.0, 1.0, 0.35); stinger(b, TL['badge'])
    b.musique(debut=TL['arret'], fin=TL['coupe'])
    b.boum(TL['coupe'], 1.0); b.sirene(TL['coupe'] + 0.3, 1.0, 0.35); b.grincement(TL['ferme'], 1.3, 0.5)
    b.sirene(TL['breche'], 1.2); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "IL Y A UNE PLACE\nPOUR TOI…", "en": "THERE'S A SEAT\nSAVED FOR YOU…"}
MINI = {"fr": "IL Y A UNE PLACE POUR TOI", "en": "A SEAT SAVED FOR YOU"}

if __name__ == "__main__":
    print({k: (round(v, 2) if not isinstance(v, list) else [round(x, 2) for x in v]) for k, v in TL.items()},
          "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2))
    nom = f"jour05-scp002-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t):        # couverture : la masse, ecoutille entrouverte sur la lumiere (rien qui chevauche le texte)
            hangar(c, t, 0.8); scp002.dessiner(c, 540, 1400, 1.55, t=t, ouverture=0.45); rouge(c, t, 0.35)
        print(miniature(dessin_mini, 1.0, JOUR, "SCP-002", TX['surnom'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=560)); sys.exit()
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['ext'] + 1.2, TL['zoom'] + 1.5, TL['cctv'] + 1.0, TL['meuble'] + 0.4,
            TL['regle'] + 1.5, TL['seul'] + 0.4, TL['ctrl'] + 1.5, TL['ecoutille'] + 1.0, TL['items'][2], TL['items'][4] + 0.3,
            TL['renverse'] + 0.4, TL['lache'] + 0.5, TL['vide'] + 0.6, TL['badge'] + 0.4, T_ACCROCHE, TL['coupe'] + 0.5,
            TL['ferme'] + 0.5, TL['breche'] + 0.5, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

"""Jour 2 : SCP-999 « Le Chatouilleur » / « The Tickle Monster » — episode bilingue (SCP_LANGUE=fr|en).
Roulette « presque ! » -> fiche (jamais de soda a la cafeine) -> talkie -> couloir 3D -> porte : il lui saute dessus
(coup, fausse alerte : un calin) -> chatouilles -> bonbons -> pause cafe -> « ça compte ? » -> il aspire le gobelet (coup)
-> hyperactif -> il s'echappe (coup) -> camera de surveillance : trace orange -> porte blindee SCP-682 (coup)
-> quelque chose se met a rire (coup) -> BRECHE -> écran de fin.
Usage : SCP_LANGUE=fr python3 jour02_scp999.py controle|video DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, subprocess, math, json
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
import numpy as np
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp999

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 2
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE CHATOUILLEUR", regle="JAMAIS DE SODA À LA CAFÉINE.", tampon="ADORABLE",
            talkie=["DE : SUPERVISEUR", "", "SCP-999 :", "- LE NOURRIR", "- DODO À 20H", "", "ZÉRO SODA.", "ZÉRO CAFÉINE."],
            post=("BONBONS", "pour 999", "+ dodo 20h"), post2=("BONBONS", "pour 999", "dodo ?!"), dix="+10 MIN", zoom="ZOOOM",
            lieu="AILE 999", ha="HA"),
 'en': dict(surnom="THE TICKLE MONSTER", regle="NO CAFFEINATED SODA. EVER.", tampon="ADORABLE",
            talkie=["FROM: SUPERVISOR", "", "SCP-999:", "- FEED HIM", "- BED AT 8 PM", "", "NO SODA.", "NO CAFFEINE."],
            post=("CANDY", "for 999", "+ bed 8pm"), post2=("CANDY", "for 999", "bed?!"), dix="+10 MIN", zoom="ZOOOM",
            lieu="999 WING", ha="HA"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
if os.environ.get("SCP_ANCIEN"):          # minutage d'avant le 01/12 (p1 tout de suite) : sert a recoller l'ancienne video
    e = dire('p1', TL['presque'] + 0.35); TL['arret'] = max(TL['presque'] + 1.5, e + 0.2)
else:                                     # 0,7 s de silence sur la case cafe, puis « Ah non... presque... »
    e = dire('p1', TL['presque'] + 0.7); _c = max(TL['presque'] + 1.5, e + 0.3)
    _r = float(os.environ.get("SCP_ARRET_REF", "nan"))
    TL['arret'] = _c if _r != _r else _r + math.ceil((_c - _r)*30 - 1e-9)/30   # decalage = nombre entier d'images
e = dire('l2', TL['arret'] + 0.35)
TL['fiche'] = e + 0.25; TL['surnom'] = TL['fiche'] + 0.2; TL['classe'] = TL['fiche'] + 0.5
e = dire('l3', TL['classe']); e = dire('l4', e + 0.25)
TL['regle'] = e + 0.25; e = dire('l5', TL['regle']); TL['tampon'] = e - 0.1
TL['talkie'] = e + 0.5; e = dire('m1', TL['talkie'] + 1.0)
TL['couloir'] = e + 0.3; e = dire('m2', TL['couloir'] + 0.2)
TL['porte'] = e + 0.3; e = dire('m3', TL['porte'] + 0.3); TL['saut'] = V['m3'] + D['m3']*0.72      # COUP 1 (fausse alerte)
TL['calin'] = e + 0.4; e = dire('m4', TL['calin'] + 0.3)
TL['chatouille'] = e + 0.3; e = dire('m5', TL['chatouille'] + 0.1)
TL['bonbons'] = e + 0.4; e = dire('m6', TL['bonbons'] + 0.1)
TL['pause'] = e + 0.4; e = dire('m7', TL['pause'] + 0.1)
e = dire('m8', e + 0.3)
TL['aspire'] = e + 0.6; e = dire('m9', TL['aspire'] + 0.2); TL['slurp'] = V['m9'] + D['m9']*0.6     # COUP 2
TL['hyper'] = e + 0.3; e = dire('m10', TL['hyper'] + 0.2)
TL['fuite'] = e + 0.3; e = dire('m11', TL['fuite'] + 0.1); TL['sorti'] = V['m11'] + D['m11']*0.35 # COUP 3
TL['trace'] = e + 0.5; e = dire('m12', TL['trace'] + 0.3)
TL['blindee'] = e + 0.4; e = dire('m13', TL['blindee'] + 0.4)
e = dire('m14', e + 0.3); TL['plaque'] = V['m14'] + D['m14']*0.62                                  # COUP 4
TL['silence'] = e + 0.4; e = dire('m15', TL['silence'] + 1.3)
TL['rire'] = e + 0.2                                                                               # COUP 5
TL['breche'] = TL['rire'] + 2.0
TL['fin'] = TL['breche'] + 2.2; e = dire('f1', TL['fin'] + 0.5)
DUREE = max(64.0, e + 1.8)
SURVIE = [(TL['couloir'], 99), (TL['saut'], 70), (TL['calin'], 98), (TL['slurp'], 60), (TL['sorti'], 40), (TL['plaque'], 12),
          (TL['rire'], 3)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['saut'], 1.0), (TL['slurp'], 1.0), (TL['sorti'], 0.9), (TL['plaque'], 1.0), (TL['rire'], 1.0),
           (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['hyper'], TL['fuite'], 0.35), (TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-999", TX['surnom'], "SUR", lambda c, cx, fy: scp999.dessiner(c, cx, fy, 0.95), JOUR,
                           t_arret=TL['arret'], t_presque=TL['presque'])
fiche = Fiche("SCP-999", TX['surnom'].replace("THE ", ""), "SUR", TX['regle'], lambda c, cx, fy, s: scp999.dessiner(c, cx, fy - 40, s*1.5),
              TL['fiche'], TL['surnom'], TL['classe'], TL['regle'], TL['tampon'], tampon=TX['tampon'], censure=False)
NUM = [("neuf cent quatre-vingt-dix-neuf", "SCP-999"), ("nine-nine-nine", "SCP-999")]
st = SousTitres(surligner={"SCP", "PRESQUE", "ALMOST", "CHATOUILLEUR", "TICKLE", "MONSTER", "SÛR", "SAFE", "ORANGE", "CHOCOLAT",
                           "CHOCOLATE", "JAMAIS", "NEVER", "SODA", "CAFÉINE", "CAFFEINATED", "SAUTE", "JUMPS", "CÂLIN", "HUG",
                           "BONBONS", "CANDY", "CAFÉ", "COFFEE", "COMPTE", "COUNT", "ASPIRÉ", "SLURPED", "VITESSE", "SPEED", "GELÉE",
                           "SLIME", "BLINDÉE", "ARMORED", "682", "RIRE", "LAUGHING", "COMMENTAIRE", "COMMENTS", "?", "!"})
SPECS2 = dict(SPECS); SPECS2['m14'] = dict(SPECS['m14'], texte=SPECS['m14']['texte'].replace("six cent quatre-vingt-deux", "682")
                                           .replace("six eighty-two", "682"))
sous_titres_auto(st, SPECS2, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    if t < TL['chatouille']: m = 18*60 + 52
    elif t < TL['bonbons']: m = 19*60 + 3
    else: m = 19*60 + 3 + int((t - TL['bonbons'])*0.8)
    return f"{m // 60:02d}:{m % 60:02d}"

def cellule_999(c, t, f=1.0):
    """Enclos de SCP-999 : piece claire, tapis."""
    c.set_source_rgba(*col(hexc('2a3342'), k=f)); c.paint()
    c.set_source_rgba(*col(hexc('344052'), k=f))
    for yy in range(200, 1300, 160): c.rectangle(0, yy, 1080, 8); c.fill()
    c.set_source_rgba(*col(hexc('1b2230'), k=f)); c.rectangle(0, 1300, 1080, 700); c.fill()
    c.set_source_rgba(*col(hexc('5a3d7a'), k=f)); c.save(); c.translate(540, 1500); c.scale(1, 0.22); c.arc(0, 0, 520, 0, 2*math.pi); c.restore(); c.fill()
    g = cairo.RadialGradient(540, 100, 20, 540, 600, 1200)
    g.add_color_stop_rgba(0, 1, 0.95, 0.85, 0.35*f); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()

def bonbons(c, t, t0, n=7):
    cols = [hexc('e0283a'), hexc('3fbf6a'), hexc('f2c230'), hexc('4a7bea'), hexc('f07ad0')]
    for i in range(n):
        u = t - t0 - i*0.18
        if u < 0: continue
        y = 900 + 900*u*u
        if y > 1600: continue
        c.set_source_rgba(*cols[i % len(cols)]); c.arc(520 + (i % 3 - 1)*60, y, 22, 0, 2*math.pi); c.fill()

def stag(c, t, **kw):
    kw.setdefault('objet', 'photo'); kw.setdefault('objet_texte', TX['post']); stagiaire(c, t, **kw)

def scene_trace(c, t):
    couloir_fond(c, t, f=flicker(t, 0.2, 0.5)); trace_sol(c, t, seg(t, TL['trace'], TL['trace'] + 1.5)); rouge(c, t, 0.6)
    stagiaire_pied(c, t, 330, 1650, 0.6, 'course', 'dos', 'inquiet', vitesse=1.2)

def scene(c, t):
    if t < TL['talkie']:
        roulette.dessiner(c, t, titre=t < TL['fiche'], revelation=t < TL['fiche'])
        if t >= TL['fiche']:
            c.set_source_rgba(0, 0, 0, 0.6*eout(seg(t, TL['fiche'], TL['fiche'] + 0.4))); c.paint(); fiche.dessiner(c, t)
    elif t < TL['couloir']:
        couloir_3d(c, t, avance=0.3, portes=("SCP-999", "SCP-096", "SCP-914", "SCP-682"))
        talkie(c, t, TL['talkie'], TX['talkie'], rouges=(6, 7))
    elif t < TL['porte']:
        couloir_3d(c, t, avance=(t - TL['couloir'])*1.4, portes=("SCP-999", "SCP-096", "SCP-914", "SCP-682"))
        stagiaire_pied(c, t, 430, 1720, 0.85, 'marche', 'profil', 'content', objet='cafe', vitesse=0.9)
    elif t < TL['calin']:
        if t < V['m3'] + D['m3']*0.35:
            cellule(c, t, porte=seg(t, TL['porte'], V['m3'] + D['m3']*0.35), nom="SCP-999")
        else:
            cellule_999(c, t)
            u = seg(t, V['m3'] + D['m3']*0.35, TL['saut'])
            if t < TL['saut']:
                scp999.dessiner(c, 540, 1500, 1.2, t=t, etire=-0.4 + 0.3*math.sin(t*8))
                obscurite(c, 540, 1300, 900 - 300*u, 0.9)
            else:
                v = eout(seg(t, TL['saut'], TL['saut'] + 0.35))
                scp999.dessiner(c, 540, 1500 + 700*v, 1.2 + 2.6*v, t=t, etire=0.8, bras=1.0)
    elif t < TL['chatouille']:
        cellule_999(c, t)
        stag(c, t, regard=(0, 0.6), expression='panique' if t < V['m4'] + 0.8 else 'content', tremble=t < V['m4'] + 0.8,
             sueur=TL['calin'], gobelet=False, objet=None)
        scp999.dessiner(c, 540, 1920, 1.6, t=t, etire=0.2, bras=1.0)
    elif t < TL['bonbons']:
        cellule_999(c, t)
        c.save(); secousse(c, t, 10)
        stag(c, t, regard=(0, -0.3), expression='content', tremble=True, gobelet=False, objet=None)
        scp999.dessiner(c, 540, 1920, 1.6, t=t*3, etire=0.3 + 0.2*math.sin(t*14), bras=0.7 + 0.3*math.sin(t*10), vibre=0.4)
        c.restore()
        text(c, TX['dix'], 820, 420, 64, YEL, fnt='Anton', stroke=8)
    elif t < TL['pause']:
        cellule_999(c, t)
        scp999.dessiner(c, 540, 1560, 1.3, t=t, etire=0.35*abs(math.sin(t*5)))
        bonbons(c, t, TL['bonbons'] + 0.2)
    elif t < TL['aspire']:
        cellule_999(c, t)
        q = t >= V['m8']
        stag(c, t, x=620, regard=(-0.7, 0.4) if q else (0, -0.2), expression='inquiet' if q else 'content', objet=None,
             sueur=V['m8'] + 0.8, clignements=(TL['pause'] + 1.0,))
        scp999.dessiner(c, 250, 1720, 1.15, t=t, bras=0.6*seg(t, V['m8'], TL['aspire'] + 0.3))
    elif t < TL['hyper']:
        cellule_999(c, t)
        aspire = t >= TL['slurp']
        stag(c, t, x=620, regard=(-0.8, 0.5), expression='bouche_o' if aspire else 'inquiet', objet=None, gobelet=not aspire)
        scp999.dessiner(c, 250, 1720, 1.15, t=t, bras=1.0 if not aspire else 0.3, etire=0.3 if aspire else 0)
        if aspire:
            u = eout(seg(t, TL['slurp'], TL['slurp'] + 0.4))
            c.save(); c.translate(300 - 50*u, 1300 + 250*u); c.rotate(2.5*u)
            c.set_source_rgba(1, 1, 1, 0.7); c.move_to(-40, -60); c.line_to(40, -60); c.line_to(32, 60); c.line_to(-32, 60); c.close_path(); c.fill()
            c.restore()
            c.set_source_rgba(0.35, 0.2, 0.08, 0.35*u); c.arc(250, 1620, 150, 0, 2*math.pi); c.fill()
    elif t < TL['trace']:
        cellule_999(c, t, f=flicker(t, 0.25, 0.6))
        if t < TL['sorti']:
            b = abs(math.sin(t*9))
            c.save(); secousse(c, t, 14)
            scp999.dessiner(c, 540 + 260*math.sin(t*4.5), 1600 - 500*b, 1.2, t=t*4, etire=-0.3 + 1.1*b, vibre=1.0)
            c.restore()
        else:
            u = seg(t, TL['sorti'], TL['sorti'] + 0.35)
            scp999.dessiner(c, 540 + 1300*u, 1600, 1.2, t=t*4, etire=-0.4)
            c.set_source_rgba(0.95, 0.55, 0.12, 0.7); c.rectangle(0, 1560, 540 + 1300*u, 40); c.fill()
            text(c, TX['zoom'], 540, 900, 150, col(YEL, a=1 - seg(t, TL['sorti'] + 0.4, TL['sorti'] + 1.0)), fnt='Anton', stroke=12)
    elif t < TL['blindee']:
        cctv(c, t, scene_trace, cam="CAM-12", lieu=TX['lieu'])
    elif t < TL['breche']:
        z = 1 + 0.5*eout(seg(t, TL['plaque'] - 0.2, TL['plaque'] + 0.2)) if t >= TL['plaque'] - 0.2 else 1.0
        c.save(); zoom(c, z, 540, 640)
        porte_blindee(c, t, "SCP-682", "KETER", tremble=18 if t >= TL['rire'] else 0, f=flicker(t, 0.3, 0.4) if t >= TL['silence'] else 1.0)
        c.restore()
        trace_sol(c, t, 0.25)
        if t >= TL['rire']:
            rouge(c, t)
            for i in range(3):
                if t >= TL['rire'] + 0.25*i:
                    text(c, TX['ha'], 300 + i*240, 1150 + 40*math.sin(t*8 + i), 120, col(YEL, a=0.9), fnt='Anton', stroke=10)
    elif t < TL['fin']:
        ecran_breche(c, t, TL['breche'], "SCP-682")
    else:
        ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['fiche'] <= t < TL['breche'] and not (TL['trace'] <= t < TL['blindee']): hud(c, t, JOUR, heure(t))
    if TL['couloir'] <= t < TL['trace']: jauge_survie(c, t, survie(t))
    C.flash(c, t); st.dessiner(c, t)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    b.tampon(TL['tampon'] + 0.03); bips(b, TL['talkie'] + 0.1, 3)
    b.grincement(TL['porte'] + 0.1, 1.0); montee(b, TL['saut'] - 1.2, 1.2); stinger(b, TL['saut']); boing(b, TL['saut'] + 0.1, 0.5)
    for k in range(6): boing(b, TL['chatouille'] + 0.3 + k*0.4, 0.25, 220 + 40*k)
    kk = np.arange(int(0.08*SR))/SR
    for k in range(7): b._add(b.sfx, np.sin(2*math.pi*(900 + 120*k)*kk)*0.3, TL['bonbons'] + 0.6 + k*0.18, 0.5)
    montee(b, TL['slurp'] - 1.5, 1.5, 0.3); stinger(b, TL['slurp'])
    for k in range(int((TL['sorti'] - TL['hyper'])/0.22)): boing(b, TL['hyper'] + k*0.22, 0.35, 260 + 60*(k % 4))
    stinger(b, TL['sorti'], 0.9)
    b.sirene(TL['trace'], TL['blindee'] - TL['trace'], 0.3)
    b.battement(TL['blindee'], n=int((TL['plaque'] - TL['blindee'])/0.6), ecart=0.6, g=0.6)
    montee(b, TL['plaque'] - 1.2, 1.2); stinger(b, TL['plaque'])
    b.battement(TL['silence'] + 0.2, n=max(1, int((TL['rire'] - TL['silence'])/0.5)), ecart=0.5, g=0.7)
    b.musique(debut=TL['arret'], fin=TL['silence'])
    stinger(b, TL['rire']); b.boum(TL['rire'] + 0.6, 0.9); b.boum(TL['rire'] + 1.3, 1.0)
    stinger(b, TL['breche'], 0.8); b.sirene(TL['breche'], TL['fin'] - TL['breche'])
    b.boum(TL['fin'], 0.8); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "JAMAIS DE CAFÉ…\nJAMAIS.", "en": "NEVER GIVE HIM\nCOFFEE…"}
T_ACCROCHE = -5.0      # image d'accroche dediee (porte du 682 descendue pour laisser la place au texte)

def dessin_acc(c, t):
    if t >= 0: return dessin(c, t)
    tt = TL['rire'] + 0.6
    c.set_source_rgba(*WALL); c.paint()
    c.save(); c.translate(0, 420); porte_blindee(c, tt, "SCP-682", "KETER", tremble=18); c.restore()
    rouge(c, tt)
    for i in range(3): text(c, TX['ha'], 300 + i*240, 1560 + 40*math.sin(tt*8 + i), 120, col(YEL, a=0.9), fnt='Anton', stroke=10)

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "DUREE", round(DUREE, 2))
    nom = f"jour02-scp999-{L}"
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['tampon'] + 0.5, TL['talkie'] + 2, TL['couloir'] + 1, TL['saut'] + 0.2,
                TL['calin'] + 1.5, TL['chatouille'] + 1, TL['bonbons'] + 1, V['m8'] + 1, TL['slurp'] + 0.4, TL['hyper'] + 1,
                TL['sorti'] + 0.2, TL['trace'] + 1.5, TL['plaque'] + 0.3, TL['rire'] + 0.5, TL['breche'] + 0.8, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin_acc, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst, coupe1=TL['arret'] + 0.6, coupe2=TL['fin']))

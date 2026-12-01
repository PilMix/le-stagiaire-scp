"""Jour 3 : SCP-914 « La Raffineuse » / « The Clockworks » — episode bilingue (SCP_LANGUE=fr|en).
Roulette « presque ! » -> fiche -> demo gauche/droite -> cadran -> regle -> talkie (liste des tests) -> stylo en 1:1 (violet)
-> cafe en FIN (le meilleur) -> badge en TRES FIN, hors liste (tension, camera de surveillance) -> cloche, porte qui
s'ouvre (coup) -> badge brulant « NIV. 5 » (coup) -> il glisse sur le cafe (coup) -> porte qui se referme sur lui (coup)
-> cle + cloche (coup) -> le cadran tourne tout seul jusqu'a TRES FIN (coup) -> écran de fin.
Usage : SCP_LANGUE=fr python3 jour03_scp914.py controle|video DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, subprocess, math, json
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque
from commun import *
from scp import scp914

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 3
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LA RAFFINEUSE", regle="AUCUN ÊTRE VIVANT DEDANS.", tampon="INTERDIT",
            talkie=["DE : SUPERVISEUR", "", "TESTS SCP-914 :", "1) STYLO - 1:1", "2) CAFÉ - FIN", "", "RIEN D'AUTRE.", "AUCUN ÊTRE VIVANT."],
            post=("TESTS 914", "1) stylo 1:1", "2) café FIN"), post_badge=("BADGE", "NIV. 0", "en TRÈS FIN ?"),
            badge1="STAGIAIRE", niv0="NIV. 0", niv5="NIV. 5", nivq="NIV. ?", ding="DING", clic="CLIC… CLIC…", lieu="SALLE 914"),
 'en': dict(surnom="THE CLOCKWORKS", regle="NO LIVING THING INSIDE.", tampon="FORBIDDEN",
            talkie=["FROM: SUPERVISOR", "", "SCP-914 TESTS:", "1) PEN - 1:1", "2) COFFEE - FINE", "", "NOTHING ELSE.", "NOTHING ALIVE."],
            post=("914 TESTS", "1) pen 1:1", "2) coffee FINE"), post_badge=("BADGE", "LVL 0", "on VERY FINE?"),
            badge1="INTERN", niv0="LVL 0", niv5="LVL 5", nivq="LVL ?", ding="DING", clic="CLICK… CLICK…", lieu="914 ROOM"),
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
TL['fiche'] = e + 0.25; TL['surnom'] = TL['fiche'] + 0.2; TL['classe'] = TL['fiche'] + 0.5; e = dire('l3', TL['classe'])
TL['demo'] = e + 0.3; e = dire('l4', TL['demo'] + 0.2)
TL['cadran'] = e + 0.3; e = dire('l5', TL['cadran'] + 0.1)
TL['regle'] = e + 0.2; e = dire('l6', TL['regle'] + 0.2); TL['tampon'] = e - 0.1
TL['talkie'] = e + 0.5; e = dire('m1', TL['talkie'] + 0.7)
TL['stylo'] = e + 0.4; e = dire('m2', TL['stylo'] + 0.2); TL['violet'] = V['m2'] + D['m2']*0.8
TL['cafe'] = e + 0.4; e = dire('m3', TL['cafe'] + 0.2)
TL['gout'] = e + 0.4; e = dire('m4', TL['gout'] + 0.2)
TL['badge'] = e + 0.5; e = dire('m5', TL['badge'] + 0.3)
TL['cctv'] = e + 0.3; e = dire('m6', TL['cctv'] + 0.2)
TL['cycle'] = e + 0.4; e = dire('m7', TL['cycle'] + 1.0); TL['ouvre'] = V['m7'] + D['m7']*0.7        # COUP 1
TL['niv5'] = e + 0.4; e = dire('m8', TL['niv5'] + 0.2); TL['cinq'] = V['m8'] + D['m8']*0.8           # COUP 2
TL['penche'] = e + 0.4; e = dire('m9', TL['penche'] + 0.2)
TL['glisse'] = e + 0.3; e = dire('m10', TL['glisse'] + 0.1); TL['chute'] = V['m10'] + D['m10']*0.2   # COUP 3
TL['ferme'] = e + 0.4; e = dire('m11', TL['ferme'] + 0.2); TL['clac'] = V['m11'] + D['m11']*0.85     # COUP 4
TL['dedans'] = e + 0.5; e = dire('m12', TL['dedans'] + 0.3)
TL['cle'] = V['m12'] + D['m12']*0.3; TL['ding'] = V['m12'] + D['m12']*0.75                          # COUP 5
TL['tourne'] = e + 0.4; e = dire('m13', TL['tourne'] + 0.3)
TL['tresfin'] = e + 0.5                                                                               # COUP 6
TL['fin'] = TL['tresfin'] + 2.0; e = dire('f1', TL['fin'] + 0.5)
DUREE = max(64.0, e + 1.8)
SURVIE = [(TL['talkie'], 99), (TL['badge'], 80), (TL['ouvre'], 60), (TL['chute'], 30), (TL['clac'], 12), (TL['ding'], 6),
          (TL['tresfin'], 1)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['ouvre'], 0.9), (TL['cinq'], 1.0), (TL['chute'], 0.8), (TL['clac'], 1.0), (TL['ding'], 0.8),
           (TL['tresfin'], 1.0)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-914", TX['surnom'], "SUR", lambda c, cx, fy: scp914.dessiner(c, cx, fy, 0.46), JOUR,
                           t_arret=TL['arret'], t_presque=TL['presque'])
fiche = Fiche("SCP-914", TX['surnom'], "SUR", TX['regle'], lambda c, cx, fy, s: scp914.dessiner(c, cx, fy, s*0.8),
              TL['fiche'], TL['surnom'], TL['classe'], TL['regle'], TL['tampon'], tampon=TX['tampon'], censure=False)
NUM = [("neuf cent quatorze", "SCP-914"), ("nine-fourteen", "SCP-914")]
st = SousTitres(surligner={"SCP", "PRESQUE", "ALMOST", "RAFFINEUSE", "CLOCKWORKS", "SÛR", "SAFE", "GAUCHE", "LEFT", "DROITE", "RIGHT",
                           "TRÈS", "VERY", "JAMAIS", "NEVER", "VIVANT", "LIVING", "LISTE", "LIST", "VIOLET", "PURPLE", "CAFÉ", "COFFEE",
                           "BADGE", "CLOCHE", "BELL", "BRÛLANT", "BURNING", "CINQ", "FIVE", "GLISSÉ", "SLIPPED", "REFERMÉE", "SLAMMED",
                           "CLÉ", "KEY", "CADRAN", "DIAL", "COMMENTAIRE", "COMMENTS", "?", "!"})
SP = {k: dict(v, texte=(v['texte'] if isinstance(v['texte'], str) else v['texte'][0]).replace("un pour un", "1:1")
              .replace("one to one", "1:1").replace("niveau cinq", "niveau 5").replace("level five", "level 5"))
      for k, v in SPECS.items() if k != 'blocs'}
sous_titres_auto(st, SP, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    m = 10*60 + 12 + int(max(0, t - TL['talkie'])*0.7)
    return f"{m // 60:02d}:{m % 60:02d}"

def salle(c, t, f=1.0):
    c.set_source_rgba(*col(WALL, k=f)); c.paint()
    c.set_source_rgba(*col(WALL2, k=f))
    for yy in range(260, 1300, 220): c.rectangle(0, yy, 1080, 10); c.fill()
    c.set_source_rgba(*col(hexc('11161f'), k=f)); c.rectangle(0, 1300, 1080, 700); c.fill()
    g = cairo.RadialGradient(540, 100, 20, 540, 600, 1200)
    g.add_color_stop_rgba(0, 1, 0.95, 0.85, 0.32*f); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()

def regl(t, a, b, de, vers): return de + (vers - de)*eout(seg(t, a, b))

def stylo(c, x, y, couleur, s=1.0, rot=-0.6):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*couleur); rrect(c, -110, -16, 190, 32, 10); c.fill()
    c.set_source_rgba(0.85, 0.85, 0.85, 1); c.move_to(80, -16); c.line_to(125, 0); c.line_to(80, 16); c.close_path(); c.fill()
    c.restore()

def badge_gros(c, t, x, y, texte, s=1.0, chaud=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.05*math.sin(t*3))
    if chaud > 0:
        g = cairo.RadialGradient(0, 0, 50, 0, 0, 380)
        g.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.5*chaud); g.add_color_stop_rgba(1, 1, 0.3, 0.1, 0); c.set_source(g); c.paint()
    def b(c, sh, a): rrect(c, -190, -120, 380, 240, 22); fillc(c, sh, YEL, a); c.fill()
    shadowed(c, b, 8, 10)
    c.set_source_rgba(*hexc('d9d2bd')); c.rectangle(-160, -90, 100, 120); c.fill()
    text(c, TX['badge1'], 45, -10, 50, INK, fnt='Archivo Black')
    text(c, texte, 45, 62, 46, RED if texte != TX['niv0'] else INK, fnt='DejaVu Sans Mono', bold=True)
    c.restore()

def stag(c, t, **kw):
    kw.setdefault('objet', 'photo'); kw.setdefault('objet_texte', TX['post']); stagiaire(c, t, **kw)

def scene_cctv(c, t):
    salle(c, t, 0.8)
    scp914.dessiner(c, 540, 1300, 1.12, t=t, reglage=regl(t, TL['cctv'] + 0.8, TL['cctv'] + 1.8, 3, 4))
    stagiaire_pied(c, t, 230, 1700, 0.55, 'debout', 'dos')

def scene(c, t):
    if t < TL['demo']:
        roulette.dessiner(c, t, titre=t < TL['fiche'], revelation=t < TL['fiche'])
        if t >= TL['fiche']:
            c.set_source_rgba(0, 0, 0, 0.6*eout(seg(t, TL['fiche'], TL['fiche'] + 0.4))); c.paint(); fiche.dessiner(c, t)
    elif t < TL['cadran']:
        salle(c, t)
        u = seg(t, V['l4'] + D['l4']*0.1, V['l4'] + D['l4']*0.4); v = seg(t, V['l4'] + D['l4']*0.65, V['l4'] + D['l4']*0.85)
        scp914.dessiner(c, 540, 1300, 1.12, t=t, porte_g=1 - u if u < 1 else 0, porte_d=v, tourne=0 < u and v < 1)
        if u < 1: c.set_source_rgba(*hexc('4a7bea')); rrect(c, 120 + 40*u, 1150, 90, 90, 10); c.fill()
        if v > 0: c.set_source_rgba(*hexc('f2c230')); c.save(); c.translate(925, 1195); c.rotate(math.pi/4); c.rectangle(-45, -45, 90, 90); c.restore(); c.fill()
    elif t < TL['regle']:
        salle(c, t, 0.7)
        r = clamp((t - V['l5'] - D['l5']*0.15)/(D['l5']*0.8))*4
        scp914.dessiner(c, 540, 1980, 3.2, t=t, reglage=r)
    elif t < TL['talkie']:
        c.set_source_rgba(*BG); c.paint(); c.set_source_rgba(0, 0, 0, 0.6); c.paint(); fiche.dessiner(c, t)
    elif t < TL['stylo']:
        salle(c, t); talkie(c, t, TL['talkie'], TX['talkie'], rouges=(6, 7))
    elif t < TL['cafe']:
        salle(c, t)
        ouv = seg(t, TL['violet'] - 0.4, TL['violet'])
        scp914.dessiner(c, 540, 1300, 1.12, t=t, reglage=2, porte_d=ouv, tourne=t < TL['violet'] - 0.4)
        stylo(c, 540, 380, hexc('4a7bea'), 1.4, 0)
        if t >= TL['violet']: stylo(c, 925, 1180, hexc('8a3cc8'), 0.7)
        text(c, "1:1", 540, 300, 80, YEL, fnt='Anton', stroke=8)
    elif t < TL['gout']:
        salle(c, t, 0.8)
        scp914.dessiner(c, 540, 1980, 3.2, t=t, reglage=regl(t, TL['cafe'] + 0.3, TL['cafe'] + 1.4, 2, 3))
    elif t < TL['badge']:
        salle(c, t)
        stag(c, t, regard=(0, -0.2), expression='content', objet=None, clignements=(TL['gout'] + 0.3, TL['gout'] + 0.45))
        for i in range(5):
            a = t*2 + i*1.26; text(c, "✦", 270 + 70*math.cos(a), 1420 + 50*math.sin(a), 46, YEL, fnt='DejaVu Sans Mono')
    elif t < TL['cctv']:
        salle(c, t)
        stag(c, t, regard=(0.6, 0.6), expression='inquiet', sueur=V['m5'] + 0.5, objet_texte=TX['post_badge'])
        badge_gros(c, t, 540, 420, TX['niv0'], s=0.9)
    elif t < TL['cycle']:
        cctv(c, t, scene_cctv, cam="CAM-02", lieu=TX['lieu'])
    elif t < TL['niv5']:
        salle(c, t, 0.85)
        ouv = seg(t, TL['ouvre'], TL['ouvre'] + 0.5)
        scp914.dessiner(c, 540, 1300, 1.12, t=t, reglage=4, porte_d=ouv, tourne=t < V['m7'] + D['m7']*0.4)
        if ouv > 0: c.set_source_rgba(1, 0.75, 0.3, 0.5*ouv); c.rectangle(830, 830, 190, 450); c.fill()
    elif t < TL['penche']:
        salle(c, t, 0.7)
        cinq = t >= TL['cinq']
        badge_gros(c, t, 540, 820, TX['niv5'] if cinq else TX['nivq'], s=1.6 if cinq else 1.3, chaud=1.0)
        for i in range(4):
            yy = 520 - ((t*120 + i*60) % 240)
            c.set_source_rgba(1, 0.8, 0.5, 0.4); c.set_line_width(6); c.move_to(420 + i*80, yy + 60)
            c.curve_to(400 + i*80, yy + 30, 440 + i*80, yy + 10, 420 + i*80, yy - 20); c.stroke()
    elif t < TL['ferme']:
        salle(c, t)
        scp914.dessiner(c, 540, 1300, 1.12, t=t, reglage=4, porte_g=1.0)
        c.set_source_rgba(*hexc('5a3218', 0.9)); c.save(); c.translate(260, 1350); c.scale(1, 0.18); c.arc(0, 0, 170, 0, 2*math.pi); c.restore(); c.fill()
        if t < TL['chute']:
            stagiaire_pied(c, t, 330, 1600, 0.6, 'debout', 'profil', 'inquiet', sens=-1)
        else:
            stagiaire_pied(c, t, 300, 1600, 0.6, 'chute', 'profil', 'bouche_o', sens=-1)
    elif t < TL['dedans']:
        c.set_source_rgba(*hexc('2b3136')); c.paint()
        stag(c, t, regard=(0.8, 0), expression='panique', tremble=True, sueur=TL['ferme'], gobelet=False, objet=None)
        u = eout(seg(t, V['m11'], TL['clac']))
        c.set_source_rgba(*hexc('9aa3a8')); c.rectangle(1080 - 1080*u, 0, 1080, 1920); c.fill()
        if t >= TL['clac']: c.set_source_rgba(0, 0, 0, 0.85); c.paint()
    elif t < TL['tourne']:
        c.set_source_rgba(0.01, 0.01, 0.02, 1); c.paint()
        c.set_source_rgba(1, 0.9, 0.6, 0.35); c.rectangle(0, 0, 14, 1920); c.fill()
        stag(c, t, x=520, regard=(-0.9, 0), expression='panique', tremble=True, sueur=TL['dedans'], gobelet=False, objet=None)
        obscurite(c, 60, 980, 700, 0.97)
        if TL['cle'] <= t < TL['ding']:
            text(c, TX['clic'], 540, 700, 90, col(BLANC, a=1 - seg(t, TL['cle'] + 0.6, TL['cle'] + 1.2)), fnt='Anton', stroke=10)
        if t >= TL['ding']: text(c, TX['ding'], 540, 520, 160, col(YEL, a=1 - seg(t, TL['ding'] + 0.3, TL['ding'] + 0.9)), fnt='Anton', stroke=12)
    elif t < TL['fin']:
        salle(c, t, 0.35)
        if t < TL['tresfin']:
            r = math.floor(regl(t, TL['tourne'] + 0.2, TL['tresfin'], 0, 4)*2)/2
        else: r = 4
        scp914.dessiner(c, 540, 1980, 3.2, t=t, reglage=r, tourne=t >= TL['tresfin'])
        obscurite(c, 540, 1280, 700, 0.85)
        if t >= TL['tresfin']: rouge(c, t, 0.7)
    else:
        ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    hors = TL['cctv'] <= t < TL['cycle'] or TL['regle'] <= t < TL['talkie']
    if TL['fiche'] <= t < TL['fin'] and not hors: hud(c, t, JOUR, heure(t))
    if TL['talkie'] <= t < TL['tourne'] and not hors and not (TL['niv5'] <= t < TL['penche']): c.save(); c.translate(985, 170); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    tictac(b, V['l4'] + D['l4']*0.4, V['l4'] + D['l4']*0.65); cloche(b, V['l4'] + D['l4']*0.65, 0.4)
    b.tics([V['l5'] + D['l5']*(0.15 + 0.2*k) for k in range(5)], 0.6)
    b.tampon(TL['tampon'] + 0.03); bips(b, TL['talkie'] + 0.1, 3)
    tictac(b, TL['stylo'] + 0.3, TL['violet'] - 0.4); cloche(b, TL['violet'] - 0.4, 0.4)
    b.tics([TL['cafe'] + 0.6, TL['cafe'] + 1.1], 0.6)
    montee(b, TL['cctv'], D['m6'] + 0.4, 0.2); b.tics([TL['cctv'] + 1.0, TL['cctv'] + 1.5], 0.6)
    tictac(b, TL['cycle'], V['m7'] + D['m7']*0.4, 0.2, 0.45); cloche(b, V['m7'] + 0.05, 0.7)
    montee(b, TL['ouvre'] - 1.0, 1.0); stinger(b, TL['ouvre'], 0.8)
    montee(b, TL['cinq'] - 1.2, 1.2); stinger(b, TL['cinq'])
    b.battement(TL['penche'], n=max(1, int((TL['chute'] - TL['penche'])/0.6)), ecart=0.6, g=0.5)
    b.tampon(TL['chute'] + 0.3, 1.0); stinger(b, TL['chute'], 0.6)
    montee(b, TL['clac'] - 1.0, 1.0); stinger(b, TL['clac']); b.tampon(TL['clac'], 1.0)
    b.tics([TL['cle'] + k*0.35 for k in range(4)], 0.8); cloche(b, TL['ding'], 0.9); stinger(b, TL['ding'], 0.6)
    b.battement(TL['dedans'], n=int((TL['tresfin'] - TL['dedans'])/0.5), ecart=0.5, g=0.7)
    b.tics([TL['tourne'] + 0.2 + k*(TL['tresfin'] - TL['tourne'] - 0.2)/8 for k in range(9)], 0.8)
    b.musique(debut=TL['arret'], fin=TL['dedans'])
    montee(b, TL['tresfin'] - 1.5, 1.5, 0.45); stinger(b, TL['tresfin']); tictac(b, TL['tresfin'] + 0.2, TL['fin'], 0.12, 0.5)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "JE SUIS DANS\nLA MACHINE…", "en": "I'M INSIDE\nTHE MACHINE…"}
T_ACCROCHE = TL['tresfin'] + 0.5

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "DUREE", round(DUREE, 2))
    nom = f"jour03-scp914-{L}"
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['classe'] + 1, TL['demo'] + 2, TL['cadran'] + 1.5, TL['tampon'] + 0.4,
                TL['talkie'] + 2, TL['violet'] + 0.3, TL['cafe'] + 1.5, TL['gout'] + 1, TL['badge'] + 0.8, TL['cctv'] + 1.2,
                TL['ouvre'] + 0.4, TL['cinq'] + 0.3, TL['chute'] + 0.4, TL['clac'] - 0.3, TL['ding'] + 0.3, TL['tresfin'] + 0.4,
                TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst, coupe1=TL['arret'] + 0.6, coupe2=TL['fin']))

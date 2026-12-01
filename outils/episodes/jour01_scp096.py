"""Jour 1 : SCP-096 « Le Timide » / « The Shy Guy » — episode bilingue (SCP_LANGUE=fr|en).
Roulette « presque ! » -> fiche -> talkie (capteur : ABSENT) -> salle de controle -> couloir 3D + jauge de survie
-> schema « comment on le confine » -> cellule a la lampe -> pieds dans le coin (coup) -> reparation -> la radio hurle
(coup) + cafe -> pieds disparus (coup) -> ombre derriere lui (coup) -> reflet dans le cafe (coup) -> « ça compte ? »
-> il pleure -> BRECHE -> écran de fin.
Usage : SCP_LANGUE=fr python3 jour01_scp096.py controle|video DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, subprocess, math, json
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque
from commun import *
from scp import scp096

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 1
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE TIMIDE", regle="NE JAMAIS VOIR SON VISAGE.", tampon="DANGER",
            talkie=["DE : SUPERVISEUR", "", "CELLULE 096 :", "CAPTEUR = ABSENT ?!", "", "VA VÉRIFIER.", "NE LÈVE PAS", "LES YEUX."],
            cri=["BZZZT !", "STAGIAIRE ?", "ÇA VA ?!"], capteurs="CAPTEURS PRESSION", present="096 : PRÉSENT",
            cameras="CAMÉRAS : INTERDITES", absent="096 : ABSENT ?", detresse="096 : DÉTRESSE", verifier="VÉRIFIER",
            evacuer="ÉVACUER", ecran_vide="CELLULE 096 : VIDE ?", lieu="AILE 096", schema="COMMENT ON LE CONFINE",
            cube="Cube d'acier 5 × 5 × 5 m", nocam="Aucune caméra", capt="Capteurs de pression", fiss="Fissures : 1×/semaine"),
 'en': dict(surnom="THE SHY GUY", regle="NEVER SEE ITS FACE.", tampon="DANGER",
            talkie=["FROM: SUPERVISOR", "", "CELL 096:", "SENSOR = EMPTY?!", "", "GO CHECK IT.", "KEEP YOUR EYES", "DOWN."],
            cri=["BZZZT!", "INTERN?", "YOU OK?!"], capteurs="PRESSURE SENSORS", present="096: PRESENT",
            cameras="CAMERAS: FORBIDDEN", absent="096: EMPTY?", detresse="096: DISTRESS", verifier="CHECK",
            evacuer="EVACUATE", ecran_vide="CELL 096: EMPTY?", lieu="096 WING", schema="HOW WE CONTAIN IT",
            cube="Steel cube 5 × 5 × 5 m", nocam="No cameras", capt="Pressure sensors", fiss="Crack check: weekly"),
}[L]

# ---------------------------------------------------------------- minutage (cale sur les voix)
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
e = dire('l3', TL['classe']); TL['regle'] = e + 0.2; e = dire('l4', TL['regle']); TL['tampon'] = e - 0.2
TL['detresse'] = e + 0.3; e = dire('l5', TL['detresse'])
TL['talkie'] = e + 0.4; e = dire('m1', TL['talkie'] + 0.6)
TL['salle'] = e + 0.3; e = dire('m2', TL['salle'] + 0.3); TL['absent'] = V['m2'] + D['m2']*0.8
TL['couloir'] = e + 0.35; e = dire('m3', TL['couloir'] + 0.3)
TL['schema'] = e + 0.4; e = dire('m4', TL['schema'] + 0.3)
TL['noir'] = e + 0.4; e = dire('m5', TL['noir'] + 0.4)
TL['balayage'] = e + 0.3; e = dire('m6', TL['balayage'] + 0.5); TL['pieds'] = V['m6'] + D['m6']*0.62
TL['peur'] = e + 0.3; e = dire('m7', TL['peur'] + 0.15)
TL['repare'] = e + 0.4; e = dire('m8', TL['repare'] + 0.3)
TL['bzzt'] = e + 1.0
TL['cafe'] = TL['bzzt'] + 1.4; e = dire('m9', TL['cafe'] + 0.1); TL['tombe'] = V['m9'] + D['m9']*0.7
TL['vide'] = e + 0.5; e = dire('m10', TL['vide'] + 0.5); TL['disparu'] = V['m10'] + D['m10']*0.6
TL['ombre'] = e + 0.4; e = dire('m11', TL['ombre'] + 0.4); TL['ombre_coup'] = e + 0.1
TL['flaque'] = e + 0.9; e = dire('m12', TL['flaque'] + 0.4); TL['reflet'] = V['m12'] + D['m12']*0.75
TL['question'] = e + 0.6; e = dire('q', TL['question'] + 0.3)
TL['silence'] = e + 0.2; e = dire('m13', TL['silence'] + 1.0)
TL['breche'] = e + 0.3
TL['fin'] = TL['breche'] + 2.0; e = dire('f1', TL['fin'] + 0.5)
DUREE = max(64.0, e + 1.8)
SURVIE = [(TL['couloir'], 80), (TL['noir'], 62), (TL['pieds'], 35), (TL['bzzt'], 28), (TL['disparu'], 18), (TL['ombre_coup'], 9),
          (TL['reflet'], 4), (TL['breche'], 1)]
def survie(t):
    v = 92
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['absent'], 0.5), (TL['pieds'], 1.0), (TL['bzzt'], 1.0), (TL['disparu'], 0.9),
           (TL['ombre_coup'], 1.0), (TL['reflet'], 1.0), (TL['breche'], 0.9)])
GLITCHS = C.glitchs([(TL['detresse'], TL['detresse'] + 0.2, 0.7), (TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-096", TX['surnom'], "EUCLIDE", lambda c, x, y: scp096.dessiner(c, x, y, 0.92), JOUR,
                           t_arret=TL['arret'], t_presque=TL['presque'])
fiche = Fiche("SCP-096", TX['surnom'], "EUCLIDE", TX['regle'], lambda c, cx, fy, s: scp096.dessiner(c, cx, fy, s),
              TL['fiche'], TL['surnom'], TL['classe'], TL['regle'], TL['tampon'])
NUM = [("quatre-vingt-seize", "SCP-096"), ("ninety-six", "SCP-096")]
st = SousTitres(surligner={"SCP", "PRESQUE", "ALMOST", "TIMIDE", "SHY", "GUY", "EUCLIDE", "EUCLID", "JAMAIS", "NEVER", "VISAGE",
                           "FACE", "PHOTO", "VIDE", "EMPTY", "PIEDS", "FEET", "REGARDE", "LOOK", "RADIO", "CAFÉ", "COFFEE", "OMBRE",
                           "SHADOW", "REFLET", "REFLECTION", "COMPTE", "COUNT", "PLEURER", "CRYING", "COMMENTAIRE", "COMMENTS", "?", "!"})
sous_titres_auto(st, SPECS, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    m = 57 + int(max(0, t - TL['talkie'])*0.5)
    return f"{8 + m // 60:02d}:{m % 60:02d}"

ACIER, ACIER2 = hexc('3b4452'), hexc('2c3440')

def cellule_fond(c, t, f=1.0, rouge=False):
    """Interieur du cube d'acier 5x5x5 m : plaques rivetees, sol, lumiere du plafond."""
    c.set_source_rgba(*col(ACIER2, k=f)); c.paint()
    for i in range(5):
        for j in range(5):
            x, y = -30 + i*230, 120 + j*230
            c.set_source_rgba(*col(ACIER, k=f*(0.92 + 0.08*((i+j) % 2)))); c.rectangle(x+6, y+6, 218, 218); c.fill()
            c.set_source_rgba(*col(hexc('5b6575'), k=f))
            for rx, ry in ((18, 18), (206, 18), (18, 206), (206, 206)): c.arc(x+rx, y+ry, 7, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*col(hexc('1d232c'), k=f)); c.rectangle(0, 1290, 1080, 700); c.fill()
    c.set_source_rgba(*col(hexc('4a5363'), k=f)); c.rectangle(0, 1280, 1080, 14); c.fill()
    g = cairo.RadialGradient(540, 80, 20, 540, 500, 1200)
    g.add_color_stop_rgba(0, 1, 0.96, 0.85, 0.30*f); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()
    if rouge: c.set_source_rgba(0.9, 0.05, 0.1, 0.30 + 0.18*math.sin(t*14)); c.paint()

def capteurs(c, t, x, y, etat='present', echelle=1.0):
    """Ecran des capteurs de pression (pas de camera dans la cellule). etat : present / absent / repare / detresse."""
    c.save(); c.translate(x, y); c.scale(echelle, echelle)
    def boite(c, sh, a): rrect(c, 0, 0, 420, 190, 14); fillc(c, sh, hexc('111418'), a); c.fill()
    shadowed(c, boite, 6, 8)
    alerte = etat in ('absent', 'detresse')
    c.set_source_rgba(*(hexc('3a0a10') if alerte else hexc('0d2a17'))); rrect(c, 16, 16, 388, 158, 8); c.fill()
    vert = RED if alerte else hexc('5cff8a')
    text(c, TX["capteurs"], 30, 62, 26, vert, fnt='DejaVu Sans Mono', align='l', bold=True)
    if etat == 'present' or etat == 'repare':
        text(c, TX["present"], 30, 112, 34, vert, fnt='DejaVu Sans Mono', align='l', bold=True)
        text(c, TX["cameras"], 30, 154, 24, col(vert, a=0.8), fnt='DejaVu Sans Mono', align='l')
    elif int(t*4) % 2 == 0:
        text(c, (TX["absent"] if etat == 'absent' else TX["detresse"]), 30, 112, 34, vert, fnt='DejaVu Sans Mono', align='l', bold=True)
        text(c, TX["verifier"] if etat == 'absent' else TX["evacuer"], 30, 156, 30, vert, fnt='DejaVu Sans Mono', align='l', bold=True)
    c.restore()

def pieds_096(c, t, x=700, sol=1300, s=2.6, flaque=0.0, reflet=0.0, flaque_x=430):
    """Gros plan au sol : longs pieds pales de 096 (on ne voit que le bas des jambes) + flaque de cafe + reflet."""
    if flaque > 0:
        c.save(); c.translate(flaque_x, sol + 60); c.scale(1, 0.2); c.arc(0, 0, 70 + 380*flaque, 0, 2*math.pi); c.restore()
        c.set_source_rgba(*hexc('5a3218', 0.95)); c.fill()
    if reflet > 0:   # reflet tremblant dans la flaque : une forme pale et floue, sans aucun trait
        c.save(); c.translate(flaque_x + 40, sol + 60); c.scale(1, 0.2); c.arc(0, 0, 400, 0, 2*math.pi); c.restore()
        c.save(); c.clip()
        for k in range(6):
            w = math.sin(t*9 + k)*12
            c.set_source_rgba(0.88, 0.86, 0.8, 0.13*reflet)
            c.save(); c.translate(flaque_x + 60 + w, sol + 75 + k*3); c.scale(1.6, 0.4); c.arc(0, 0, 80 - k*7, 0, 2*math.pi); c.restore(); c.fill()
        c.restore()
    if x is not None:
        c.save(); c.rectangle(0, 0, 1080, sol + 40); c.clip(); scp096.dessiner(c, x, sol + 20, s); c.restore()

def ombre_096(c, t, u, x=560, sol=1420, bras=0.0):
    """Ombre portee de 096 sur le mur derriere le stagiaire (jamais son visage) : silhouette noire etiree qui grandit.
    u : 0 -> 1 elle monte ; bras : 0 -> 1 les longs bras s'ouvrent au-dessus de lui."""
    if u <= 0: return
    c.save(); c.push_group()
    c.translate(x, sol + (1 - eout(u))*900); c.scale(1.3, 1.3 + 0.06*math.sin(t*3))
    scp096.dessiner(c, 0, 0, 1.0, covered=bras < 0.5)
    if bras > 0:   # bras demesures qui se levent
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(34); c.set_source_rgba(1, 1, 1, 1)
        for side in (-1, 1):
            a = -0.4 - 0.9*eout(bras)
            c.set_line_width(40); c.move_to(side*50, -650); c.line_to(side*(50 + 330*math.cos(a)), -650 + 330*math.sin(a)); c.stroke()
            ex, ey = side*(50 + 330*math.cos(a)), -650 + 330*math.sin(a)
            for k in range(4):
                c.set_line_width(16); c.move_to(ex, ey); c.line_to(ex + side*(30 + k*12), ey - 90 + k*25); c.stroke()
    pat = c.pop_group(); c.set_source_rgba(0.02, 0.0, 0.02, 0.78); c.mask(pat); c.restore()


def stag(c, t, **kw):
    kw.setdefault('objet', None); stagiaire(c, t, **kw)

def flux_capteur(c, t, w, h):
    c.set_source_rgba(*hexc('3a0a10')); c.rectangle(0, 0, w, h); c.fill()
    if int(t*3) % 2 == 0: text(c, TX['ecran_vide'], w/2, h/2 + 14, 34, RED, fnt='DejaVu Sans Mono', bold=True)
def flux_couloir(c, t, w, h):
    c.save(); c.scale(w/1080, h/1920); couloir_3d(c, t, avance=t*0.5); c.restore()

def scene(c, t):
    if t < TL['talkie']:
        roulette.dessiner(c, t, titre=t < TL['fiche'], revelation=t < TL['fiche'])
        if t >= TL['fiche']:
            c.set_source_rgba(0, 0, 0, 0.6*eout(seg(t, TL['fiche'], TL['fiche'] + 0.4))); c.paint()
            c.save()
            if t >= TL['detresse']: c.translate(6*math.sin(t*50), 0)
            fiche.dessiner(c, t); c.restore()
    elif t < TL['salle']:
        couloir_3d(c, t, avance=0.3)
        talkie(c, t, TL['talkie'], TX['talkie'], rouges=(3, 6, 7))
    elif t < TL['couloir']:
        salle_controle(c, t, flux=(flux_couloir, flux_capteur, flux_couloir, flux_capteur), alarme=t >= TL['absent'])
        stagiaire_pied(c, t, 540, 1900, 0.75, 'debout', 'dos')
    elif t < TL['schema']:
        u = seg(t, TL['couloir'], TL['schema']); f = flicker(t, 0.08 + 0.2*u, 0.35)
        couloir_3d(c, t, avance=(t - TL['couloir'])*1.6, f=f)
        stagiaire_pied(c, t, 430, 1720, 0.85, 'marche', 'profil', 'inquiet', objet='lampe', sueur=u > 0.5, vitesse=0.8)
    elif t < TL['noir']:
        schema(c, t, TL['schema'] + 0.1, TX['schema'], [
            ('rect', (120, 80, 760, 760), (TX['cube'], 120, 80)),
            ('rect', (400, 330, 200, 300), None),
            ('cercle', (500, 230, 46), (TX['nocam'], 500, 230)),
            ('ligne', (140, 820, 860, 820), (TX['capt'], 760, 800)),
            ('ligne', (60, 920, 940, 920), (TX['fiss'], 940, 920))], "SCP-096 · CC BY-SA 3.0")
    elif t < TL['balayage']:
        cellule_fond(c, t, f=0.5)
        stag(c, t, regard=(0, 0.95), expression='inquiet', clignements=(V['m5'] + 0.8,))
        obscurite(c, 540, 1150, 620 + 15*math.sin(t*2))
    elif t < TL['repare']:
        cellule_fond(c, t, f=0.6)
        if t >= TL['peur']:
            cellule_fond(c, t, f=0.45); z = 1 + 0.25*seg(t, TL['peur'], TL['repare'])
            c.save(); zoom(c, z, 540, 980)
            stag(c, t, regard=(0, 1.0), expression='panique', tremble=True, sueur=TL['peur'])
            c.restore(); obscurite(c, 540, 1100, 700)
        else:
            pieds_096(c, t, x=760)
            obscurite(c, 260 + 460*eout(seg(t, TL['balayage'], TL['pieds'])), 1230, 330)
    elif t < TL['cafe']:
        cellule_fond(c, t, f=0.5)
        if t < TL['bzzt']:
            fixe = t >= V['m8'] + D['m8']*0.8
            capteurs(c, t, 160, 380, 'repare' if fixe else 'absent', 1.8)
            stag(c, t, y=180, regard=(0.2, -0.3), expression='inquiet', clignements=(V['m8'] + 0.5,), gobelet=True)
            obscurite(c, 540, 900, 760)
        else:
            talkie(c, t, TL['bzzt'] - 0.4, TX['cri'], cri=True)
    elif t < TL['vide']:
        cellule_fond(c, t, f=0.55)
        stag(c, t, y=-30 if t < TL['cafe'] + 0.3 else 0, regard=(0, 0.6), expression='bouche_o', tremble=t < TL['cafe'] + 0.6,
             gobelet_tombe=TL['tombe'])
        obscurite(c, 540, 1100, 720)
    elif t < TL['ombre']:
        cellule_fond(c, t, f=0.6)
        pieds_096(c, t, x=None, flaque=0.5 + 0.5*seg(t, TL['vide'], TL['ombre']))
        obscurite(c, 430 + 330*eout(seg(t, TL['vide'] + 0.4, TL['disparu'])), 1230, 330)
    elif t < TL['flaque']:
        cellule_fond(c, t, f=0.65)
        ombre_096(c, t, seg(t, V['m11'] + 0.4, TL['ombre_coup']), bras=seg(t, TL['ombre_coup'], TL['ombre_coup'] + 0.4))
        stag(c, t, regard=(0, 0.9), expression='panique' if t >= TL['ombre_coup'] else 'inquiet', tremble=t >= V['m11'] + 1.0,
             sueur=TL['ombre'], gobelet=False)
        obscurite(c, 540, 1050, 900, noir=0.8)
    elif t < TL['question']:
        cellule_fond(c, t, f=flicker(t, 0.12, 0.5))
        c.save(); zoom(c, 1 + 0.18*seg(t, TL['flaque'], TL['question']), 500, 1360)
        pieds_096(c, t, x=None, flaque=1.0, reflet=eout(seg(t, TL['reflet'] - 0.2, TL['reflet'] + 0.3)))
        c.restore(); obscurite(c, 470, 1330, 520)
    elif t < TL['breche']:
        f = flicker(t, 0.35, 0.25) if t >= TL['silence'] else 0.55
        cellule_fond(c, t, f=f)
        capteurs(c, t, 600, 260, 'present')
        c.save(); zoom(c, 1 + 0.3*seg(t, TL['question'], TL['breche']), 540, 980)
        stag(c, t, regard=(0, 0.9), expression='panique' if t >= TL['silence'] else 'bouche_o', tremble=t >= TL['silence'],
             sueur=TL['question'], gobelet=False)
        c.restore(); obscurite(c, 540, 1000, 820, noir=0.7)
    elif t < TL['fin']:
        ecran_breche(c, t, TL['breche'], "SCP-096")
    else:
        ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['fiche'] <= t < TL['breche'] and not (TL['schema'] <= t < TL['noir']): hud(c, t, JOUR, heure(t))
    if TL['couloir'] <= t < TL['breche'] and not (TL['schema'] <= t < TL['noir']) and not (TL['bzzt'] <= t < TL['cafe']):
        jauge_survie(c, t, survie(t))
    C.flash(c, t); st.dessiner(c, t)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    b.tampon(TL['tampon'] + 0.03); bips(b, TL['talkie'] + 0.1, 3); stinger(b, TL['absent'], 0.5)
    b.battement(TL['couloir'] + 0.5, n=int((TL['schema'] - TL['couloir'] - 0.5)/0.6), ecart=0.6, g=0.45)
    b.tampon(TL['schema'] + 0.1, 0.5); b.grincement(TL['noir'], 1.0)
    montee(b, TL['pieds'] - 1.4, 1.4); stinger(b, TL['pieds'])
    b.battement(TL['peur'], n=int((TL['bzzt'] - TL['peur'])/0.6), ecart=0.6, g=0.55)
    bips(b, TL['bzzt'], 8, 0.6); stinger(b, TL['bzzt']); b.tampon(TL['tombe'] + 0.4, 1.0)
    montee(b, TL['disparu'] - 1.2, 1.2); stinger(b, TL['disparu'], 0.9)
    montee(b, TL['ombre_coup'] - 2.0, 2.0, 0.4); stinger(b, TL['ombre_coup'])
    montee(b, TL['reflet'] - 1.2, 1.2); stinger(b, TL['reflet'])
    b.battement(TL['question'], n=int((TL['breche'] - TL['question'])/0.5), ecart=0.5, g=0.7)
    b.musique(debut=TL['arret'], fin=TL['silence'])
    stinger(b, TL['breche'], 0.8); b.sirene(TL['breche'], TL['fin'] - TL['breche'])
    b.boum(TL['fin'], 0.8); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "IL ÉTAIT\nDERRIÈRE MOI…", "en": "IT WAS RIGHT\nBEHIND ME…"}
T_ACCROCHE = TL['ombre_coup'] + 0.45

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "DUREE", round(DUREE, 2))
    nom = f"jour01-scp096-{L}"
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['tampon'] + 0.5, TL['talkie'] + 2, TL['absent'] + 0.3, TL['couloir'] + 1.5,
                TL['schema'] + 2.5, TL['noir'] + 1.2, TL['pieds'] + 0.3, TL['repare'] + 1.2, TL['bzzt'] + 0.4, TL['tombe'] + 0.2,
                TL['disparu'] + 0.3, TL['ombre_coup'] + 0.5, TL['reflet'] + 0.5, TL['silence'] + 1, TL['breche'] + 0.8, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst, coupe1=TL['arret'] + 0.6, coupe2=TL['fin']))

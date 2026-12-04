"""Jour 6 : SCP-3008 « Le Magasin Infini » / « The Infinite Store » — episode bilingue (SCP_LANGUE=fr|en), version courte
(test de duree : jour pair, 45-50 s). Decors differents des Jours 4-5 (ni schema, carnet, ascenseur, cellule, CCTV,
salle de controle) : Roulette « presque » -> facade d'un magasin de meubles (sans marque) : il entre, la porte disparait
(coup) -> rayon : un employe sans visage salue (jour) puis la nuit tombe (coup) -> regle : l'ampoule s'eteint -> post-it
du superviseur (« 1 chaise ») -> rayon infini en travelling, panneaux SORTIE contradictoires, +3 H -> annonce « le magasin
est ferme », les lumieres s'eteignent rangee par rangee (coup) -> dans l'armoire : cafe renverse (coup) -> dehors : le cafe
coule sous la porte, des pas -> dans l'armoire : la porte s'entrouvre, une tete sans visage dans la fente (coup)
-> BRECHE -> ecran de fin. Rien de gore : on ne montre rien d'autre que la tete lisse.
Usage : SCP_LANGUE=fr python3 jour06_scp3008.py controle|video|miniature DOSSIER_VOIX REPLIQUES.json
"""
import sys, os, math, json, random
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI)); sys.path.insert(0, ICI)
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, SR
from commun import *
from scp import scp3008

L = langue_env(); choisir_langue(L)
import assets as _assets; _assets.LANGUE = L
VOIX = sys.argv[2]; SPECS = json.load(open(sys.argv[3]))
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR = 6
D = charger_voix(VOIX)
TX = {
 'fr': dict(surnom="LE MAGASIN INFINI", enseigne="MEUBLES", jour="LE JOUR", nuit="LA NUIT",
            regle1="RÈGLE POUR SURVIVRE :", regle2="QUAND LA LUMIÈRE", regle3="S'ÉTEINT,", regle4="CACHE-TOI.",
            postit=["1 CHAISE.", "UNE SEULE.", "RETOUR AVANT", "LA FERMETURE !"], signe="— le superviseur",
            sortie="SORTIE", plus3="+3 H", annonce=["LE MAGASIN EST FERMÉ.", "VEUILLEZ QUITTER", "LE BÂTIMENT."],
            chaise="CHAISE"),
 'en': dict(surnom="THE INFINITE STORE", enseigne="FURNITURE", jour="BY DAY", nuit="BY NIGHT",
            regle1="HOW TO SURVIVE:", regle2="WHEN THE LIGHTS", regle3="GO OUT,", regle4="HIDE.",
            postit=["1 CHAIR.", "JUST ONE.", "BE BACK BEFORE", "CLOSING TIME!"], signe="— the supervisor",
            sortie="EXIT", plus3="+3 H", annonce=["THE STORE IS NOW CLOSED.", "PLEASE EXIT", "THE BUILDING."],
            chaise="CHAIR"),
}[L]

V, TL = {}, {}
def dire(k, at): V[k] = at; return at + D[k]
e = dire('l1', 0.3); TL['presque'] = e + 0.1
e = dire('p1', TL['presque'] + 0.7); TL['arret'] = max(TL['presque'] + 1.5, e + 0.2)      # 0,7 s de silence sur la case cafe
e = dire('l2', TL['arret'] + 0.25)
TL['facade'] = e + 0.2; e = dire('l3', TL['facade'] + 0.15)
TL['ouvre'] = V['l3'] + D['l3']*0.3; TL['entre'] = V['l3'] + D['l3']*0.62; TL['disparait'] = V['l3'] + D['l3']*0.8   # COUP 1
TL['employe'] = e + 0.2; e = dire('l4', TL['employe'] + 0.15)
TL['salut'] = V['l4'] + D['l4']*0.4; TL['nuit'] = V['l4'] + D['l4']*0.68                                          # COUP 2
TL['regle'] = e + 0.25; e = dire('l5', TL['regle'] + 0.15); TL['clic'] = V['l5'] + D['l5']*0.62
TL['postit'] = e + 0.25; e = dire('m1', TL['postit'] + 0.25)
TL['rayon'] = e + 0.2; e = dire('m2', TL['rayon'] + 0.15); TL['plus3'] = V['m2'] + D['m2']*0.3
TL['annonce'] = e + 0.2; e = dire('m3', TL['annonce'] + 0.2); TL['extinction'] = V['m3'] + D['m3']*0.55          # COUP 3
TL['noir'] = TL['extinction'] + 1.1
TL['armoire'] = e + 0.25; e = dire('m4', TL['armoire'] + 0.15); TL['renverse'] = V['m4'] + D['m4']*0.55          # COUP 4
TL['dehors'] = TL['renverse'] + 0.55
e = dire('m5', e + 0.3); TL['pas'] = V['m5'] + 0.05; TL['stop'] = V['m5'] + D['m5']*0.62
TL['fente'] = V['m5'] + D['m5']*0.78                                                                              # COUP 5
T_ACCROCHE = e + 0.35                       # tete sans visage dans la fente, sans sous-titre
TL['breche'] = e + 0.6; TL['fin'] = TL['breche'] + 1.2
e = dire('f1', TL['fin'] + 0.35)
DUREE = e + 1.3
SURVIE = [(TL['postit'], 94), (TL['plus3'], 71), (TL['annonce'], 52), (TL['extinction'], 30), (TL['armoire'], 24),
          (TL['renverse'], 11), (TL['stop'], 6), (TL['fente'], 1)]
def survie(t):
    v = 99
    for a, x in SURVIE:
        if t >= a: v = x
    return v

C = Coups([(TL['arret'], 0.6), (TL['disparait'], 0.7), (TL['nuit'], 0.7), (TL['clic'], 0.4), (TL['extinction'] + 0.9, 0.6),
           (TL['renverse'], 0.5), (TL['fente'], 1.0), (TL['breche'], 0.8)])
GLITCHS = C.glitchs([(TL['fin'] - 0.05, TL['fin'] + 0.2, 1.0)])

roulette = RoulettePresque("SCP-3008", TX['surnom'], "EUCLIDE", lambda c, cx, fy: scp3008.dessiner(c, cx, fy, 0.68), JOUR,
                           t_arret=TL['arret'], t_presque=TL['presque'])
NUM = [("trois mille huit", "SCP-3008"), ("thirty-oh-eight", "SCP-3008")]
st = SousTitres(surligner={"SCP", "PRESQUE", "ALMOST", "INFINI", "INFINITE", "EUCLIDE", "EUCLID", "SORTIE", "EXIT", "DISPARAÎT.",
                           "DISAPPEARS.", "VISAGE.", "FACES.", "NUIT…", "NIGHT…", "LUMIÈRE", "LIGHTS", "CACHE-TOI.", "HIDE.",
                           "CHAISE.", "CHAIR.", "SEULE.", "ONE.", "FERMÉ.", "CLOSED.", "ARMOIRE.", "WARDROBE.", "CAFÉ", "COFFEE",
                           "PAS…", "FOOTSTEPS…", "DEVANT.", "COMMENTAIRE.", "COMMENTS.", "?", "!"})
sous_titres_auto(st, {k: v for k, v in SPECS.items() if k != 'blocs'}, VOIX, V, NUM, sauf=('l2',))

def heure(t):
    if t < TL['rayon']: m = 17*60 + 52 + int(max(0, t - TL['facade'])*0.3)
    elif t < TL['plus3']: m = 17*60 + 58
    elif t < TL['annonce']: m = 20*60 + 58
    else: m = 21*60 + int(max(0, t - TL['annonce'])*0.5)
    return f"{(m // 60) % 24:02d}:{m % 60:02d}"

# ---------------------------------------------------------------- elements propres a l'episode
CARTON, CARTON2, RACK, BOIS, BOIS2, CAFE = hexc('b08a5a'), hexc('8f6c42'), hexc('c0602a'), hexc('8a5a34'), hexc('5e3b20'), hexc('5a3218')
VERT_SORTIE = hexc('1f9a4c')

def _h(*a):
    return random.Random(hash(a) & 0xffffffff).random()

def rayon(c, t, avance=0.0, f=1.0, zoff=None, panneaux=True, eteint=0.16):
    """Allee du magasin infini en perspective : racks orange, cartons a plat, plafonniers. zoff : les plafonniers
    plus loin que zoff (m) sont eteints (zoff qui diminue = extinction du fond vers la camera)."""
    vx, vy = 540, 780
    def proj(x, y, z):
        k = 520/max(z, 0.2); return vx + x*k, vy + (1.5 - y)*k
    def quad(p, coul):
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(*coul); c.fill()
    lum = (lambda z: 1.0) if zoff is None else (lambda z: 1.0 if z < zoff else eteint)
    c.set_source_rgba(*col(hexc('0c0d10'), k=1)); c.paint()
    Wd, Hh = 2.2, 4.2
    ia = int(math.floor(avance))
    for i in range(34, -1, -1):
        z0 = i - (avance % 1.0) + 0.3; z1 = z0 + 1.0
        if z1 <= 0.31: continue
        z0 = max(z0, 0.31)
        sh = f*clamp(1.45 - z0/20)*lum(z0)
        quad([proj(-Wd, 0, z0), proj(Wd, 0, z0), proj(Wd, 0, z1), proj(-Wd, 0, z1)], col(hexc('8d8a82'), k=sh*(0.9 if (i + ia) % 2 else 0.8)))
        quad([proj(-Wd, Hh, z0), proj(Wd, Hh, z0), proj(Wd, Hh, z1), proj(-Wd, Hh, z1)], col(hexc('25272b'), k=sh))
        for sx in (-Wd, Wd):
            quad([proj(sx, 0, z0), proj(sx, Hh, z0), proj(sx, Hh, z1), proj(sx, 0, z1)], col(hexc('3a3f48'), k=sh))
            for lv, (y0, y1) in enumerate(((0.12, 1.25), (1.35, 2.45), (2.55, 3.6))):
                if _h(i + ia, lv, sx) < 0.8:
                    hh = y0 + (y1 - y0)*(0.55 + 0.4*_h(i + ia, lv, sx, 1))
                    cc = CARTON if _h(i + ia, lv, sx, 2) < 0.6 else CARTON2
                    quad([proj(sx, y0, z0 + 0.06), proj(sx, hh, z0 + 0.06), proj(sx, hh, z1 - 0.06), proj(sx, y0, z1 - 0.06)], col(cc, k=sh*1.1))
                quad([proj(sx, y0 - 0.1, z0), proj(sx, y0, z0), proj(sx, y0, z1), proj(sx, y0 - 0.1, z1)], col(RACK, k=sh*0.9))
            quad([proj(sx, 0, z0), proj(sx, Hh, z0), proj(sx*0.97, Hh, z0 + 0.08), proj(sx*0.97, 0, z0 + 0.08)], col(RACK, k=sh))
    for j in range(17, -1, -1):          # plafonniers + flaques de lumiere au sol
        z = j*2.0 + 1.0 - (avance % 2.0)
        if z < 0.5: continue
        on = lum(z) >= 1.0
        a, b = proj(-0.5, Hh - 0.05, z), proj(0.5, Hh - 0.05, z + 0.35)
        c.rectangle(a[0], a[1], b[0] - a[0], max(2, b[1] - a[1]))
        c.set_source_rgba(*((1, 0.97, 0.88, 0.95*f*clamp(1.3 - z/34)) if on else (0.2, 0.2, 0.22, 1))); c.fill()
        if on:
            p0 = proj(0, 0, z + 0.2); k = 520/(z + 0.2)
            c.save(); c.translate(*p0); c.scale(1, 0.25); c.arc(0, 0, 1.3*k, 0, 2*math.pi); c.restore()
            c.set_source_rgba(1, 0.97, 0.85, 0.10*f*clamp(1.3 - z/30)); c.fill()
    if panneaux:                          # panneaux SORTIE contradictoires (gag)
        for j, fl in ((0, "→"), (1, "←"), (2, "↑"), (3, "↓")):
            z = j*9.0 + 5.0 - (avance % 36.0)
            if z < 0.8: z += 36.0
            px, py = proj(0, Hh - 0.6, z); k = 520/z
            if k < 14: continue
            c.save(); c.translate(px, py); c.scale(k/120, k/120)
            c.set_source_rgba(0.1, 0.1, 0.1, 1); c.rectangle(-2, -120, 4, 70); c.fill()
            c.set_source_rgba(*col(VERT_SORTIE, k=clamp(1.4 - z/30)*max(lum(z), 0.5))); rrect(c, -170, -55, 340, 95, 10); c.fill()
            text(c, f"{TX['sortie']} {fl}", 0, 18, 48, col(BLANC, a=clamp(1.4 - z/30)), fnt='DejaVu Sans Mono', bold=True)
            c.restore()
    g = cairo.RadialGradient(vx, vy, 10, vx, vy, 280); g.add_color_stop_rgba(0, 0, 0, 0, 0.97); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()

def chaise(c, x, y, s=1.0, a=0.0):
    """Petite chaise en bois (pieds en (x, y))."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    def ch(c, sh, al):
        for px in (-80, 70): c.rectangle(px, -170, 14, 170); fillc(c, sh, BOIS2, al); c.fill()
        c.rectangle(-90, -190, 180, 26); fillc(c, sh, BOIS, al); c.fill()
        for px in (-84, 70): c.rectangle(px, -400, 14, 215); fillc(c, sh, BOIS2, al); c.fill()
        for py in (-390, -330): c.rectangle(-84, py, 168, 22); fillc(c, sh, BOIS, al); c.fill()
    shadowed(c, ch, 5, 6)
    c.restore()

def facade(c, t, ouverture=0.0):
    """Magasin de meubles generique (aucune marque) : grand hangar gris, enseigne rouge « MEUBLES », portes vitrees."""
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, *hexc('2c3440')[:3], 1); g.add_color_stop_rgba(1, *hexc('7b8492')[:3], 1)
    c.set_source(g); c.paint()
    c.set_source_rgba(*hexc('34373c')); c.rectangle(0, 1250, 1080, 670); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8)
    for k in range(-4, 5):
        c.move_to(540 + k*60, 1250); c.line_to(540 + k*330, 1920); c.stroke()
    def bat(c, sh, a): c.rectangle(-60, 430, 1200, 820); fillc(c, sh, hexc('5d636d'), a); c.fill()
    shadowed(c, bat, 0, 14, 0.4)
    c.set_source_rgba(0, 0, 0, 0.18)
    for k in range(0, 1080, 90): c.rectangle(k, 430, 6, 820); c.fill()
    c.save(); c.translate(540, 600)
    c.set_source_rgba(*hexc('b3202c')); rrect(c, -390, -80, 780, 150, 14); c.fill()
    text(c, TX['enseigne'], 0, 40, 110 if len(TX['enseigne']) <= 7 else 96, BLANC, fnt='Anton'); c.restore()
    x0, x1, y0, y1 = 380, 700, 900, 1250
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, 1, 0.92, 0.7, 1); g.add_color_stop_rgba(1, 1, 0.85, 0.55, 1)
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    o = eout(clamp(ouverture))*(x1 - x0)/2*0.95
    for (a, b) in ((x0, 540 - o), (540 + o, x1)):
        if b - a < 2: continue
        c.rectangle(a, y0, b - a, y1 - y0); c.set_source_rgba(0.75, 0.85, 0.95, 0.55); c.fill()
        c.set_source_rgba(0.2, 0.22, 0.25, 1); c.set_line_width(8); c.rectangle(a, y0, b - a, y1 - y0); c.stroke()
    c.set_source_rgba(0.2, 0.22, 0.25, 1); c.rectangle(x0 - 20, y0 - 30, x1 - x0 + 40, 30); c.fill()
    g = cairo.RadialGradient(540, 1250, 20, 540, 1300, 520); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.35); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    c.set_source(g); c.paint()

def scene_facade(c, t):
    if t < TL['disparait']:
        facade(c, t, seg(t, TL['ouvre'], TL['ouvre'] + 0.6))
        u = seg(t, TL['facade'], TL['entre'] + 0.25)
        s = 0.72 - 0.42*u; y = 1880 - 640*eout(u)
        a = 1 - seg(t, TL['entre'], TL['entre'] + 0.3)
        if a > 0:
            c.push_group(); stagiaire_pied(c, t, 540, y, s, 'marche', 'dos', 'neutre', objet='cafe'); c.pop_group_to_source(); c.paint_with_alpha(a)
        return
    # contre-champ : il se retourne... la porte n'est plus la, que des rayons a l'infini
    rayon(c, t, avance=0.0, f=0.95)
    a = 1 - seg(t, TL['disparait'], TL['disparait'] + 0.7)
    if a > 0:
        c.set_source_rgba(1, 0.9, 0.65, 0.55*a); c.rectangle(380, 520, 320, 520); c.fill()
        c.set_source_rgba(0.2, 0.22, 0.25, a); c.set_line_width(10); c.rectangle(380, 520, 320, 520); c.stroke()
    stagiaire_pied(c, t, 540, 1880, 0.8, 'peur' if t > TL['disparait'] + 0.3 else 'debout', 'face', 'bouche_o', sueur=True)

def scene_employe(c, t):
    n = eout(seg(t, TL['nuit'], TL['nuit'] + 0.5))
    rayon(c, t, avance=0.4 + 0.3*seg(t, TL['employe'], TL['regle']), f=1 - 0.75*n, panneaux=False)
    z = 1.0 + 0.12*seg(t, TL['employe'], TL['nuit']) + 0.12*n
    c.save(); zoom(c, z, 540, 1100)
    scp3008.dessiner(c, 540, 1780, 1.05 + 0.08*n, t=t, salut=0 if n else math.sin(math.pi*seg(t, TL['salut'] - 0.3, TL['nuit'])),
                     nuit=n)
    c.restore()
    if n > 0: rouge(c, t, 0.7*n)
    lab, coul = (TX['jour'], YEL) if t < TL['nuit'] else (TX['nuit'], RED)
    a = seg(t, TL['employe'] + 0.2, TL['employe'] + 0.4)
    c.save(); c.translate(540, 300); c.rotate(-0.04)
    c.set_source_rgba(0, 0, 0, 0.6*a); rrect(c, -260, -80, 520, 120, 14); c.fill()
    text(c, lab, 0, 10, 84, col(coul, a=a), fnt='Archivo Black'); c.restore()

def ampoule(c, t, x, y, allume, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.1, 0.1, 0.1, 1); c.rectangle(-4, -400, 8, 330); c.fill()
    def douille(c, sh, a): rrect(c, -34, -90, 68, 70, 8); fillc(c, sh, hexc('3a3d44'), a); c.fill()
    shadowed(c, douille, 4, 5)
    c.arc(0, 30, 62, 0, 2*math.pi)
    c.set_source_rgba(*((1, 0.95, 0.7, 1) if allume else (0.35, 0.35, 0.38, 1))); c.fill()
    c.restore()
    if allume:
        g = cairo.RadialGradient(x, y + 30*s, 20, x, y + 300, 1000)
        g.add_color_stop_rgba(0, 1, 0.93, 0.7, 0.5); g.add_color_stop_rgba(1, 1, 0.93, 0.7, 0); c.set_source(g); c.paint()

def scene_regle(c, t):
    allume = t < TL['clic'] or (t < TL['clic'] + 0.25 and int(t*20) % 2 == 0)
    c.set_source_rgba(*(hexc('2a2620') if allume else hexc('050507'))); c.paint()
    ampoule(c, t, 540, 420, allume, 1.2)
    u = eout(seg(t, TL['regle'], TL['regle'] + 0.35))
    c.save(); c.translate(0, (1 - u)*200)
    text(c, TX['regle1'], 540, 860, 54, YEL, fnt='Archivo Black', stroke=8)
    text(c, TX['regle2'], 540, 990, 96, BLANC, stroke=12)
    text(c, TX['regle3'], 540, 1100, 96, BLANC, stroke=12)
    if t >= TL['clic'] - 0.1:
        v = eback(seg(t, TL['clic'] - 0.1, TL['clic'] + 0.2)); c.save(); c.translate(540, 1240); c.scale(0.6 + 0.4*v, 0.6 + 0.4*v)
        text(c, TX['regle4'], 0, 0, 130, RED, stroke=14); c.restore()
    c.restore()

def postit(c, t, t0, lignes, signe):
    u = eout(seg(t, t0, t0 + 0.35))
    c.save(); c.translate(540, 640 - (1 - u)*900); c.rotate(-0.05)
    def papier(c, sh, a): c.rectangle(-330, -330, 660, 660); fillc(c, sh, hexc('ffe066'), a); c.fill()
    shadowed(c, papier, 10, 14, 0.5)
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(-330, -330, 660, 70); c.fill()
    n = int(max(0, t - t0 - 0.3)*26); k = 0
    for i, l in enumerate(lignes):
        s = l[:max(0, n - k)]; k += len(l)
        text(c, s, -290, -200 + i*110, 74 if i < 2 else 56, RED if i < 2 else hexc('2a2a8a'), fnt='Comic Relief', align='l', bold=True)
    if n > k: text(c, signe, 280, 290, 40, hexc('2a2a8a'), fnt='Comic Relief', align='r')
    c.restore()

def scene_postit(c, t):
    c.set_source_rgba(*hexc('3b2f26')); c.paint()
    c.set_source_rgba(0, 0, 0, 0.12)
    for k in range(0, 1920, 46): c.rectangle(0, k, 1080, 3); c.fill()
    stagiaire(c, t, y=380, echelle=0.95, regard=(0, -0.8), expression='content' if t < V['m1'] + D['m1']*0.6 else 'inquiet')
    postit(c, t, TL['postit'] + 0.1, TX['postit'], TX['signe'])

def scene_rayon(c, t):
    av = (t - TL['rayon'])*1.6 + (6.0 if t >= TL['plus3'] else 0)
    rayon(c, t, avance=av)
    sens = 1
    stagiaire_pied(c, t, 470, 1800, 0.78, 'marche', 'profil', 'inquiet' if t >= TL['plus3'] else 'neutre', sueur=t >= TL['plus3'],
                   vitesse=0.9, sens=sens)
    chaise(c, 700, 1820 - 18*abs(math.sin(t*2.2*2*math.pi*0.9)), 0.9, 0.05*math.sin(t*6))
    if t >= TL['plus3']:
        v = eback(seg(t, TL['plus3'], TL['plus3'] + 0.25))
        c.save(); c.translate(540, 460); c.rotate(-0.08); c.scale(0.5 + 0.5*v, 0.5 + 0.5*v)
        c.set_source_rgba(*RED); c.set_line_width(12); rrect(c, -230, -95, 460, 170, 16); c.stroke()
        text(c, TX['plus3'], 0, 45, 130, RED, fnt='Anton'); c.restore()

def haut_parleur(c, x, y, a=1.0):
    c.save(); c.translate(x, y)
    c.set_source_rgba(0.85, 0.85, 0.85, a); c.rectangle(-60, -30, 40, 60); c.fill()
    c.move_to(-20, -30); c.line_to(30, -70); c.line_to(30, 70); c.line_to(-20, 30); c.close_path(); c.fill()
    c.set_line_width(8)
    for r in (55, 85): c.arc(30, 0, r, -0.6, 0.6); c.stroke()
    c.restore()

def scene_annonce(c, t):
    u = seg(t, TL['extinction'], TL['noir'])
    zoff = None if t < TL['extinction'] else 40*(1 - u**0.8)
    rayon(c, t, avance=0.2, zoff=zoff)
    if t >= TL['extinction'] + 0.3:     # au loin, dans le noir : des silhouettes jaunes immobiles
        a = 0.85*seg(t, TL['extinction'] + 0.3, TL['noir'] + 0.3)
        for x, z in ((-0.9, 22), (1.1, 15), (0.2, 28)):
            k = 520/z; scp3008.dessiner(c, 540 + x*k, 780 + 1.5*k, k/520*2.3, t=t, nuit=1.0, a=a)
    stagiaire_pied(c, t, 540, 1880, 0.7, 'peur' if t >= TL['noir'] else 'debout', 'dos')
    a = seg(t, TL['annonce'] + 0.1, TL['annonce'] + 0.3)
    c.set_source_rgba(0, 0, 0, 0.75*a); rrect(c, 40, 180, 870, 330, 18); c.fill()
    haut_parleur(c, 130, 270, a)
    n = int(max(0, t - TL['annonce'] - 0.3)*30); k = 0
    for i, l in enumerate(TX['annonce']):
        s = l[:max(0, n - k)]; k += len(l)
        text(c, s, 290, 290 + i*80, 44 if len(TX['annonce'][0]) <= 21 else 38, RED, fnt='DejaVu Sans Mono', align='l', bold=True)

def interieur_armoire(c, t):
    """Dans l'armoire : noir, cintres (le stagiaire se dessine ensuite, puis fente_lumiere par-dessus l'ombre)."""
    c.set_source_rgba(*hexc('07070a')); c.paint()
    for hx in (240, 420, 980):            # cintres
        c.set_source_rgba(0.3, 0.3, 0.33, 1); c.set_line_width(6); c.move_to(hx - 80, 260); c.line_to(hx, 200); c.line_to(hx + 80, 260); c.stroke()

def fente_lumiere(c, t, fente=40.0, tete=0.0):
    """Fente de lumiere froide entre les deux portes ; tete : 0 -> 1 une tete lisse, sans visage, se penche dans la fente."""
    x = 760; y0, y1 = 120, 1800
    c.save(); c.rectangle(x - fente/2, y0, fente, y1 - y0); c.clip()
    c.set_source_rgba(*hexc('3a4660')); c.paint()
    if tete > 0:
        scp3008.dessiner(c, x - 10, 900 + 935*2.5, 2.5, t=t, penche=-0.3*eout(clamp(tete)), a=1.0)
        g = cairo.LinearGradient(x - fente/2, 0, x + fente/2, 0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.55); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
        c.set_source(g); c.paint()
    c.restore()
    c.set_source_rgba(*BOIS2[:3], 1); c.rectangle(x - fente/2 - 30, y0, 30, y1 - y0); c.fill(); c.rectangle(x + fente/2, y0, 30, y1 - y0); c.fill()
    w = fente/2
    c.move_to(x - w, y0); c.line_to(x + w, y0); c.line_to(x - 160 + 2*w, 1920); c.line_to(x - 460 - w, 1920); c.close_path()
    c.set_source_rgba(0.6, 0.7, 0.95, 0.12 + 0.0006*fente); c.fill()

def scene_armoire(c, t):
    interieur_armoire(c, t)
    stagiaire(c, t, x=330, y=120, echelle=0.95, regard=(0.9, 0), expression='panique' if t >= TL['renverse'] else 'inquiet',
              sueur=TL['armoire'] + 0.4, gobelet_tombe=TL['renverse'] - 0.45, tremble=t >= TL['renverse'])
    c.set_source_rgba(0, 0, 0, 0.45); c.paint()
    fente_lumiere(c, t)

def scene_dehors(c, t):
    rayon(c, t, avance=0.6, zoff=-1, panneaux=False, eteint=0.22)
    def arm(c, sh, a):
        rrect(c, 230, 260, 620, 1120, 10); fillc(c, sh, BOIS, a); c.fill()
        c.rectangle(250, 1380, 40, 50); fillc(c, sh, BOIS2, a); c.fill(); c.rectangle(790, 1380, 40, 50); fillc(c, sh, BOIS2, a); c.fill()
    shadowed(c, arm, 10, 12, 0.5)
    c.set_source_rgba(*BOIS2[:3], 1); c.rectangle(536, 280, 8, 1080); c.fill()
    for x in (500, 580): c.set_source_rgba(0.75, 0.65, 0.45, 1); c.arc(x, 820, 14, 0, 2*math.pi); c.fill()
    u = eout(seg(t, TL['dehors'], TL['dehors'] + 2.2))                  # flaque de cafe qui sort sous la porte
    c.set_source_rgba(*CAFE[:3], 0.95)
    c.save(); c.translate(560, 1450); c.scale(1, 0.22); c.arc(0, 0, 40 + 300*u, 0, 2*math.pi); c.restore(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); c.save(); c.translate(600, 1440); c.scale(1, 0.18); c.arc(0, 0, 20 + 90*u, 0, 2*math.pi); c.restore(); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.paint()
    if t >= TL['pas']:                       # deux longues jambes bleues entrent dans le champ et s'arretent
        p = eout(seg(t, TL['pas'], TL['stop']))
        x = -260 + 380*p; ph = t*1.9*2*math.pi*(1 - p)
        for side, dx in ((-1, 0), (1, 110)):
            off = 40*math.sin(ph + (side > 0)*math.pi)*(1 - p)
            c.set_source_rgba(*col(scp3008.PANTALON, k=0.6)); c.rectangle(x + dx + off, -60, 70, 1520); c.fill()
            c.set_source_rgba(0.08, 0.08, 0.1, 1); rrect(c, x + dx + off - 10, 1440, 120, 50, 18); c.fill()

def scene_fente(c, t):
    o = eout(seg(t, TL['fente'], TL['fente'] + 0.5))
    interieur_armoire(c, t)
    stagiaire(c, t, x=330, y=120, echelle=0.95, regard=(0.9, -0.2), expression='panique', sueur=TL['armoire'], tremble=True, gobelet=False)
    c.set_source_rgba(0, 0, 0, 0.45); c.paint()
    fente_lumiere(c, t, fente=40 + 170*o, tete=seg(t, TL['fente'], TL['fente'] + 1.2))

def scene(c, t):
    if t < TL['facade']: roulette.dessiner(c, t)
    elif t < TL['employe']: scene_facade(c, t)
    elif t < TL['regle']: scene_employe(c, t)
    elif t < TL['postit']: scene_regle(c, t)
    elif t < TL['rayon']: scene_postit(c, t)
    elif t < TL['annonce']: scene_rayon(c, t)
    elif t < TL['armoire']: scene_annonce(c, t)
    elif t < TL['dehors']: scene_armoire(c, t)
    elif t < TL['fente']: scene_dehors(c, t)
    elif t < TL['breche']: scene_fente(c, t)
    elif t < TL['fin']: ecran_breche(c, t, TL['breche'], "SCP-3008")
    else: ecran_fin(c, t, TL['fin'] + 0.1, JOUR + 1)

def dessin(c, t):
    c.save(); C.camera(c, t); scene(c, t); c.restore()
    if TL['facade'] <= t < TL['breche'] and not (TL['regle'] <= t < TL['rayon']): hud(c, t, JOUR, heure(t))
    if TL['postit'] <= t < TL['breche']:
        c.save(); c.translate(985, 260); c.scale(0.6, 0.6); jauge_survie(c, t, survie(t), x=0, y=0); c.restore()
    C.flash(c, t); st.dessiner(c, t)

def ding_dong(b, at, g=0.45):
    """Annonce du magasin : deux notes de carillon."""
    for i, f in enumerate((659.3, 523.3)):
        L_ = int(1.2*SR); k = np.arange(L_)/SR
        b._add(b.sfx, (np.sin(2*np.pi*f*k) + 0.3*np.sin(2*np.pi*2*f*k))*np.exp(-k/0.5), at + i*0.45, g)

def clac(b, at, g=0.5):
    """Gros interrupteur qui coupe une rangee de plafonniers."""
    L_ = int(0.12*SR); k = np.arange(L_)/SR
    b._add(b.sfx, np.sign(np.sin(2*np.pi*140*k))*np.exp(-k/0.02), at, g); b.tampon(at, g)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < TL['presque']]); jingle_presque(b, TL['presque'], TL['arret']); b.boum(TL['arret'])
    b.tampon(TL['facade'] + 0.3, 0.4)
    for k in range(int((TL['entre'] - TL['facade'])/0.45)): b.tampon(TL['facade'] + 0.2 + k*0.45, 0.25)
    b.grincement(TL['ouvre'], 0.6, 0.2)
    stinger(b, TL['disparait'], 0.7)
    b.musique(debut=TL['arret'], fin=TL['extinction'])
    stinger(b, TL['nuit'], 0.7)
    clac(b, TL['clic'], 0.6)
    b.tampon(TL['postit'] + 0.15, 0.6)
    tictac(b, TL['rayon'] + 0.1, TL['plus3'], 0.25, 0.3); tictac(b, TL['plus3'], TL['annonce'] - 0.1, 0.08, 0.25)
    b.tampon(TL['plus3'], 0.8)
    ding_dong(b, TL['annonce'] + 0.05)
    for k in range(5): clac(b, TL['extinction'] + k*0.22, 0.25 + 0.1*k)
    b.boum(TL['extinction'] + 0.9, 0.8)
    b.battement(TL['armoire'] + 0.2, n=int((TL['fente'] - TL['armoire'] - 0.2)/0.5), ecart=0.5, g=0.55)
    boing(b, TL['renverse'] - 0.1, 0.4, 260); b.tampon(TL['renverse'] + 0.1, 0.6)
    for k in range(int((TL['stop'] - TL['pas'])/0.5) + 1): b.tampon(TL['pas'] + k*0.5, 0.9)
    montee(b, TL['fente'] - 0.9, 0.9, 0.35); stinger(b, TL['fente']); b.grincement(TL['fente'] + 0.05, 0.8, 0.45)
    b.sirene(TL['breche'], 1.1); b.boum(TL['breche'], 0.7)
    b.boum(TL['fin'], 0.9); leitmotiv(b, TL['fin'] + 0.2)
    for k, at in V.items(): b.voix(f"{VOIX}/{k}.wav", at)
    return b.ecrire(chemin)

ACCROCHE = {"fr": "TU TE CACHERAIS\nOÙ, TOI ?", "en": "WHERE WOULD\nYOU HIDE?"}
MINI = {"fr": "TU TE CACHERAIS OÙ ?", "en": "WHERE WOULD YOU HIDE?"}

if __name__ == "__main__":
    print({k: round(v, 2) for k, v in TL.items()}, "ACCROCHE", round(T_ACCROCHE, 2), "DUREE", round(DUREE, 2), "TOTAL", round(DUREE + 1.5, 2))
    nom = f"jour06-scp3008-{L}"
    if sys.argv[1] == "miniature":
        from miniature import miniature
        def dessin_mini(c, t): scene(c, t)          # sans HUD, jauge ni sous-titres (rien ne chevauche le texte)
        print(miniature(dessin_mini, T_ACCROCHE, JOUR, "SCP-3008", TX['surnom'], f"{OUT}/mini-{L}.png", accroche=MINI[L], y_accroche=560)); sys.exit()
    inst = [TL['presque'] + 0.8, TL['arret'] + 0.8, TL['facade'] + 1.0, TL['ouvre'] + 0.7, TL['disparait'] + 0.5, TL['salut'] + 0.4,
            TL['nuit'] + 0.6, TL['clic'] - 0.3, TL['clic'] + 0.4, TL['postit'] + 1.8, TL['rayon'] + 0.8, TL['plus3'] + 0.5,
            TL['annonce'] + 1.2, TL['extinction'] + 0.5, TL['noir'] + 0.3, TL['renverse'] - 0.3, TL['renverse'] + 0.3,
            TL['dehors'] + 1.0, TL['stop'], T_ACCROCHE, TL['breche'] + 0.4, TL['fin'] + 1.5]
    print(produire(sys.argv[1], nom, dessin, son, DUREE, GLITCHS, T_ACCROCHE, ACCROCHE, inst))

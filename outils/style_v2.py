"""Style v2 du Stagiaire SCP (decision de l'utilisateur, 11/12/2026), d'apres les maquettes validees et le compte de reference
@sana.animations (structure et rythme seulement : aucun dessin, aucun nom de case, aucun decor repris).

A importer APRES assets/commun :  from style_v2 import *
  - RouletteV2       : la bande d'origine, 3 cellules entieres visibles, un VRAI SCP dessine dans chaque cellule, case sure =
                       petit cafe au centre du rond vert (sans texte), « PRESQUE… » sous le titre, revelation EN HAUT
                       (la zone y > 1500 est cachee par l'interface TikTok). Memes parametres que RoulettePresque.
  - SousTitresV2     : UNE ligne de 1 a 3 mots, majuscules, mot-cle en ROUGE, y = 1420 (au-dessus de la zone cachee).
  - sous_titre()     : la meme chose dessinee a la main (scenes sans voix).
  - Plans types      : coupure_noir, hud_jeu, vue_lampe, affiche_regle, compte_rebours, contre_jour, porte_suspens, couloir_v2,
                       vignette, choix (deux panneaux « A OU B ? »).
  - stagiaire_v2 (module) et scp.v2 (096, 173, 106) : voir leurs fichiers.
Le stagiaire v2 a l'echelle 1 mesure ~760 px : pieds a y <= 1640 pour que son visage reste AU-DESSUS du sous-titre (y 1420),
ou pieds a y >= 2000 (echelle >= 1.3) pour un gros plan ou le sous-titre passe sous le menton.
"""
import math, random, cairo
from scp_lib import *
import scp_lib as _sl
from assets import RoulettePresque
import stagiaire_v2 as S2
from scp import v2 as SV2

# ===================================================================== case sure : petit cafe
def cafe(c, cx, fy, s):
    """Gobelet de cafe fumant (s = 0.36 : taille normale)."""
    c.save(); c.translate(cx, fy - 150*s); c.scale(s/0.36, s/0.36)
    c.set_source_rgba(*hexc('fbfbf7')); c.move_to(-60, -90); c.line_to(60, -90); c.line_to(46, 90); c.line_to(-46, 90); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('7a4a2a')); c.rectangle(-55, -20, 110, 44); c.fill()
    c.set_source_rgba(1, 1, 1, .6); c.set_line_width(7)
    for i in (-20, 16): c.move_to(i, -105); c.curve_to(i + 20, -135, i - 20, -160, i + 6, -190); c.stroke()
    c.restore()

def petit_cafe(c, x, y):
    """Case sure : juste l'objet, petit, pose au centre du rond vert, sans texte."""
    cafe(c, x, y + 4, .21)

# ===================================================================== roulette v2
def _leurres():
    from scp import scp999, scp049, scp914, scp3008, scp131
    return [("SCP-999", 'SUR', lambda c, x, y: scp999.dessiner(c, x, y - 80, .9)),
            ("SCP-173", 'EUCLIDE', lambda c, x, y: SV2.scp173(c, x, y, .78, rim=hexc('ff9a7a'))),
            ("SCP-914", 'SUR', lambda c, x, y: scp914.dessiner(c, x, y, .75)),
            ("SCP-106", 'KETER', lambda c, x, y: SV2.scp106(c, x, y, .95)),
            ("SCP-049", 'EUCLIDE', lambda c, x, y: scp049.dessiner(c, x, y, 1.0)),
            ("SCP-096", 'EUCLIDE', lambda c, x, y: SV2.scp096(c, x, y, .80, rim=hexc('bfe0ff'))),
            ("SCP-131", 'SUR', lambda c, x, y: scp131.dessiner(c, x, y, 1.3)),
            ("SCP-3008", 'EUCLIDE', lambda c, x, y: scp3008.dessiner(c, x, y, 1.0))]

class RouletteV2(RoulettePresque):
    """RoulettePresque(scp, surnom, classe, occupant, jour, t_arret=..., t_presque=...) au style v2.
    ligne : phrase d'accroche affichee sous le titre pendant le defilement (str ou fonction t -> str/None)."""
    def __init__(self, *a, ligne=None, **k):
        super().__init__(*a, **k); self.ligne = ligne; self._L = [x for x in _leurres() if x[0] != self.scp]
    def cellule_v2(self, i):
        if i == self.N: return (self.scp, self.classe, self.occ)
        if i == self.N - 1: return ("", 'SUR', petit_cafe)
        return self._L[i % len(self._L)]
    def dessiner(self, c, t, titre=True, revelation=True):
        A, P = self.t_arret, self.t_presque
        c.set_source_rgba(*BG); c.paint()
        p = self.pos(t); stop = t >= A
        lit = eout(seg(t, A, A + 0.25)) if stop else 0
        rnd = random.Random(int(t*FPS)*7)
        z = (1 + 0.12*eout(seg(t, A, A + 0.6)))*0.68
        sh = 22*max(0, 1 - (t - A)/0.5) if stop else 0
        c.save(); c.translate(540 + rnd.uniform(-1, 1)*sh, 960 + rnd.uniform(-1, 1)*sh); c.scale(z, z); c.translate(-540, -960)
        c.set_source_rgba(*WALL2); c.rectangle(-700, 440, 2480, 1080); c.fill()
        c.set_source_rgba(.05, .06, .08, 1); c.rectangle(-700, 1480, 2480, 900); c.fill()
        base = int(math.floor(p))
        cases = []
        for i in range(max(0, base - 3), base + 5):          # la bande continue apres le SCP (roulette sans fin)
            d = abs(i - p); cases.append((d, i))
        for d, i in sorted(cases, reverse=True):          # profondeur : les plus loin d'abord, la case visee devant
            nom, cl, fn = self.cellule_v2(i); sel = i == self.N
            cx = 540 + (i - p)*_sl.CW*0.84                 # les voisines se rangent un peu derriere
            sc = 1 - 0.14*min(d, 2.0)                      # et reculent
            c.save(); c.translate(cx, 970); c.scale(sc, sc); c.translate(-cx, -970)
            if d < 1:                                      # ombre portee : la case visee « sort » du mur
                c.set_source_rgba(0, 0, 0, .55*(1 - d)); rrect(c, cx - _sl.CW/2 + 24, 494, _sl.CW, 1000, 20); c.fill()
            if sel and not stop:          # le SCP tire reste une silhouette mystere tant que la roulette tourne
                _cellule(c, cx, "SCP-???", cl, 0.0, None)
            else:
                _cellule(c, cx, nom, cl, lit if sel else .75, fn)
            nuit = .62*min(d, 1.4)/1.4
            if sel and stop: nuit = 0
            if nuit > .01: c.set_source_rgba(.01, .015, .03, nuit); c.rectangle(cx - _sl.CW/2 - 2, 440, _sl.CW + 4, 1060); c.fill()
            if d < .5:                                     # coins lumineux autour de la case visee
                a = 1 - 2*d; col_ = GRN if (not sel and i == self.N - 1 and t >= P) else (RED if sel and stop else YEL)
                c.set_source_rgba(col_[0], col_[1], col_[2], .9*a); c.set_line_width(12)
                x0, x1, y0, y1, L_ = cx - _sl.CW/2 - 16, cx + _sl.CW/2 + 16, 440, 1490, 70
                for (x, y, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                    c.move_to(x, y + dy*L_); c.line_to(x, y); c.line_to(x + dx*L_, y); c.stroke()
            c.restore()
        if stop:
            g = cairo.LinearGradient(0, 440, 0, 1400)
            g.add_color_stop_rgba(0, 1, .97, .85, .30*lit); g.add_color_stop_rgba(1, 1, .97, .85, 0)
            c.move_to(500, 440); c.line_to(580, 440); c.line_to(780, 1380); c.line_to(300, 1380); c.close_path(); c.set_source(g); c.fill()
        c.restore()
        if not stop:
            c.set_source_rgba(*RED); c.move_to(540, 1290); c.line_to(510, 1340); c.line_to(570, 1340); c.close_path(); c.fill()
        if titre and not stop:
            text(c, T("roulette1"), 540, 175, 120, BLANC, stroke=12); text(c, T("roulette2"), 540, 275, 84, RED, stroke=10)
            lg = self.ligne(t) if callable(self.ligne) else self.ligne
            if lg and not (P + 0.25 <= t): text(c, lg, 540, 380, 60, YEL, fnt='Archivo Black', stroke=12)
        if P + 0.25 <= t < A + 0.1:
            u = seg(t, P + 0.25, P + 0.45); sc = 1.6 - 0.6*eback(u)
            c.save(); c.translate(540, 395); c.rotate(-.04); c.scale(sc, sc)
            text(c, L("PRESQUE…", "ALMOST…", "CASI…"), 0, 0, 110, GRN, stroke=14); c.restore()
        if revelation and t >= A + 0.15:
            u = seg(t, A + 0.15, A + 0.45); sc = 1.8 - 0.8*eback(u)
            c.save(); c.translate(540, 200); c.scale(sc, sc); text(c, self.scp, 0, 0, 170, RED, stroke=16); c.restore()
            if t >= A + 0.5: text(c, self.surnom, 540, 310, 80, BLANC, fnt='Archivo Black', stroke=12)

def _cellule(c, cx, nom, classe, lit, occupant):
    """Cellule de la bande (draw_cell d'origine de scp_lib) ; nom vide = pas de plaque (case sure)."""
    import assets
    assets._draw_cell_orig(c, cx, nom or " ", classe, lit, 1.0, occupant=occupant, kind=0)
    if not nom:
        c.set_source_rgba(*WALL2); c.rectangle(cx - 160, 465, 320, 80); c.fill()

# ===================================================================== sous-titres v2
Y_ST = 1420

def sous_titre(c, mots, rouges=(), y=Y_ST, a=1.0, sc=1.0):
    """Une ligne de 1 a 3 mots en majuscules ; les mots de rouges en ROUGE ; taille auto (<= 900 px de large)."""
    ln = mots.split() if isinstance(mots, str) else list(mots)
    sz = 96
    while True:
        font(c, 'Archivo Black', sz); ws = [c.text_extents(w + ' ').x_advance for w in ln]
        if sum(ws) < 900 or sz < 60: break
        sz -= 4
    c.save(); c.translate(540, y); c.scale(sc, sc)
    x = -sum(ws)/2 + c.text_extents(' ').x_advance/2
    for w, wd in zip(ln, ws):
        rouge = w in rouges or any(r in w for r in rouges if len(r) > 2)
        text(c, w, x, 0, sz, col(RED if rouge else BLANC, a=a), fnt='Archivo Black', align='l', stroke=16); x += wd
    c.restore()

class SousTitresV2(SousTitres):
    """Comme SousTitres (memes ajouter/sous_titres_auto), mais : une ligne a y = 1420 quel que soit le y demande,
    mot-cle (surligner) en ROUGE, au plus UN mot rouge par morceau."""
    def dessiner(self, c, t):
        S = self.items
        for i, (ch, t0, t1, y) in enumerate(S):
            fin = S[i+1][1] if i+1 < len(S) and S[i+1][1] - t1 < 0.6 else t1 + 0.25
            if not (t0 <= t < fin): continue
            k = clamp((t - t0)/0.09)
            mots = ch.split(' '); rouges = [w for w in mots if any(h in w for h in self.surligner)][:1]
            sous_titre(c, mots, rouges, Y_ST, sc=1.18 - 0.18*k); return

# ===================================================================== plans types
def vignette(c, x, y, r, a=.94):
    """Noir tout autour d'un point (lampe, porte)."""
    g = cairo.RadialGradient(x, y, r*.35, x, y, r)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); c.set_source(g); c.paint()

def coupure_noir(c, t):
    """Ecran noir franc juste apres la revelation (le recit commence : « TU TE REVEILLES. »)."""
    c.set_source_rgba(0, 0, 0, 1); c.paint()

def _pill(c, x, y, txt, coul, align='l'):
    font(c, 'DejaVu Sans Mono', 34, True); w = c.text_extents(txt).x_advance + 40
    x0 = x if align == 'l' else x - w
    c.set_source_rgba(*coul); rrect(c, x0, y, w, 56, 12); c.fill()
    text(c, txt, x0 + w/2, y + 40, 34, BLANC, fnt='DejaVu Sans Mono', bold=True)

def hud_jeu(c, gauche=None, droite=None):
    """Indicateurs facon jeu video sous la barre du haut de TikTok : gauche = lieu / etape (« COULOIR B · 3/5 »),
    droite = minuteur ou compteur en rouge (« 00:28 »)."""
    if gauche: _pill(c, 40, 160, gauche, (.08, .09, .12, .9))
    if droite: _pill(c, 1040, 160, droite, (.75, .1, .12, .95), 'r')

def couloir_v2(c, t):
    """Couloir sombre en perspective, porte noire au fond."""
    c.set_source_rgba(*hexc('10141c')); c.paint()
    c.set_source_rgba(*hexc('1a2130')); c.move_to(0, 0); c.line_to(380, 700); c.line_to(380, 1150); c.line_to(0, 1920); c.fill()
    c.move_to(1080, 0); c.line_to(700, 700); c.line_to(700, 1150); c.line_to(1080, 1920); c.fill()
    c.set_source_rgba(*hexc('0c0f15')); c.move_to(0, 1920); c.line_to(380, 1150); c.line_to(700, 1150); c.line_to(1080, 1920); c.fill()
    c.set_source_rgba(*hexc('05070a')); c.rectangle(380, 700, 320, 450); c.fill()

def vue_lampe(c, t, cible=(540, 620)):
    """Vue subjective : TA main tient la lampe (manche de blouse en bas a droite), faisceau vers cible."""
    bal = 8*math.sin(t*2.3)
    cx, cy = cible
    c.set_source_rgba(1, .97, .8, .22); c.move_to(700, 1330 + bal); c.line_to(cx - 210, cy + 20); c.line_to(cx + 220, cy - 20); c.close_path(); c.fill()
    c.save(); c.translate(760, 1500 + bal); c.rotate(-.5)
    c.set_source_rgba(*hexc('9ea3a6')); rrect(c, -20, 60, 300, 520, 60); c.fill()
    c.set_source_rgba(*COAT); rrect(c, -8, 70, 276, 500, 56); c.fill()
    c.set_source_rgba(*hexc('30343c')); rrect(c, 40, -230, 90, 260, 14); c.fill(); rrect(c, 22, -280, 126, 80, 12); c.fill()
    c.set_source_rgba(1, .97, .8, 1); rrect(c, 36, -290, 98, 18, 6); c.fill()
    c.set_source_rgba(*SKIN); rrect(c, 10, -60, 150, 150, 50); c.fill()
    c.set_source_rgba(*hexc('d9a882')); c.set_line_width(6)
    for i in range(3): c.move_to(20, -30 + i*34); c.line_to(150, -30 + i*34); c.stroke()
    c.restore()

def affiche_regle(c, x, y, lignes, titre=None, signature=None, rot=-.04):
    """La regle ecrite DANS le decor : affiche jaune de la Fondation collee au mur. lignes : 3 lignes, celle du milieu en rouge."""
    titre = titre or L("RÈGLE N°1", "RULE #1", "REGLA N.º1"); signature = signature or L("— LA DIRECTION", "— MANAGEMENT", "— LA DIRECCIÓN")
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgba(0, 0, 0, .5); c.rectangle(-150, -170, 312, 360); c.fill()
    c.set_source_rgba(*YEL); c.rectangle(-156, -178, 312, 360); c.fill()
    c.set_source_rgba(*INK); c.rectangle(-156, -178, 312, 70); c.fill()
    text(c, titre, 0, -128, 40, YEL, fnt='Archivo Black')
    for i, l in enumerate(lignes[:3]):
        sz = 58 if i == 1 else 44
        font(c, 'Archivo Black', sz)
        while c.text_extents(l).width > 290 and sz > 24: sz -= 2; font(c, 'Archivo Black', sz)
        text(c, l, 0, -40 + i*62, sz, RED if i == 1 else INK, fnt='Archivo Black')
    text(c, signature, 0, 160, 22, INK, fnt='DejaVu Sans Mono', bold=True)
    c.set_source_rgba(.6, .6, .55, .9)
    for px in (-140, 140): c.arc(px, -165, 7, 0, 2*math.pi); c.fill()
    c.restore()

def compte_rebours(c, t, t0, n0=3, pas=1.0, minuteur=True):
    """Gros chiffre a peine visible au fond + minuteur rouge (hud) ; renvoie le chiffre courant (pour le sous-titre)."""
    k = max(0, n0 - int(max(0, t - t0)/pas))
    if k <= 0: return 0
    u = ((t - t0) % pas)/pas
    text(c, str(k), 540, 820, 420*(1.08 - .08*eout(min(1, u*4))), col(BLANC, a=.10), fnt='Anton')
    if minuteur: hud_jeu(c, None, f"00:0{k}")
    return k

def contre_jour(c, t, dessin_scp, x=560, y=380, w=380, h=900, alarme=True):
    """Porte ouverte en contre-jour avec le SCP en SILHOUETTE noire. dessin_scp(c, t) dessine le SCP normalement."""
    c.set_source_rgba(*hexc('0d0f14')); c.paint()
    if alarme: c.set_source_rgba(.9, .05, .1, .30 + .15*math.sin(t*14)); c.paint()
    c.set_source_rgba(1, .95, .9, .9); c.rectangle(x, y, w, h); c.fill()
    c.push_group(); dessin_scp(c, t); pat = c.pop_group(); c.set_source_rgba(.02, .02, .03, 1); c.mask(pat)

def porte_suspens(c, t, plaque="SCP-???", ouverture=1.0):
    """Fin en suspens : la porte de confinement s'entrouvre sur du NOIR total (pas de monstre montre)."""
    c.set_source_rgba(*hexc('1a1f29')); c.paint()
    c.set_source_rgba(*hexc('2a303c')); c.rectangle(170, 330, 740, 1100); c.fill()
    o = 150*clamp(ouverture)
    c.set_source_rgba(0, 0, 0, 1); c.rectangle(540 - o, 400, 2*o, 1000); c.fill()
    w = 330 - o
    for sd in (-1, 1):
        x0 = 540 - o - w if sd < 0 else 540 + o
        c.set_source_rgba(*hexc('59616e')); c.rectangle(x0, 400, w, 1000); c.fill()
        hazard(c, x0 + (w - 30 if sd < 0 else 0), 400, 30, 1000)
    c.set_source_rgba(*hexc('0d0f14')); rrect(c, 400, 250, 280, 70, 10); c.fill()
    text(c, plaque, 540, 302, 50, RED, fnt='DejaVu Sans Mono', bold=True)
    c.set_source_rgba(1, .2, .2, .25 + .2*math.sin(t*6)); c.arc(540, 200, 26, 0, 2*math.pi); c.fill()
    vignette(c, 540, 900, 900, .7)

def _panneau(c, x, y, txt, fl, coul):
    c.save(); c.translate(x, y); c.rotate(fl*.05)
    c.set_source_rgba(0, 0, 0, .4); rrect(c, -190, -66, 390, 140, 16); c.fill()
    c.set_source_rgba(*coul); rrect(c, -196, -74, 390, 140, 16); c.fill()
    ls = txt.split('/')
    for i, l in enumerate(ls): text(c, l, 0, (-14 + i*52 - 24) if len(ls) > 1 else 18, 50, BLANC, fnt='Archivo Black', stroke=8)
    c.restore()

def choix(c, a, b):
    """Deux panneaux « A » OU « B » (un '/' coupe la ligne) : la question finale, a reprendre dans la legende du post."""
    _panneau(c, 250, 620, a, -1, (.75, .1, .12, 1)); _panneau(c, 830, 620, b, 1, (.15, .3, .6, 1))
    text(c, L("OU", "OR", "O"), 540, 640, 64, YEL, fnt='Archivo Black', stroke=10)

def jauge_v2(c, valeur, titre=None):
    """Jauge de survie compacte en haut a droite (sous la barre TikTok)."""
    titre = titre or L("SURVIE", "SURVIVAL", "SUPERVIVENCIA")
    c.save(); c.translate(900, 160); text(c, titre, 0, 0, 34, BLANC, fnt='DejaVu Sans Mono', bold=True)
    c.set_source_rgba(.2, .2, .2, 1); rrect(c, -80, 20, 160, 30, 8); c.fill()
    c.set_source_rgba(*(RED if valeur < 30 else GRN)); rrect(c, -80, 20, max(12, 160*valeur/100), 30, 8); c.fill()
    text(c, f"{int(valeur)} %", 0, 90, 40, RED if valeur < 30 else BLANC, fnt='Archivo Black', stroke=6); c.restore()

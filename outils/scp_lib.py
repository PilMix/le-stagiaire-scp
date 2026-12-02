"""Bibliotheque visuelle de « Le Stagiaire SCP » (papier decoupe, 1080x1920, 30 i/s, pycairo).

Un episode = un script qui importe ce module, definit une fonction frame_episode(c, t)
qui dessine l'image au temps t (secondes), puis appelle rendre_video(...).
Voir exemple_jour1_scp096.py.
"""
import sys, math, random, subprocess, os
import numpy as np, cairo

W, H, FPS = 1080, 1920, 30

# ---------------------------------------------------------------- langue des textes a l'ecran
import os as _os_l
LANGUE = _os_l.environ.get('SCP_LANGUE', 'fr')   # fr / en / es
TEXTES = {
    'fr': dict(roulette1="ROULETTE", roulette2="DE LA FONDATION", quel="JOUR {n} · QUEL SCP ?", classe="CLASSE : ",
               fondation="FONDATION SCP", confidentiel="CONFIDENTIEL", objet="OBJET N° :", surnom="SURNOM :",
               classe2="CLASSE :", censure="[CENSURÉ]", regle="RÈGLE POUR SURVIVRE :", badge1="STAGIAIRE", badge2="NIV. 0",
               hud="SITE-19 · JOUR {n} · {h}", suivre="À SUIVRE…", suite="QUEL SCP POUR LA SUITE ?", vote="Vote en commentaire",
               SUR="SÛR", EUCLIDE="EUCLIDE", KETER="KETER", THAUMIEL="THAUMIEL"),
    'en': dict(roulette1="FOUNDATION", roulette2="ROULETTE", quel="DAY {n} · WHICH SCP?", classe="CLASS: ",
               fondation="SCP FOUNDATION", confidentiel="CLASSIFIED", objet="ITEM #:", surnom="NICKNAME:",
               classe2="CLASS:", censure="[REDACTED]", regle="HOW TO SURVIVE:", badge1="INTERN", badge2="LVL 0",
               hud="SITE-19 · DAY {n} · {h}", suivre="TO BE CONTINUED…", suite="WHICH SCP NEXT?", vote="Vote in the comments",
               SUR="SAFE", EUCLIDE="EUCLID", KETER="KETER", THAUMIEL="THAUMIEL"),
    'es': dict(roulette1="RULETA", roulette2="DE LA FUNDACIÓN", quel="DÍA {n} · ¿QUÉ SCP?", classe="CLASE: ",
               fondation="FUNDACIÓN SCP", confidentiel="CONFIDENCIAL", objet="OBJETO N.º:", surnom="APODO:",
               classe2="CLASE:", censure="[CENSURADO]", regle="CÓMO SOBREVIVIR:", badge1="BECARIO", badge2="NIV. 0",
               hud="SITIO-19 · DÍA {n} · {h}", suivre="CONTINUARÁ…", suite="¿QUÉ SCP SIGUE?", vote="Vota en los comentarios",
               SUR="SEGURO", EUCLIDE="EUCLID", KETER="KETER", THAUMIEL="THAUMIEL"),
}
def choisir_langue(l):
    """'fr', 'en' ou 'es' : a appeler au debut du script d'episode, avant de dessiner."""
    global LANGUE; LANGUE = l
def T(cle, **kw): return TEXTES[LANGUE][cle].format(**kw)
def L(fr, en, es=None):
    """Texte selon la langue courante (lue a chaque appel : marche apres choisir_langue)."""
    return {'fr': fr, 'en': en, 'es': es if es is not None else en}[LANGUE]

# ---------------------------------------------------------------- palette
def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)
BG, WALL, WALL2 = hexc('0b0f17'), hexc('161d29'), hexc('1f2836')
YEL, RED, GRN = hexc('f2c230'), hexc('e0283a'), hexc('3fbf6a')
PAPER, INK, BLANC = hexc('ebe3cd'), hexc('1a1a1a'), hexc('ffffff')
SKIN, HAIR, COAT, COATSH = hexc('f0c39b'), hexc('2e2420'), hexc('f1f2ef'), hexc('c9ccc8')
CLASSES = {'SUR': (GRN, "SÛR"), 'EUCLIDE': (YEL, "EUCLIDE"), 'KETER': (RED, "KETER"), 'THAUMIEL': (hexc('8a5cf0'), "THAUMIEL")}

# ---------------------------------------------------------------- outils de base
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a))
def eout(u): return 1 - (1 - u) ** 3
def eback(u, s=1.7): u -= 1; return u * u * ((s + 1) * u + s) + 1
def col(c, a=None, k=1.0): return (c[0]*k, c[1]*k, c[2]*k, c[3] if a is None else a)

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()

def font(c, name, size, bold=False):
    c.select_font_face(name, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def text(c, s, x, y, size, color, fnt='Anton', align='c', stroke=0, scol=INK, bold=False):
    """Polices : Anton (titres), Archivo Black (sous-titres), DejaVu Sans Mono (dossier/HUD), Comic Relief (manuscrit)."""
    font(c, fnt, size, bold)
    e = c.text_extents(s)
    xx = x - (e.width/2 + e.x_bearing) if align == 'c' else (x - e.width - e.x_bearing if align == 'r' else x)
    c.move_to(xx, y); c.text_path(s)
    if stroke:
        c.set_source_rgba(*scol); c.set_line_width(stroke); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*color); c.fill()
    return e.width

def shadowed(c, fn, dx=7, dy=9, a=0.38):
    """Effet papier decoupe : fn(c, ombre, alpha) est dessinee en ombre decalee puis en couleur."""
    c.save(); c.translate(dx, dy); fn(c, True, a); c.restore(); fn(c, False, 1)

def fillc(c, shadow, color, a):
    c.set_source_rgba(0, 0, 0, a) if shadow else c.set_source_rgba(*color)

def hazard(c, x, y, w, h):
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.set_source_rgba(*YEL); c.paint(); c.set_source_rgba(0.06, 0.06, 0.06, 1)
    for k in range(-4, int(h/40)+6):
        yy = y + k*40
        c.move_to(x, yy); c.line_to(x+w, yy-w); c.line_to(x+w, yy-w+20); c.line_to(x, yy+20); c.close_path(); c.fill()
    c.restore()

def flicker(t, proba=0.12, bas=0.35, graine=7):
    """Lumiere qui gresille : renvoie 1 ou `bas` de facon deterministe pour l'image t."""
    return bas if random.Random(int(t*FPS)*graine).random() < proba else 1.0

# ---------------------------------------------------------------- roulette
CW = 520
LEURRES = [("SCP-999", 2, 'SUR'), ("SCP-049", 0, 'EUCLIDE'), ("SCP-682", 1, 'KETER'), ("SCP-106", 0, 'KETER'),
           ("SCP-3008", 1, 'EUCLIDE'), ("SCP-131", 2, 'SUR'), ("SCP-035", 0, 'KETER'), ("SCP-914", 1, 'SUR')]

def draw_mystery(c, cx, fy, kind, flick):
    """Silhouette noire aux yeux jaunes (cellules non tirees). kind 0 grand, 1 massif, 2 petit."""
    c.save(); c.translate(cx, fy); c.set_source_rgba(0.02, 0.03, 0.05, 1)
    if kind == 0:
        c.move_to(-70, 0); c.curve_to(-90, -400, -60, -620, 0, -640); c.curve_to(60, -620, 90, -400, 70, 0); c.close_path(); c.fill()
    elif kind == 1:
        c.save(); c.scale(1.6, 1); c.arc(0, -180, 170, math.pi, 2*math.pi); c.restore(); c.rectangle(-272, -180, 544, 180); c.fill()
    else:
        c.arc(0, -160, 120, 0, 2*math.pi); c.fill(); c.rectangle(-60, -100, 120, 100); c.fill()
    ey = {0: -560, 1: -240, 2: -190}[kind]
    c.set_source_rgba(1, 0.85, 0.3, 0.9*flick)
    for sx in (-26, 26): c.arc(sx, ey, 9, 0, 2*math.pi); c.fill()
    c.restore()

def draw_cell(c, cx, nom, classe, lit, flick, occupant=None, kind=0):
    """Une cellule de confinement. occupant(c, cx, sol_y) dessine le SCP tire ; sinon silhouette mystere."""
    x0, y0, y1 = cx - CW/2 + 20, 520, 1390
    c.set_source_rgba(*col(WALL, k=0.6 + 0.5*lit)); c.rectangle(x0, y0, CW-40, y1-y0); c.fill()
    g = cairo.RadialGradient(cx, y0+40, 10, cx, y0+300, 520)
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, (0.18 + 0.4*lit)*flick); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(x0, y0, CW-40, y1-y0); c.fill()
    c.set_source_rgba(*col(WALL2, k=1.2)); c.rectangle(x0, 1300, CW-40, 90); c.fill()
    clr = CLASSES[classe][0]
    c.save(); c.translate(cx, 1318); c.scale(1, 0.22); c.arc(0, 0, 190, 0, 2*math.pi); c.restore()
    c.set_source_rgba(*col(clr, a=0.35 + 0.5*lit*flick)); c.fill()
    if occupant is not None and lit > 0.01:   # le SCP n'apparait qu'une fois la roulette arretee
        c.save(); c.push_group(); occupant(c, cx, 1318)
        c.pop_group_to_source(); c.paint_with_alpha(clamp(0.25 + lit)); c.restore()
    else:
        draw_mystery(c, cx, 1318, max(kind, 0), flick)
    hazard(c, cx - CW/2, y0, 34, y1-y0); hazard(c, cx + CW/2 - 34, y0, 34, y1-y0)
    c.set_source_rgba(0.03, 0.03, 0.04, 1); rrect(c, cx-150, 470, 300, 70, 10); c.fill()
    text(c, nom, cx, 523, 46, hexc('f4f4f4'), fnt='DejaVu Sans Mono', bold=True)
    c.set_source_rgba(*col(clr, a=0.9)); rrect(c, cx-210, 1404, 420, 64, 8); c.fill()
    text(c, T("classe") + T(classe), cx, 1450, 40, INK, fnt='Archivo Black')

class Roulette:
    """Roulette du debut. scp='SCP-096', surnom='LE TIMIDE', classe='EUCLIDE', occupant=fonction de dessin du SCP.
    t_arret : instant ou elle s'arrete (defaut 4.6 s). N : nombre de cellules qui defilent."""
    def __init__(self, scp, surnom, classe, occupant, jour, t_arret=4.6, N=20):
        self.scp, self.surnom, self.classe, self.occ, self.jour = scp, surnom, classe, occupant, jour
        self.t_arret, self.N = t_arret, N
    def pos(self, t):
        u = clamp(t / self.t_arret); return self.N * (1 - (1 - u) ** 3.2)
    def cellule(self, i):
        if i == self.N: return (self.scp, self.classe, -1)
        n, k, cl = LEURRES[i % len(LEURRES)]
        if n == self.scp: n, k, cl = LEURRES[(i+1) % len(LEURRES)]
        return (n, cl, k)
    def instants_tics(self):
        """Instants ou une cellule passe sous le curseur (pour les clics de la bande son)."""
        out, last = [], 0
        for k in range(int(self.t_arret * 300)):
            tt = k / 300; p = int(self.pos(tt) + 0.5)
            if p != last: last = p; out.append(tt)
        return out
    def dessiner(self, c, t, titre=True, revelation=True):
        """titre/revelation : afficher le titre du haut / le gros numero + surnom du bas."""
        A = self.t_arret
        c.set_source_rgba(*BG); c.paint()
        p = self.pos(t); stopped = t >= A
        lit = eout(seg(t, A, A + 0.25)) if stopped else 0
        rnd = random.Random(int(t*FPS)*7)
        z = 1 + 0.16*eout(seg(t, A, A + 0.6))
        shake = 22*max(0, 1 - (t - A)/0.5) if stopped else 0
        c.save()
        c.translate(540 + rnd.uniform(-1, 1)*shake, 960 + rnd.uniform(-1, 1)*shake); c.scale(z, z); c.translate(-540, -960)
        c.set_source_rgba(*WALL2); c.rectangle(-200, 440, 1480, 1080); c.fill()
        c.set_source_rgba(0.05, 0.06, 0.08, 1); c.rectangle(-200, 1480, 1480, 600); c.fill()
        base = int(math.floor(p))
        for i in range(max(0, base - 2), base + 3):
            nom, cl, kind = self.cellule(i)
            draw_cell(c, 540 + (i - p) * CW, nom, cl, lit if i == self.N else 0, 1.0 if rnd.random() > 0.12 else 0.35,
                      occupant=self.occ if kind == -1 else None, kind=kind)
        if stopped:
            g = cairo.LinearGradient(0, 440, 0, 1400)
            g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.30*lit); g.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
            c.move_to(500, 440); c.line_to(580, 440); c.line_to(780, 1380); c.line_to(300, 1380); c.close_path(); c.set_source(g); c.fill()
        c.restore()
        if not stopped:
            c.set_source_rgba(*RED); c.move_to(540, 1490); c.line_to(510, 1540); c.line_to(570, 1540); c.close_path(); c.fill()
        if titre:
            text(c, T("roulette1"), 540, 210, 150, BLANC, stroke=14)
            text(c, T("roulette2"), 540, 330, 104, RED, stroke=12)
            if not stopped: text(c, T("quel", n=self.jour), 540, 405, 44, hexc('cfd6e0'), fnt='Archivo Black', stroke=8)
        if revelation and t >= A + 0.15:
            u = seg(t, A + 0.15, A + 0.45); sc = 1.8 - 0.8*eback(u)
            c.save(); c.translate(540, 1745); c.scale(sc, sc); text(c, self.scp, 0, 0, 190, RED, stroke=18); c.restore()
            if t >= A + 0.5: text(c, self.surnom, 540, 1855, 84, BLANC, fnt='Archivo Black', stroke=12)

# ---------------------------------------------------------------- fiche du dossier
class Fiche:
    """Fiche du dossier qui monte a l'ecran. Les champs apparaissent aux instants donnes (secondes).
    regle : texte rouge (2 lignes max, ~18 caracteres par ligne). photo(c, cx, sol_y, echelle) dessine le SCP."""
    def __init__(self, scp, surnom, classe, regle, photo, t_entree, t_surnom, t_classe, t_regle, t_tampon,
                 source="scp-wiki.wikidot.com · CC BY-SA 3.0", tampon="DANGER", censure=True):
        self.__dict__.update(locals()); del self.__dict__['self']
    def dessiner(self, c, t):
        u = eout(seg(t, self.t_entree, self.t_entree + 0.45))
        c.save(); c.translate(540, 900 + (1-u)*1300); c.rotate(-0.03)
        def card(c, sh, a):
            rrect(c, -440, -560, 880, 1100, 14); fillc(c, sh, PAPER, a); c.fill()
        shadowed(c, card, 12, 16, 0.5)
        c.set_source_rgba(*INK); rrect(c, -440, -560, 880, 100, 14); c.fill(); c.rectangle(-440, -500, 880, 40); c.fill()
        text(c, T("fondation"), -410, -492, 44, PAPER, fnt='DejaVu Sans Mono', align='l', bold=True)
        text(c, T("confidentiel"), 410, -492, 34, RED, fnt='Archivo Black', align='r')
        text(c, T("objet"), -400, -395, 34, INK, fnt='DejaVu Sans Mono', align='l', bold=True)
        text(c, self.scp, -400, -255, 104, INK, fnt='Anton', align='l')
        if t >= self.t_surnom:
            text(c, T("surnom"), -400, -170, 34, INK, fnt='DejaVu Sans Mono', align='l', bold=True)
            text(c, self.surnom, -400, -110, 60 if len(self.surnom) < 12 else 44, INK, fnt='Archivo Black', align='l')
        if t >= self.t_classe:
            clr, nom = CLASSES[self.classe][0], T(self.classe)
            text(c, T("classe2"), -400, -10, 34, INK, fnt='DejaVu Sans Mono', align='l', bold=True)
            c.set_source_rgba(*clr); c.rectangle(-406, 12, 60 + 34*len(nom), 74); c.fill()
            text(c, nom, -390, 74, 62, INK, fnt='Archivo Black', align='l')
        c.save(); c.translate(230, -180); c.rotate(0.07)
        c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-150, -170, 310, 370); c.fill()
        c.set_source_rgba(*hexc('f8f6ef')); c.rectangle(-160, -180, 310, 370); c.fill()
        c.set_source_rgba(*hexc('2a3240')); c.rectangle(-140, -160, 270, 270); c.fill()
        c.save(); c.rectangle(-140, -160, 270, 270); c.clip(); self.photo(c, -5, 105, 0.33); c.restore()
        if self.censure:
            c.set_source_rgba(0, 0, 0, 1); c.rectangle(-140, -155, 270, 50); c.fill()
            text(c, T("censure"), -5, -119, 30, BLANC, fnt='DejaVu Sans Mono', bold=True)
        c.restore()
        if t >= self.t_regle:
            c.set_source_rgba(*INK); c.rectangle(-400, 140, 800, 4); c.fill()
            text(c, T("regle"), -400, 210, 40, INK, fnt='DejaVu Sans Mono', align='l', bold=True)
            n = int(len(self.regle) * clamp((t - self.t_regle) / 1.0)); s = self.regle[:n]
            mots, l1 = self.regle.split(' '), ''
            for m in mots:
                if len(l1) + len(m) + 1 > 19: break
                l1 = (l1 + ' ' + m).strip()
            text(c, s[:len(l1)], -400, 310, 72, RED, fnt='Anton', align='l')
            if len(s) > len(l1): text(c, s[len(l1):].strip(), -400, 400, 72, RED, fnt='Anton', align='l')
        if t >= self.t_tampon:
            v = eout(seg(t, self.t_tampon, self.t_tampon + 0.15)); sc = 2.2 - 1.2*v
            c.save(); c.translate(250, 425); c.rotate(-0.2); c.scale(sc, sc)
            c.set_source_rgba(*col(RED, a=0.85*v)); c.set_line_width(8); rrect(c, -170, -50, 340, 100, 10); c.stroke()
            text(c, self.tampon, 0, 30, 76, col(RED, a=0.85*v), fnt='Anton'); c.restore()
        text(c, self.source, 0, 525, 24, col(INK, a=0.6), fnt='DejaVu Sans Mono')
        c.restore()

# ---------------------------------------------------------------- le stagiaire
def stagiaire(c, t, x=540, y=0, echelle=1.0, regard=(0, 0), expression='neutre', inclinaison=0.0,
              tremble=False, sueur=None, clignements=(), objet=None, objet_texte=("SCP-???", "(ne pas", "toucher)"),
              gobelet=True, gobelet_tombe=None, bras_objet=-0.9):
    """Le stagiaire (cheveux en bataille, epi, lunettes rondes, blouse trop grande, badge NIV. 0, gobelet de cafe).
    regard=(dx, dy) entre -1 et 1 ; expression : 'neutre', 'content', 'inquiet', 'panique', 'bouche_o' ;
    sueur : instant d'apparition de la goutte ; objet : None ou 'photo' (fiche tenue de dos, objet_texte = 3 lignes) ;
    gobelet_tombe : instant ou il lache le cafe. Position : (x, y) decalent le perso, echelle le grossit.
    Cadrage par defaut : buste, tete au centre haut (y tete = 975)."""
    c.save(); c.translate(x, y + 960); c.scale(echelle, echelle); c.translate(-540, -960)
    cx = 540; bob = math.sin(t*2.2)*6
    panique = expression == 'panique'
    def coat(c, sh, a):
        c.move_to(cx-230, 1920); c.curve_to(cx-250, 1500, cx-220, 1290, cx-120, 1240)
        c.line_to(cx+120, 1240); c.curve_to(cx+220, 1290, cx+250, 1500, cx+230, 1920); c.close_path()
        fillc(c, sh, COAT, a); c.fill()
    shadowed(c, coat)
    c.set_source_rgba(*hexc('2b5d63')); c.move_to(cx-80, 1240); c.line_to(cx, 1400); c.line_to(cx+80, 1240); c.close_path(); c.fill()
    c.set_source_rgba(*COATSH); c.set_line_width(8)
    c.move_to(cx-80, 1240); c.line_to(cx-20, 1520); c.stroke(); c.move_to(cx+80, 1240); c.line_to(cx+20, 1520); c.stroke()
    c.set_source_rgba(*RED); c.set_line_width(9)
    c.move_to(cx-55, 1245); c.line_to(cx-10, 1480); c.stroke(); c.move_to(cx+55, 1245); c.line_to(cx+10, 1480); c.stroke()
    def badge(c, sh, a):
        c.save(); c.translate(cx, 1540); c.rotate(math.sin(t*3)*0.05); rrect(c, -95, -60, 190, 120, 12); fillc(c, sh, YEL, a); c.fill(); c.restore()
    shadowed(c, badge, 4, 5)
    c.save(); c.translate(cx, 1540); c.rotate(math.sin(t*3)*0.05)
    c.set_source_rgba(*hexc('d9d2bd')); c.rectangle(-80, -45, 50, 60); c.fill()
    text(c, T("badge1"), 22, -2, 26, INK, fnt='Archivo Black'); text(c, T("badge2"), 22, 34, 22, INK, fnt='DejaVu Sans Mono', bold=True)
    c.restore()
    c.set_source_rgba(*col(SKIN, k=0.85)); c.rectangle(cx-45, 1130+bob, 90, 120); c.fill()
    # tete
    c.save(); c.translate(cx, 975 + bob); c.rotate(inclinaison + (0.04*math.sin(t*40) if tremble else 0))
    def head(c, sh, a):
        c.arc(0, 0, 195, 0, 2*math.pi); fillc(c, sh, SKIN, a); c.fill()
    shadowed(c, head, 5, 7)
    c.set_source_rgba(*col(SKIN, k=0.92))
    for sx in (-1, 1): c.arc(sx*192, 20, 34, 0, 2*math.pi); c.fill()
    def hair(c, sh, a):
        c.move_to(-200, -10); c.curve_to(-225, -285, 225, -285, 200, -10)
        for p in [(175, -70), (150, -40), (120, -95), (80, -60), (40, -110), (0, -70), (-40, -115), (-85, -70), (-130, -110), (-160, -60)]: c.line_to(*p)
        c.close_path(); fillc(c, sh, HAIR, a); c.fill()
        c.move_to(15, -200); c.curve_to(5, -290, 65, -310, 75, -265); c.curve_to(58, -270, 48, -250, 48, -200); c.close_path(); fillc(c, sh, HAIR, a); c.fill()
    shadowed(c, hair, 4, 6)
    blink = 0.12 if any(bt < t < bt + 0.12 for bt in clignements) else 1.0
    pup = 0.45 if panique else 1.0
    ex, ey = regard
    if panique: ex += math.sin(t*30)*0.15
    for sx in (-75, 75):
        c.save(); c.translate(sx, 10); c.scale(1, blink)
        c.arc(0, 0, 58 if panique else 50, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.arc(ex*22, ey*20, 22*pup, 0, 2*math.pi); c.set_source_rgba(0.05, 0.05, 0.07, 1); c.fill()
        c.arc(ex*22-6, ey*20-7, 6*pup, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.restore()
    c.save(); c.rotate(0.04); c.set_source_rgba(0.12, 0.12, 0.14, 1); c.set_line_width(9)
    for sx in (-78, 78): c.arc(sx, 10, 70, 0, 2*math.pi); c.stroke()
    c.move_to(-10, 0); c.curve_to(-4, -12, 4, -12, 10, 0); c.stroke(); c.restore()
    c.set_source_rgba(*HAIR); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    inquiet = expression in ('inquiet', 'panique', 'bouche_o')
    for sx in (-1, 1):
        if expression == 'content': c.move_to(sx*120, -75); c.curve_to(sx*90, -95, sx*60, -95, sx*40, -78)
        else: c.move_to(sx*120, -60 + (6 if inquiet else 0)); c.line_to(sx*40, -72 - (18 if inquiet else 0))
        c.stroke()
    c.set_source_rgba(1, 0.45, 0.45, 0.15)
    for sx in (-120, 120): c.arc(sx, 85, 30, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0.25, 0.08, 0.08, 1); c.set_line_width(8)
    if expression in ('panique', 'bouche_o'):
        c.save(); c.translate(0, 115); c.scale(1, 1.35); c.arc(0, 0, 26, 0, 2*math.pi); c.restore(); c.fill()
    elif expression == 'inquiet':
        c.move_to(-40, 112)
        for k in range(1, 9): c.line_to(-40 + k*10, 112 + (6 if k % 2 else -6))
        c.stroke()
    elif expression == 'content':
        c.move_to(-45, 100); c.curve_to(-20, 140, 20, 140, 45, 100); c.stroke()
    else:
        c.move_to(-28, 108); c.curve_to(-10, 118, 10, 118, 28, 108); c.stroke()
    if sueur is not None and t >= sueur:
        sy = -40 + (t - sueur)*40
        c.set_source_rgba(0.55, 0.8, 1, 0.95)
        c.move_to(178, sy); c.curve_to(205, sy+40, 198, sy+62, 178, sy+62); c.curve_to(158, sy+62, 151, sy+40, 178, sy); c.fill()
    c.restore()
    def arm(c, sh, a):
        rrect(c, -40, -20, 80, 300, 36); fillc(c, sh, COAT, a); c.fill()
    # bras gauche (ecran droite)
    ang = bras_objet + (math.sin(t*35)*0.08 if tremble else 0)
    c.save(); c.translate(cx+190, 1300); c.rotate(ang if objet else -0.35)
    shadowed(c, arm); c.set_source_rgba(*SKIN); c.arc(0, 300, 34, 0, 2*math.pi); c.fill()
    if objet == 'photo':
        c.save(); c.translate(0, 330); c.rotate(-ang - 0.12)
        def photo(c, sh, a):
            c.rectangle(-110, -260, 220, 270); fillc(c, sh, hexc('f6f3ea'), a); c.fill()
        shadowed(c, photo, 5, 6)
        c.set_source_rgba(0.9, 0.85, 0.55, 0.8); c.rectangle(-40, -275, 80, 30); c.fill()
        text(c, objet_texte[0], 0, -150, 40, hexc('2a2a8a'), fnt='Comic Relief', bold=True)
        text(c, objet_texte[1], 0, -95, 30, hexc('2a2a8a'), fnt='Comic Relief'); text(c, objet_texte[2], 0, -60, 30, hexc('2a2a8a'), fnt='Comic Relief')
        c.restore()
    c.restore()
    # bras droit (ecran gauche) + gobelet
    c.save(); c.translate(cx-190, 1300); c.rotate(0.35); shadowed(c, arm)
    c.set_source_rgba(*SKIN); c.arc(0, 300, 34, 0, 2*math.pi); c.fill(); c.restore()
    if gobelet:
        hx2, hy2 = cx-190 - math.sin(0.35)*300, 1300 + math.cos(0.35)*300
        if gobelet_tombe is None or t < gobelet_tombe: cxp, cyp, rot = hx2, hy2 - 40, 0
        else: u = t - gobelet_tombe; cxp, cyp, rot = hx2 - 120*u, hy2 - 40 + 1400*u*u, -5*u
        c.save(); c.translate(cxp, cyp); c.rotate(rot)
        def cup(c, sh, a):
            c.move_to(-48, -70); c.line_to(48, -70); c.line_to(38, 70); c.line_to(-38, 70); c.close_path(); fillc(c, sh, hexc('fbfbf7'), a); c.fill()
        shadowed(c, cup, 4, 5); c.set_source_rgba(*hexc('7a4a2a')); c.rectangle(-45, -20, 90, 40); c.fill(); c.restore()
        if gobelet_tombe is not None and t >= gobelet_tombe:
            u = t - gobelet_tombe; c.set_source_rgba(*hexc('6b3b1d', 0.95))
            for k in range(7): c.arc(hx2 - 80*u + (k-3)*90*u, hy2 - 70 + 900*u*u + k*12, 14 - k, 0, 2*math.pi); c.fill()
    c.restore()

# ---------------------------------------------------------------- decors
def couloir(c, t, alarme=False, gresille=False, porte=True):
    """Couloir sombre du Site-19 avec porte a droite. alarme : lumiere rouge qui pulse."""
    f = flicker(t, 0.35, 0.25) if gresille else 1.0
    c.set_source_rgba(*col(WALL, k=f)); c.paint()
    c.set_source_rgba(*col(WALL2, k=f))
    for yy in range(260, 1920, 220): c.rectangle(0, yy, 1080, 10); c.fill()
    if porte:
        c.set_source_rgba(0.02, 0.02, 0.03, 1); c.rectangle(800, 420, 240, 900); c.fill()
        hazard(c, 780, 400, 24, 920); hazard(c, 1040, 400, 24, 920)
    g = cairo.RadialGradient(540, 120, 20, 540, 400, 1100)
    g.add_color_stop_rgba(0, 1, 0.96, 0.85, 0.32*f); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()
    if alarme: c.set_source_rgba(0.9, 0.05, 0.1, 0.28 + 0.18*math.sin(t*14)); c.paint()

def doigts_porte(c, t, t0, couleur=hexc('d8d4cb'), ombre=hexc('a9a397')):
    """Longs doigts pales qui s'agrippent au chambranle de la porte (cliffhanger)."""
    if t < t0: return
    u = eout(seg(t, t0, t0 + 0.5)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        yy = 640 + k*50; L = (95 - abs(k-1.5)*14)*u
        c.set_source_rgba(*couleur); c.set_line_width(26)
        c.move_to(850, yy); c.curve_to(850 - L*0.6, yy - 10, 850 - L, yy - 4, 850 - L - 6, yy + 30*u); c.stroke()
        c.set_source_rgba(*ombre); c.set_line_width(5); c.move_to(850 - L*0.55, yy - 9); c.line_to(850 - L*0.55, yy + 9); c.stroke()

def hud(c, t, jour, heure="08:57"):
    c.set_source_rgba(0, 0, 0, 0.55); rrect(c, 40, 60, 470, 64, 10); c.fill()
    if int(t*2) % 2 == 0: c.set_source_rgba(*RED); c.arc(76, 92, 12, 0, 2*math.pi); c.fill()
    text(c, T("hud", n=jour, h=heure), 100, 104, 32, hexc('f2f2f2'), fnt='DejaVu Sans Mono', align='l', bold=True)

def ecran_fin(c, t, t0, jour_suivant):
    """Noir, puis « À SUIVRE… / QUEL SCP POUR LA SUITE ? / Vote en commentaire » (les votes servent 2 jours plus tard)."""
    c.set_source_rgba(0, 0, 0, 1); c.paint()
    if t >= t0:
        a = eout(seg(t, t0, t0 + 0.25))
        text(c, T("suivre"), 540, 920, 150 if len(T("suivre")) <= 10 else 112, col(BLANC, a=a))
        text(c, T("suite"), 540, 1040, 64, col(RED, a=a), fnt='Archivo Black')
        text(c, T("vote"), 540, 1120, 48, col(hexc('bfc6d0'), a=a), fnt='Archivo Black')

# ---------------------------------------------------------------- sous-titres
class SousTitres:
    """Liste de (texte, t0, t1, y). Construire avec ajouter(wav, debut, morceaux, y) : les morceaux sont
    cales sur les moments ou la voix parle (voir sous_titres.py). Mots en jaune : ceux contenant un mot de surligner."""
    def __init__(self, surligner=()):
        self.items, self.surligner = [], set(surligner)
    def ajouter(self, wav, debut, morceaux, y=1660):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from sous_titres import minutage
        self.items += [(m, t0, t1, y) for m, t0, t1 in minutage(wav, morceaux, debut)]
    def dessiner(self, c, t):
        S = self.items
        for i, (ch, t0, t1, y) in enumerate(S):
            fin = S[i+1][1] if i+1 < len(S) and S[i+1][3] == y and S[i+1][1] - t1 < 0.6 else t1 + 0.25
            if not (t0 <= t < fin): continue
            k = clamp((t - t0) / 0.09); sc = 1.18 - 0.18*k
            c.save(); c.translate(540, y); c.scale(sc, sc)
            words = ch.split(' '); font(c, 'Archivo Black', 92)
            widths = [c.text_extents(w + ' ').x_advance for w in words]
            x = -sum(widths)/2 + c.text_extents(' ').x_advance/2
            for w, wd in zip(words, widths):
                colr = YEL if any(h in w for h in self.surligner) else BLANC
                text(c, w, x, 0, 92, colr, fnt='Archivo Black', align='l', stroke=16); x += wd
            c.restore(); return

# ---------------------------------------------------------------- post-traitement + rendu
_rng = np.random.default_rng(3)
GRAIN = _rng.normal(0, 7, (H, W, 1)).astype(np.float32)
_yy, _xx = np.mgrid[0:H, 0:W]
VIG = (1 - 0.45*(((_xx-W/2)/(W*0.75))**2 + ((_yy-H/2)/(H*0.7))**2)).clip(0.45, 1).astype(np.float32)[..., None]

def post(arr, t, glitchs=()):
    """Grain papier + vignette ; glitchs = [(debut, fin, force)] : decalages de bandes + canal rouge decale."""
    rgb = arr[..., :3].astype(np.float32)*VIG + GRAIN
    g = next((s for a, b, s in glitchs if a <= t < b), 0)
    if g:
        r = np.random.default_rng(int(t*1000))
        for _ in range(int(10*g)):
            y0 = r.integers(0, H-80); h = r.integers(10, 90); dx = int(r.integers(-80, 80)*g)
            rgb[y0:y0+h] = np.roll(rgb[y0:y0+h], dx, axis=1)
        rgb[..., 2] = np.roll(rgb[..., 2], int(14*g), axis=1)
    arr[..., :3] = rgb.clip(0, 255).astype(np.uint8)
    return arr

def image(dessin, t, glitchs=()):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    dessin(c, t); surf.flush()
    return post(np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy(), t, glitchs)

def images_controle(dessin, instants, sortie, glitchs=()):
    """PNG de controle aux instants donnes + planche contact (a regarder avant le rendu complet)."""
    from PIL import Image
    ims = []
    for s in instants:
        a = image(dessin, s, glitchs); im = Image.fromarray(a[..., [2, 1, 0]]); ims.append(im.resize((270, 480)))
    planche = Image.new('RGB', (270*len(ims), 480))
    for i, im in enumerate(ims): planche.paste(im, (i*270, 0))
    planche.save(sortie); return sortie

def rendre_video(dessin, duree, sortie, glitchs=()):
    """Rend la video muette (H.264, CRF 18, veryfast) ; nom temporaire puis renommage si ffmpeg reussit."""
    tmp = sortie.replace('.mp4', '_tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                          '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(int(round(duree*FPS))): p.stdin.write(image(dessin, i/FPS, glitchs).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, sortie)
    return sortie

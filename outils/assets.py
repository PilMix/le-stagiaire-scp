"""Assets « signature » du Stagiaire SCP (a combiner avec scp_lib) :
  - Roulette avec « presque ! » : elle ralentit sur la case PAUSE CAFE (sure) puis bascule sur le SCP (mecanique qui
    fait commenter « ahh presque presque » chez les comptes du genre).
  - Stagiaire EN PIED articule : poses marche, course, assis, pointe, lampe, talkie, dos (vue de face / profil / dos).
  - Decors en profondeur : couloir 3D avec travelling (portes, plafonniers), salle de controle avec ecrans, ascenseur.
  - Vue camera de surveillance (CCTV), ecran BRECHE DE CONFINEMENT, jauge CHANCE DE SURVIE, carnet du stagiaire,
    schema « COMMENT ON LE CONFINE » (plan bleu qui se dessine).
Toutes les fonctions dessinent sur un contexte cairo 1080x1920 au temps t (secondes).
"""
import math, random
import numpy as np, cairo
from scp_lib import *

# ===================================================================== roulette avec « presque ! »
class RoulettePresque(Roulette):
    """Comme Roulette, mais la case juste avant le SCP est la case sure PAUSE CAFE : la roulette s'y arrete presque
    (1,2 s de suspense, petits a-coups) puis glisse sur le SCP. t_presque : debut du suspense."""
    def __init__(self, *a, t_presque=3.4, **k):
        super().__init__(*a, **k); self.t_presque = t_presque
    def pos(self, t):
        A, P, N = self.t_arret, self.t_presque, self.N
        if t < P:                                   # defilement rapide jusqu'a la case sure (N-1)
            u = clamp(t / P); return (N - 1) * (1 - (1 - u) ** 2.4)
        if t < A:                                   # hesitation sur la case sure, puis bascule
            u = seg(t, P, A)
            hes = 0.06 * math.sin(u * math.pi * 5) * (1 - u)          # petits a-coups
            bascule = eout(seg(u, 0.72, 1.0)) if u > 0.72 else 0
            return N - 1 + hes + bascule
        return N
    def cellule(self, i):
        if i == self.N - 1: return (L("PAUSE CAFÉ", "COFFEE BREAK", "PAUSA CAFÉ"), 'SUR', -2)
        return super().cellule(i)
    def dessiner(self, c, t, titre=True, revelation=True):
        Roulette.dessiner(self, c, t, titre, revelation)
        A, P = self.t_arret, self.t_presque
        if P + 0.25 <= t < A + 0.1:                 # bandeau « PRESQUE ! »
            u = seg(t, P + 0.25, P + 0.45); sc = 1.6 - 0.6*eback(u)
            c.save(); c.translate(540, 1000); c.rotate(-0.06); c.scale(sc, sc)
            text(c, L("PRESQUE…", "ALMOST…", "CASI…"), 0, 0, 120, GRN, stroke=14)
            c.restore()

def cellule_cafe(c, cx, fy, lit=1.0):
    """Contenu de la case sure : petite table, tasse fumante, lampe chaude."""
    c.save(); c.translate(cx, fy)
    c.set_source_rgba(*hexc('5b3a29')); c.rectangle(-150, -260, 300, 26); c.fill()
    for x in (-130, 110): c.rectangle(x, -234, 20, 234); c.fill()
    def tasse(c, sh, a):
        rrect(c, -50, -360, 100, 100, 16); fillc(c, sh, hexc('f6f3ea'), a); c.fill()
    shadowed(c, tasse, 5, 6)
    c.set_source_rgba(*hexc('f6f3ea')); c.set_line_width(14); c.arc(62, -312, 24, -1.2, 1.2); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(6)
    for k in (-20, 10):
        c.move_to(k, -380); c.curve_to(k - 20, -420, k + 20, -440, k, -480); c.stroke()
    g = cairo.RadialGradient(0, -520, 10, 0, -400, 380)
    g.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.35*lit); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0); c.set_source(g); c.paint()
    c.restore()

# patch : dessiner la case sure dans draw_cell (kind == -2)
_draw_cell_orig = draw_cell
def draw_cell(c, cx, nom, classe, lit, flick, occupant=None, kind=0):
    if kind == -2:
        _draw_cell_orig(c, cx, nom, classe, max(lit, 0.6), flick, occupant=lambda c, x, y: cellule_cafe(c, x, y), kind=0)
    else:
        _draw_cell_orig(c, cx, nom, classe, lit, flick, occupant, kind)
import scp_lib as _sl
_sl.draw_cell = draw_cell

# ===================================================================== stagiaire en pied
PANTALON, CHAUSSURE = hexc('2c3340'), hexc('1a1c20')

def _membre(c, x0, y0, a1, l1, a2, l2, w1, w2, couleur, ombre=False, alpha=1.0):
    """Membre a deux segments (angles en radians depuis la verticale, vers le bas = 0, positif = vers l'avant/droite)."""
    x1, y1 = x0 + math.sin(a1)*l1, y0 + math.cos(a1)*l1
    x2, y2 = x1 + math.sin(a1 + a2)*l2, y1 + math.cos(a1 + a2)*l2
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if ombre: c.set_source_rgba(0, 0, 0, alpha)
    else: c.set_source_rgba(*couleur)
    c.set_line_width(w1); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.set_line_width(w2); c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
    return x2, y2, a1 + a2

def _tete(c, t, vue, expression, regard, sueur, clignement, R=105):
    """Tete du stagiaire (meme dessin que la version buste, a l'echelle R)."""
    k = R / 195.0
    c.save(); c.scale(k, k)
    def head(c, sh, a):
        c.arc(0, 0, 195, 0, 2*math.pi); fillc(c, sh, SKIN, a); c.fill()
    shadowed(c, head, 5, 7)
    c.set_source_rgba(*col(SKIN, k=0.92))
    if vue != 'profil':
        for sx in (-1, 1): c.arc(sx*192, 20, 34, 0, 2*math.pi); c.fill()
    else:
        c.arc(-40, 20, 36, 0, 2*math.pi); c.fill()
    def hair(c, sh, a):
        if vue == 'dos':
            c.arc(0, 0, 200, math.pi*0.92, math.pi*2.08); c.close_path(); fillc(c, sh, HAIR, a); c.fill()
            c.arc(0, 30, 190, 0, math.pi); fillc(c, sh, HAIR, a); c.fill()
        else:
            c.move_to(-200, -10); c.curve_to(-225, -285, 225, -285, 200, -10)
            pts = [(175, -70), (150, -40), (120, -95), (80, -60), (40, -110), (0, -70), (-40, -115), (-85, -70), (-130, -110), (-160, -60)]
            if vue == 'profil': pts = [(190, -80), (150, -110), (110, -70), (60, -120), (-60, -60), (-120, 0), (-195, 60)]
            for p in pts: c.line_to(*p)
            c.close_path(); fillc(c, sh, HAIR, a); c.fill()
        c.move_to(15, -200); c.curve_to(5, -290, 65, -310, 75, -265); c.curve_to(58, -270, 48, -250, 48, -200); c.close_path()
        fillc(c, sh, HAIR, a); c.fill()
    shadowed(c, hair, 4, 6)
    if vue == 'dos':
        c.restore(); return
    yeux = (-75, 75) if vue == 'face' else (95,)
    panique = expression == 'panique'
    ex, ey = regard
    if panique: ex += math.sin(t*30)*0.15
    for sx in yeux:
        c.save(); c.translate(sx, 10); c.scale(1, 0.12 if clignement else 1)
        c.arc(0, 0, 58 if panique else 50, 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.arc(ex*22, ey*20, 22*(0.45 if panique else 1), 0, 2*math.pi); c.set_source_rgba(0.05, 0.05, 0.07, 1); c.fill()
        c.restore()
    c.set_source_rgba(0.12, 0.12, 0.14, 1); c.set_line_width(9)
    for sx in yeux: c.arc(sx + 3, 10, 70, 0, 2*math.pi); c.stroke()
    if vue == 'face':
        c.move_to(-10, 0); c.curve_to(-4, -12, 4, -12, 10, 0); c.stroke()
    else:
        c.move_to(25, 0); c.line_to(-30, 5); c.stroke()
        c.set_source_rgba(*col(SKIN, k=0.9)); c.move_to(190, 30); c.line_to(225, 60); c.line_to(185, 75); c.close_path(); c.fill()
    c.set_source_rgba(*HAIR); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    inq = expression in ('inquiet', 'panique', 'bouche_o')
    for sx in yeux:
        c.move_to(sx - 45, -60 + (6 if inq else 0)); c.line_to(sx + 35, -72 - (18 if inq else 0)); c.stroke()
    c.set_source_rgba(0.25, 0.08, 0.08, 1); c.set_line_width(8)
    mx = 0 if vue == 'face' else 120
    if expression in ('panique', 'bouche_o'):
        c.save(); c.translate(mx, 115); c.scale(1, 1.35); c.arc(0, 0, 26, 0, 2*math.pi); c.restore(); c.fill()
    elif expression == 'inquiet':
        c.move_to(mx - 40, 112)
        for kk in range(1, 9): c.line_to(mx - 40 + kk*10, 112 + (6 if kk % 2 else -6))
        c.stroke()
    elif expression == 'content':
        c.move_to(mx - 45, 100); c.curve_to(mx - 20, 140, mx + 20, 140, mx + 45, 100); c.stroke()
    else:
        c.move_to(mx - 28, 108); c.curve_to(mx - 10, 118, mx + 10, 118, mx + 28, 108); c.stroke()
    if sueur:
        c.set_source_rgba(0.55, 0.8, 1, 0.95); sy = -40 + (t % 1.5)*40
        c.move_to(178, sy); c.curve_to(205, sy+40, 198, sy+62, 178, sy+62); c.curve_to(158, sy+62, 151, sy+40, 178, sy); c.fill()
    c.restore()

def angles_pose(pose, t, vitesse=1.0):
    """Angles (radians) des membres pour une pose. Cles : bg/bd = (epaule, coude) bras gauche/droit,
    jg/jd = (hanche, genou), buste (inclinaison), rebond (px), tete (inclinaison)."""
    A = dict(bg=(0.15, 0.1), bd=(-0.15, -0.1), jg=(0.04, 0.0), jd=(-0.04, 0.0), buste=0.0, rebond=0.0, tete=0.0)
    if pose in ('marche', 'course'):
        f = (2.2 if pose == 'marche' else 3.6)*vitesse; ph = t*f*2*math.pi
        amp = 0.45 if pose == 'marche' else 0.85
        A['jg'] = (amp*math.sin(ph), max(0, -amp*1.3*math.sin(ph + 0.9)) )
        A['jd'] = (amp*math.sin(ph + math.pi), max(0, -amp*1.3*math.sin(ph + math.pi + 0.9)))
        A['bg'] = (-amp*0.8*math.sin(ph), -0.4 if pose == 'course' else -0.15)
        A['bd'] = (-amp*0.8*math.sin(ph + math.pi), -0.4 if pose == 'course' else -0.15)
        A['rebond'] = abs(math.sin(ph))*(14 if pose == 'marche' else 30)
        A['buste'] = 0.05 if pose == 'marche' else 0.2
    elif pose == 'assis':
        A.update(jg=(1.5, -1.5), jd=(1.45, -1.45), bg=(0.6, 0.9), bd=(0.55, 0.95))
    elif pose == 'pointe':
        A.update(bd=(2.0 + 0.05*math.sin(t*4), 0.0), bg=(0.15, 0.2))
    elif pose == 'lampe':
        A.update(bd=(1.4, 0.15), bg=(0.2, 0.3))
    elif pose == 'talkie':
        A.update(bg=(0.3, 2.3), bd=(-0.1, -0.1), tete=0.1)
    elif pose == 'peur':
        A.update(bg=(2.6, 0.6), bd=(-2.6, -0.6), jg=(0.25, 0.0), jd=(-0.25, 0.0), rebond=6*abs(math.sin(t*20)))
    elif pose == 'chute':
        A.update(bg=(2.8, 0.2), bd=(-2.8, -0.2), jg=(0.9, 0.3), jd=(0.3, 0.1), buste=-0.6)
    return A

def stagiaire_pied(c, t, x, y, s=1.0, pose='debout', vue='face', expression='neutre', regard=(0, 0),
                   sueur=False, clignements=(), objet=None, vitesse=1.0, sens=1):
    """Stagiaire en pied, pieds en (x, y), echelle s (1 = ~900 px). vue : face / profil / dos ; sens = 1 regarde a droite,
    -1 a gauche (profil). objet : None, 'lampe' (faisceau), 'talkie', 'cafe', 'presse' (presse-papier)."""
    A = angles_pose(pose, t, vitesse)
    if objet == 'lampe': A['bd'] = (1.35, 0.1)       # la lampe eclaire toujours devant
    lj = 200
    if pose == 'assis' and vue != 'profil':         # assis de face : cuisses raccourcies, mains sur les genoux
        A.update(jg=(0.12, -0.12), jd=(-0.12, 0.12), bg=(0.25, 0.35), bd=(-0.25, -0.35)); lj = 150
    c.save(); c.translate(x, y); c.scale(s*sens, s)
    yb = -A['rebond']
    # ombre au sol
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 170, 0, 2*math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    hanche = (0, -400 + yb); assis = pose == 'assis'
    if assis: hanche = (0, -300)
    epaules_y = hanche[1] - 290
    c.save(); c.translate(hanche[0], hanche[1]); c.rotate(A['buste']); c.translate(-hanche[0], -hanche[1])
    larg = 70 if vue == 'profil' else 95
    def jambes(arriere):
        for cle, dx in (('jg', -larg/2), ('jd', larg/2)):
            if (cle == 'jg') != arriere: continue
            a1, a2 = A[cle]
            if vue != 'profil' and pose != 'assis': a1, a2 = a1*0.35, a2*0.6     # de face : balancement attenue
            px, py, ang = _membre(c, hanche[0] + (0 if vue == 'profil' else dx), hanche[1], a1, lj, -a2, lj, 62, 54,
                                  col(PANTALON, k=0.8 if arriere else 1.0))
            c.save(); c.translate(px, py); c.rotate(-ang*0.3)
            c.set_source_rgba(*CHAUSSURE); rrect(c, -30, -8, 92 if vue == 'profil' else 70, 38, 16); c.fill(); c.restore()
    def bras(arriere):
        for cle, dx in (('bg', -1), ('bd', 1)):
            if (cle == 'bg') != arriere: continue
            a1, a2 = A[cle]
            ox = 0 if vue == 'profil' else dx*118
            if vue == 'face' and pose in ('marche', 'course'): a1 *= 0.4
            sgn = 1 if vue == 'profil' else dx
            hx, hy, ang = _membre(c, ox, epaules_y + 30, sgn*a1 if vue != 'profil' else a1, 170, sgn*a2 if vue != 'profil' else a2,
                                  160, 58, 50, col(COAT, k=0.86 if arriere else 1.0))
            c.set_source_rgba(*SKIN); c.arc(hx, hy, 26, 0, 2*math.pi); c.fill()
            if not arriere and objet:
                c.save(); c.translate(hx, hy)
                if objet == 'lampe':
                    c.rotate(-ang + math.pi/2)
                    c.set_source_rgba(*hexc('30343c')); rrect(c, -10, -16, 70, 32, 8); c.fill()
                    g = cairo.LinearGradient(60, 0, 700, 0)
                    g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.55); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0)
                    c.move_to(60, -14); c.line_to(700, -170); c.line_to(700, 170); c.line_to(60, 14); c.close_path(); c.set_source(g); c.fill()
                elif objet == 'talkie':
                    c.set_source_rgba(*hexc('232831')); rrect(c, -26, -80, 52, 90, 10); c.fill()
                    c.rectangle(10, -120, 8, 44); c.fill()
                    c.set_source_rgba(*RED if int(t*3) % 2 == 0 else hexc('5a1018')); c.arc(0, -60, 7, 0, 2*math.pi); c.fill()
                elif objet == 'cafe':
                    c.set_source_rgba(*hexc('fbfbf7')); c.move_to(-30, -50); c.line_to(30, -50); c.line_to(24, 30); c.line_to(-24, 30); c.close_path(); c.fill()
                    c.set_source_rgba(*hexc('7a4a2a')); c.rectangle(-28, -16, 56, 22); c.fill()
                elif objet == 'presse':
                    c.rotate(-0.2); c.set_source_rgba(*hexc('8a6a43')); rrect(c, -60, -120, 120, 160, 8); c.fill()
                    c.set_source_rgba(*hexc('f6f3ea')); c.rectangle(-48, -100, 96, 130); c.fill()
                    c.set_source_rgba(0.3, 0.3, 0.4, 1); c.set_line_width(4)
                    for k in range(5): c.move_to(-38, -80 + k*22); c.line_to(30, -80 + k*22); c.stroke()
                c.restore()
    jambes(True); bras(True)
    # corps : blouse trop grande (jusqu'aux genoux)
    def corps(c, sh, a):
        w0, w1 = (95, 120) if vue == 'profil' else (125, 165)
        c.move_to(-w0, epaules_y); c.curve_to(-w0 - 10, epaules_y + 120, -w1, hanche[1], -w1, hanche[1] + 110)
        c.line_to(w1, hanche[1] + 110); c.curve_to(w1, hanche[1], w0 + 10, epaules_y + 120, w0, epaules_y); c.close_path()
        fillc(c, sh, COAT, a); c.fill()
    shadowed(c, corps, 6, 8)
    if vue == 'face':
        c.set_source_rgba(*hexc('2b5d63')); c.move_to(-45, epaules_y); c.line_to(0, epaules_y + 95); c.line_to(45, epaules_y); c.close_path(); c.fill()
        c.set_source_rgba(*RED); c.set_line_width(6)
        c.move_to(-35, epaules_y + 4); c.line_to(-8, epaules_y + 150); c.stroke(); c.move_to(35, epaules_y + 4); c.line_to(8, epaules_y + 150); c.stroke()
        c.set_source_rgba(*YEL); rrect(c, -48, epaules_y + 145, 96, 62, 8); c.fill()
        text(c, T("badge1"), 0, epaules_y + 182, 15, INK, fnt='Archivo Black')
    elif vue == 'dos':
        c.set_source_rgba(*COATSH); c.set_line_width(5); c.move_to(0, epaules_y + 40); c.line_to(0, hanche[1] + 105); c.stroke()
    jambes(False)
    c.restore()
    # tete
    c.save(); c.translate(0, epaules_y - 95); c.rotate(A['tete'] + A['buste']*0.5)
    _tete(c, t, vue, expression, regard, sueur, any(b < t < b + 0.12 for b in clignements))
    c.restore()
    c.save(); c.translate(hanche[0], hanche[1]); c.rotate(A['buste']); c.translate(-hanche[0], -hanche[1])
    bras(False)
    c.restore()
    c.restore()

# ===================================================================== decors en profondeur
def couloir_3d(c, t, avance=0.0, f=1.0, portes=("SCP-096", "SCP-999", "SCP-173", "SCP-682"), alarme=False):
    """Couloir en perspective (point de fuite au centre) ; avance (en metres) fait defiler plafonniers et portes
    vers la camera : effet travelling. f : intensite de la lumiere (gresillement)."""
    vx, vy = 540, 820
    c.set_source_rgba(*col(hexc('0d1118'), k=f)); c.paint()
    def proj(x, y, z):                       # x lateral (m), y hauteur (m, 0 = sol), z profondeur (m)
        k = 520 / max(z, 0.2); return vx + x*k, vy + (1.4 - y)*k
    W, Hh = 1.6, 2.8
    # murs, sol, plafond (bandes alternees qui defilent)
    for i in range(30, -1, -1):
        z0 = i*1.0 - (avance % 1.0) + 0.3; z1 = z0 + 1.0
        if z1 <= 0.31: continue
        z0 = max(z0, 0.31)
        sh = (0.55 if (i + int(avance)) % 2 == 0 else 0.48)*f*clamp(1.4 - z0/14)
        for (a, b, cc) in (((-W, 0), (W, 0), hexc('323a4a')), ((-W, Hh), (W, Hh), hexc('141922'))):
            p = [proj(a[0], a[1], z0), proj(b[0], b[1], z0), proj(b[0], b[1], z1), proj(a[0], a[1], z1)]
            c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(*col(cc, k=sh*1.6)); c.fill()
        for sx in (-W, W):
            p = [proj(sx, 0, z0), proj(sx, Hh, z0), proj(sx, Hh, z1), proj(sx, 0, z1)]
            c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(*col(hexc('1f2836'), k=sh*1.7)); c.fill()
            # bande jaune/noire basse
            q = [proj(sx, 0.0, z0), proj(sx, 0.25, z0), proj(sx, 0.25, z1), proj(sx, 0.0, z1)]
            c.move_to(*q[0]); [c.line_to(*r) for r in q[1:]]; c.close_path()
            c.set_source_rgba(*col(YEL if (i + int(avance)) % 2 else hexc('111111'), k=sh*1.5)); c.fill()
    # portes de cellules (une tous les 4 m, alternant gauche/droite)
    for j in range(8, -1, -1):
        z = j*4.0 + 2.0 - (avance % 8.0)
        if z < 0.6: continue
        cote = -1 if j % 2 == 0 else 1; sx = cote*W
        p = [proj(sx, 0, z), proj(sx, 2.1, z), proj(sx, 2.1, z + 1.2), proj(sx, 0, z + 1.2)]
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
        c.set_source_rgba(*col(hexc('4b5361'), k=f*clamp(1.5 - z/16))); c.fill()
        nom = portes[(j + int(avance // 8)) % len(portes)]
        px, py = proj(sx, 2.25, z + 0.6); k = 520/(z + 0.6)
        if k > 25:
            c.save(); c.translate(px, py); c.scale(k/130, k/130)
            c.set_source_rgba(0.04, 0.04, 0.05, 1); rrect(c, -110, -34, 220, 52, 8); c.fill()
            text(c, nom, 0, 2, 34, col(RED, a=clamp(1.5 - z/14)), fnt='DejaVu Sans Mono', bold=True); c.restore()
    # plafonniers
    for j in range(16, -1, -1):
        z = j*2.0 + 1.0 - (avance % 2.0)
        if z < 0.5: continue
        a, b = proj(-0.35, Hh - 0.02, z), proj(0.35, Hh - 0.02, z + 0.4)
        c.rectangle(a[0], a[1], b[0] - a[0], max(2, (b[1] - a[1]))); c.set_source_rgba(1, 0.96, 0.85, 0.9*f*clamp(1.3 - z/30)); c.fill()
        g = cairo.RadialGradient((a[0] + b[0])/2, a[1], 5, (a[0] + b[0])/2, a[1] + 60, 520/z*1.6)
        g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.18*f); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0); c.set_source(g); c.paint()
    # reflets des plafonniers sur le sol
    for j in range(12, -1, -1):
        z = j*2.0 + 1.0 - (avance % 2.0)
        if z < 0.6: continue
        a0, b0 = proj(-0.25, 0.0, z), proj(0.25, 0.0, z + 0.5)
        c.rectangle(a0[0], b0[1], b0[0] - a0[0], max(2, a0[1] - b0[1])); c.set_source_rgba(1, 0.96, 0.85, 0.10*f*clamp(1.3 - z/20)); c.fill()
    # fond noir au point de fuite + brume
    g = cairo.RadialGradient(vx, vy, 10, vx, vy, 300); g.add_color_stop_rgba(0, 0, 0, 0, 0.95); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()
    if alarme: c.set_source_rgba(0.9, 0.05, 0.1, 0.25 + 0.15*math.sin(t*14)); c.paint()

def salle_controle(c, t, flux=(), f=1.0, alarme=False):
    """Salle de controle : mur d'ecrans (flux = fonctions dessinant des mini-scenes), pupitre, lumiere bleutee.
    flux[i](c, t, w, h) dessine dans un ecran de w x h."""
    c.set_source_rgba(*col(hexc('0b1018'), k=f)); c.paint()
    ecrans = [(90, 330, 430, 300), (560, 330, 430, 300), (90, 670, 430, 300), (560, 670, 430, 300)]
    for i, (x, y, w, h) in enumerate(ecrans):
        c.set_source_rgba(*hexc('22262e')); rrect(c, x - 16, y - 16, w + 32, h + 32, 12); c.fill()
        c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y)
        c.set_source_rgba(0.05, 0.08, 0.07, 1); c.paint()
        if i < len(flux) and flux[i]: flux[i](c, t, w, h)
        else:
            r = random.Random(int(t*12) + i*99)
            for k in range(80): c.set_source_rgba(1, 1, 1, r.random()*0.25); c.rectangle(r.random()*w, r.random()*h, 6, 3); c.fill()
            text(c, "NO SIGNAL", w/2, h/2 + 14, 40, hexc('cfd6e0'), fnt='DejaVu Sans Mono', bold=True)
        for yy in range(0, h, 6): c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(0, yy, w, 2); c.fill()
        text(c, f"CAM-0{i+1}", 14, 34, 24, hexc('7dffa0'), fnt='DejaVu Sans Mono', align='l', bold=True)
        c.restore()
        g = cairo.RadialGradient(x + w/2, y + h/2, 10, x + w/2, y + h/2, w)
        g.add_color_stop_rgba(0, 0.4, 0.8, 1, 0.12*f); g.add_color_stop_rgba(1, 0.4, 0.8, 1, 0); c.set_source(g); c.paint()
    # pupitre
    c.set_source_rgba(*hexc('1a1f27')); c.move_to(0, 1200); c.line_to(1080, 1200); c.line_to(1080, 1920); c.line_to(0, 1920); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('2a303a')); c.move_to(40, 1110); c.line_to(1040, 1110); c.line_to(1080, 1220); c.line_to(0, 1220); c.close_path(); c.fill()
    r = random.Random(5)
    for k in range(26):
        on = (int(t*2) + k) % 5 != 0
        c.set_source_rgba(*(GRN if r.random() > 0.3 else RED) if on else (0.1, 0.1, 0.1, 1)); c.arc(90 + k*35, 1160, 8, 0, 2*math.pi); c.fill()
    if alarme: c.set_source_rgba(0.9, 0.05, 0.1, 0.22 + 0.15*math.sin(t*14)); c.paint()

def ascenseur(c, t, etage="-4", ouverture=0.0, f=1.0):
    """Portes d'ascenseur vues de face, indicateur d'etage ; ouverture 0 -> 1 ouvre les portes sur le noir."""
    c.set_source_rgba(*col(WALL, k=f)); c.paint()
    hazard(c, 160, 300, 760, 40)
    c.set_source_rgba(0.02, 0.02, 0.03, 1); c.rectangle(200, 420, 680, 1100); c.fill()
    o = eout(clamp(ouverture))*330
    for sgn in (-1, 1):
        x0 = 540 + (0 if sgn > 0 else -340) + sgn*o
        def porte(c, sh, a): c.rectangle(x0, 420, 340, 1100); fillc(c, sh, hexc('8b93a1'), a); c.fill()
        shadowed(c, porte, 6, 8, 0.4)
        c.set_source_rgba(*col(hexc('6f7785'), k=f)); c.rectangle(x0 + (330 if sgn < 0 else 0), 420, 10, 1100); c.fill()
    c.set_source_rgba(0.03, 0.03, 0.04, 1); rrect(c, 420, 340, 240, 70, 10); c.fill()
    text(c, etage, 540, 395, 52, RED, fnt='DejaVu Sans Mono', bold=True)
    c.set_source_rgba(*RED); c.move_to(620, 390) if int(t*2) % 2 else c.move_to(620, 360)
    c.set_source_rgba(1, 1, 1, 0.05*f); c.rectangle(0, 1520, 1080, 400); c.fill()

# ===================================================================== habillages
def cctv(c, t, dessin_scene, cam="CAM-04", lieu="SECTEUR C", vert=True):
    """Transforme une scene en vue de camera de surveillance : rendu saccade (8 i/s), noir et blanc/vert, lignes,
    horodatage, REC. dessin_scene(c, t) dessine la scene normale."""
    tq = math.floor(t*8)/8
    surf = c.get_target().create_similar(cairo.CONTENT_COLOR_ALPHA, W, H)
    cs = cairo.Context(surf); dessin_scene(cs, tq)
    c.save(); c.set_source_surface(surf, 0, 0); c.paint(); c.restore()
    c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.set_source_rgba(0.5, 0.5, 0.5, 1); c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    c.set_source_rgba(*((0.15, 0.6, 0.3, 0.22) if vert else (0.2, 0.25, 0.3, 0.2))); c.paint()
    for yy in range(0, H, 5): c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(0, yy, W, 2); c.fill()
    r = random.Random(int(t*8))
    yb = r.randint(0, H); c.set_source_rgba(1, 1, 1, 0.06); c.rectangle(0, yb, W, 40); c.fill()
    text(c, f"{cam} · {lieu}", 50, 120, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='l', bold=True)
    s = int(t) % 60
    text(c, f"02:47:{s:02d}", 1030, 120, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='r', bold=True)
    if int(t*2) % 2 == 0:
        c.set_source_rgba(*RED); c.arc(70, 1820, 14, 0, 2*math.pi); c.fill()
    text(c, "REC", 95, 1834, 40, hexc('e8ffe8'), fnt='DejaVu Sans Mono', align='l', bold=True)
    c.set_source_rgba(0.9, 1, 0.9, 0.8); c.set_line_width(6)
    for (x, y, dx, dy) in ((40, 40, 1, 1), (1040, 40, -1, 1), (40, 1880, 1, -1), (1040, 1880, -1, -1)):
        c.move_to(x, y + dy*80); c.line_to(x, y); c.line_to(x + dx*80, y); c.stroke()

def ecran_breche(c, t, t0, scp="SCP-096"):
    """Ecran plein « BRECHE DE CONFINEMENT » : fond rouge/noir qui pulse, gyrophares, numero du SCP."""
    u = seg(t, t0, t0 + 0.3); p = 0.5 + 0.5*math.sin(t*16)
    c.set_source_rgba(0.12 + 0.35*p, 0.0, 0.02, 1); c.paint()
    for k in range(3):
        a = t*5 + k*2.1; g = cairo.RadialGradient(540, -60, 10, 540, -60, 1500)
        g.add_color_stop_rgba(0, 1, 0.2, 0.2, 0.0); g.add_color_stop_rgba(1, 1, 0.2, 0.2, 0)
        c.save(); c.translate(540, -60); c.rotate(a); c.move_to(0, 0); c.line_to(-260, 1900); c.line_to(260, 1900); c.close_path()
        c.set_source_rgba(1, 0.25, 0.2, 0.12); c.fill(); c.restore()
    hazard(c, 0, 380, 1080, 80); hazard(c, 0, 1460, 1080, 80)
    sc = 1.5 - 0.5*eback(u)
    c.save(); c.translate(540, 820); c.scale(sc, sc)
    text(c, L("BRÈCHE DE", "CONTAINMENT", "BRECHA DE"), 0, 0, 150, BLANC, stroke=14)
    text(c, L("CONFINEMENT", "BREACH", "CONTENCIÓN"), 0, 170, 150, BLANC, stroke=14)
    c.restore()
    if int(t*3) % 2 == 0:
        text(c, scp, 540, 1240, 120, YEL, fnt='Anton', stroke=12)
    text(c, L("ÉVACUATION IMMÉDIATE", "EVACUATE IMMEDIATELY", "EVACUACIÓN INMEDIATA"), 540, 1360, 52, BLANC, fnt='Archivo Black', stroke=8)

def jauge_survie(c, t, valeur, x=860, y=560, titre=None):
    """Jauge verticale « CHANCE DE SURVIE » (valeur 0-100) ; couleur verte -> rouge, chiffre qui clignote sous 20 %."""
    titre = titre or L("CHANCE DE SURVIE", "SURVIVAL CHANCE", "PROBABILIDAD DE SOBREVIVIR")
    v = clamp(valeur/100.0)
    c.save(); c.translate(x, y)
    c.set_source_rgba(0, 0, 0, 0.65); rrect(c, -110, -60, 220, 760, 18); c.fill()
    text(c, titre.split(' ')[0], 0, -14, 26, BLANC, fnt='Archivo Black')
    text(c, ' '.join(titre.split(' ')[1:]), 0, 18, 26, BLANC, fnt='Archivo Black')
    c.set_source_rgba(0.15, 0.15, 0.18, 1); rrect(c, -40, 50, 80, 520, 14); c.fill()
    colr = (1 - v)*np.array(RED[:3]) + v*np.array(GRN[:3])
    if v < 0.5: colr = (1 - v*2)*np.array(RED[:3]) + v*2*np.array(YEL[:3])
    h = 520*v; c.set_source_rgba(*colr, 1); rrect(c, -40, 570 - h, 80, max(h, 1), 14); c.fill()
    for k in range(1, 10): c.set_source_rgba(0, 0, 0, 0.4); c.rectangle(-40, 50 + k*52, 80, 3); c.fill()
    if valeur >= 20 or int(t*4) % 2 == 0:
        text(c, f"{int(round(valeur))} %", 0, 650, 64, (*colr, 1) if valeur >= 20 else RED, fnt='Anton')
    c.restore()

def carnet(c, t, t0, lignes, titre=None, barrees=(), dessins=True):
    """Page du carnet du stagiaire (papier ligne, ecriture manuscrite qui s'ecrit, lignes barrees, petit croquis)."""
    titre = titre or L("Carnet de stage — Jour 1", "Intern notebook — Day 1", "Cuaderno del becario — Día 1")
    u = eout(seg(t, t0, t0 + 0.4))
    c.save(); c.translate(540, 980 + (1 - u)*900); c.rotate(0.025)
    def page(c, sh, a): rrect(c, -430, -620, 860, 1240, 10); fillc(c, sh, hexc('fbf7e8'), a); c.fill()
    shadowed(c, page, 10, 14, 0.45)
    c.set_source_rgba(0.55, 0.7, 0.95, 0.5); c.set_line_width(2)
    for k in range(22): c.move_to(-430, -500 + k*52); c.line_to(430, -500 + k*52); c.stroke()
    c.set_source_rgba(0.95, 0.4, 0.4, 0.6); c.move_to(-340, -620); c.line_to(-340, 620); c.stroke()
    for k in range(9): c.set_source_rgba(0.2, 0.2, 0.2, 1); c.arc(-395, -560 + k*140, 14, 0, 2*math.pi); c.fill()
    bleu = hexc('2a2a8a')
    text(c, titre, -320, -540, 50, bleu, fnt='Comic Relief', align='l', bold=True)
    n = int(max(0, t - t0 - 0.4)*40); k = 0
    for i, l in enumerate(lignes):
        s = l[:max(0, n - k)]; k += len(l)
        if not s: break
        w = text(c, s, -320, -440 + i*104, 46, bleu, fnt='Comic Relief', align='l')
        if i in barrees and len(s) == len(l):
            c.set_source_rgba(*RED); c.set_line_width(6); c.move_to(-330, -455 + i*104); c.line_to(-310 + w, -458 + i*104); c.stroke()
    if dessins:
        c.save(); c.translate(250, 420); c.rotate(-0.1); c.set_source_rgba(*bleu); c.set_line_width(5)
        c.arc(0, -120, 40, 0, 2*math.pi); c.stroke(); c.move_to(0, -80); c.line_to(0, 40); c.stroke()
        c.move_to(0, -50); c.line_to(-70, 50); c.move_to(0, -50); c.line_to(70, 50); c.stroke()
        c.move_to(0, 40); c.line_to(-40, 140); c.move_to(0, 40); c.line_to(40, 140); c.stroke()
        text(c, "?!", 80, -150, 60, RED, fnt='Comic Relief', bold=True); c.restore()
    c.restore()

def schema(c, t, t0, titre, elements, legende=None):
    """Plan bleu « COMMENT ON LE CONFINE » : les traits se dessinent puis les etiquettes apparaissent.
    elements : liste de (type, params, etiquette) ; type 'rect' (x,y,w,h), 'cercle' (x,y,r), 'ligne' (x0,y0,x1,y1)
    coordonnees dans la zone 0..1000 x 0..1000 (le plan) ; etiquette = (texte, x, y) ou None."""
    c.set_source_rgba(*hexc('0f3d6e')); c.paint()
    c.set_source_rgba(1, 1, 1, 0.08); c.set_line_width(1.5)
    for k in range(0, 1080, 40): c.move_to(k, 0); c.line_to(k, 1920); c.stroke()
    for k in range(0, 1920, 40): c.move_to(0, k); c.line_to(1080, k); c.stroke()
    text(c, titre, 540, 230, 76, BLANC, fnt='Anton')
    c.set_source_rgba(1, 1, 1, 0.6); c.rectangle(80, 260, 920, 4); c.fill()
    ox, oy, k = 90, 420, 0.9
    n = len(elements)
    for i, (typ, p, etiq) in enumerate(elements):
        u = clamp((t - t0 - i*0.45)/0.5)
        if u <= 0: continue
        c.save(); c.translate(ox, oy); c.scale(k, k)
        c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(6/k); c.set_dash([] if typ != 'ligne' else [18, 10])
        if typ == 'rect':
            x, y, w, h = p; per = 2*(w + h); L = per*u
            pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]; c.move_to(x, y); acc = 0
            for (a, b), (cc, d) in zip(pts[:-1], pts[1:]):
                seg_l = abs(cc - a) + abs(d - b)
                if acc + seg_l <= L: c.line_to(cc, d)
                else:
                    r = (L - acc)/seg_l; c.line_to(a + (cc - a)*r, b + (d - b)*r); break
                acc += seg_l
            c.stroke()
        elif typ == 'cercle':
            x, y, r = p; c.arc(x, y, r, -math.pi/2, -math.pi/2 + 2*math.pi*u); c.stroke()
        elif typ == 'ligne':
            x0, y0, x1, y1 = p; c.move_to(x0, y0); c.line_to(x0 + (x1 - x0)*u, y0 + (y1 - y0)*u); c.stroke()
        c.set_dash([]); c.restore()
        if etiq and u >= 1:
            v = seg(t, t0 + i*0.45 + 0.5, t0 + i*0.45 + 0.8)
            tx, ex, ey = etiq[0], ox + etiq[1]*k, oy + etiq[2]*k
            c.set_source_rgba(*col(YEL, a=v)); c.set_line_width(4); c.arc(ex, ey, 10, 0, 2*math.pi); c.fill()
            lx = ex + (140 if ex < 540 else -140)
            c.move_to(ex, ey); c.line_to(lx, ey - 70); c.stroke()
            text(c, tx, lx, ey - 84, 38, col(YEL, a=v), fnt='Archivo Black', align='l' if ex < 540 else 'r')
    if legende: text(c, legende, 540, 1780, 40, col(BLANC, a=0.85), fnt='DejaVu Sans Mono', bold=True)

def cellule(c, t, f=1.0, porte=0.0, nom="SCP-096", vitre=True):
    """Cellule de confinement vue en profondeur : piece cubique (point de fuite), porte blindee a droite qui s'ouvre
    (porte 0 -> 1), hublot d'observation, plaque du SCP. Le SCP se dessine ensuite par-dessus au centre (y ~ 1350)."""
    c.set_source_rgba(*col(hexc('0c0f14'), k=f)); c.paint()
    fx0, fy0, fx1, fy1 = 300, 560, 780, 1240          # mur du fond
    murs = [((0, 0), (1080, 0), (fx1, fy0), (fx0, fy0), hexc('1a1f28')),       # plafond
            ((0, 1920), (1080, 1920), (fx1, fy1), (fx0, fy1), hexc('2c323d')),  # sol
            ((0, 0), (fx0, fy0), (fx0, fy1), (0, 1920), hexc('232a35')),        # mur gauche
            ((1080, 0), (fx1, fy0), (fx1, fy1), (1080, 1920), hexc('202631'))]  # mur droit
    for a, b, cc, d, coul in murs:
        c.move_to(*a); c.line_to(*b); c.line_to(*cc); c.line_to(*d); c.close_path(); c.set_source_rgba(*col(coul, k=f)); c.fill()
    c.rectangle(fx0, fy0, fx1 - fx0, fy1 - fy0); c.set_source_rgba(*col(hexc('2a313d'), k=f)); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(3)               # plaques d'acier rivetees
    for k in range(1, 4):
        x = fx0 + k*(fx1 - fx0)/4; c.move_to(x, fy0); c.line_to(x, fy1); c.stroke()
    for k in range(1, 3):
        y = fy0 + k*(fy1 - fy0)/3; c.move_to(fx0, y); c.line_to(fx1, y); c.stroke()
    for k in range(1, 7):                                                # joints du sol
        u = k/7; c.move_to(fx0 + (0 - fx0)*u, fy1 + (1920 - fy1)*u); c.line_to(fx1 + (1080 - fx1)*u, fy1 + (1920 - fy1)*u); c.stroke()
    # porte blindee sur le mur droit
    o = eout(clamp(porte))
    p = [(fx1 + 60, fy0 + 140), (1000, 260), (1000, 1700), (fx1 + 60, fy1 - 10)]
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(0.02, 0.02, 0.03, 1); c.fill()
    if o > 0:
        g = cairo.LinearGradient(1000, 0, fx1, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.35*o); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source(g); c.fill()
    c.save(); c.translate(p[1][0], 0); c.scale(1 - 0.85*o, 1); c.translate(-p[1][0], 0)
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(*col(hexc('5d6573'), k=f)); c.fill()
    c.set_source_rgba(*col(hexc('3c424d'), k=f)); c.arc(900, 980, 60, 0, 2*math.pi); c.fill()
    c.set_line_width(10); c.set_source_rgba(*col(hexc('8a93a3'), k=f))
    for a in range(3): c.move_to(900, 980); c.line_to(900 + 70*math.cos(a*2.09 + o*6), 980 + 70*math.sin(a*2.09 + o*6)); c.stroke()
    c.restore()
    hazard(c, fx0, fy1 - 30, fx1 - fx0, 30)
    if vitre:                                                            # hublot d'observation au fond
        rrect(c, 440, 640, 200, 90, 14); c.set_source_rgba(0.35, 0.6, 0.7, 0.35*f); c.fill()
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(4); c.move_to(460, 700); c.line_to(500, 655); c.stroke()
    c.set_source_rgba(0.04, 0.04, 0.05, 1); rrect(c, 430, 760, 220, 56, 8); c.fill()
    text(c, nom, 540, 800, 34, RED, fnt='DejaVu Sans Mono', bold=True)
    g = cairo.RadialGradient(540, fy0, 20, 540, 1300, 900)                # plafonnier
    g.add_color_stop_rgba(0, 1, 0.96, 0.85, 0.30*f); g.add_color_stop_rgba(1, 1, 0.96, 0.85, 0); c.set_source(g); c.paint()
    c.rectangle(470, fy0 - 30, 140, 16); c.set_source_rgba(1, 0.96, 0.85, 0.9*f); c.fill()

# ===================================================================== accroche (cold open) + boucle (ajout 01/12/2026)
def accroche(c, t, texte, d0=1.5):
    """Surimpression de l'accroche : flash rouge, texte enorme qui tremble (2 lignes max, separees par \\n)."""
    u = clamp(t / d0)
    c.set_source_rgba(0.9, 0.0, 0.05, 0.35*(1 - u) + 0.12*abs(math.sin(t*18))); c.paint()
    c.set_source_rgba(0, 0, 0, 0.45); c.paint()
    dx, dy = math.sin(t*61)*8, math.cos(t*53)*8
    lignes = texte.split("\n"); sc = 1.25 - 0.25*eout(seg(t, 0, 0.18))
    c.save(); c.translate(540 + dx, 640 + dy); c.scale(sc, sc)
    for i, l in enumerate(lignes):
        taille = 118 if len(l) <= 14 else 92
        text(c, l, 0, i*150 - (len(lignes) - 1)*75, taille, BLANC if i < len(lignes) - 1 else YEL, stroke=14)
    c.restore()

def avec_accroche(dessin_ep, t_source, duree_ep, texte, d0=1.5, fondu=0.35):
    """Enveloppe un episode : 0..d0 = accroche (image de l'episode a t_source, legerement zoomee + texte),
    puis l'episode decale de d0, et dans les `fondu` dernieres secondes retour sur l'image d'accroche
    (boucle : la fin s'enchaine sur le debut). Renvoie (dessin, duree_totale)."""
    total = d0 + duree_ep
    def frame_accroche(c, t):
        c.save(); z = 1.06 + 0.04*t; c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
        dessin_ep(c, t_source); c.restore()          # image figee, le zoom fait le mouvement
    def dessin(c, t):
        if t < d0:
            frame_accroche(c, t); accroche(c, t, texte, d0)
        else:
            dessin_ep(c, t - d0)
            if t > total - fondu:                    # boucle : on retrouve la premiere image
                a = seg(t, total - fondu, total)
                surf = c.get_target().create_similar(cairo.CONTENT_COLOR_ALPHA, W, H)
                cs = cairo.Context(surf); frame_accroche(cs, 0.0)
                c.set_source_surface(surf, 0, 0); c.paint_with_alpha(a)
    return dessin, total

TEXTES_ACCROCHE = {"fr": "IL N'AURAIT JAMAIS DÛ\nREGARDER…", "en": "HE SHOULD NEVER\nHAVE LOOKED…", "es": "NUNCA DEBIÓ\nMIRAR…"}   # exemple SCP-096

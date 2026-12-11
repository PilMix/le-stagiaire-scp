"""SCP v2 (style du 11/12/2026) : 096, 173, 106 redessines + _passes (volume : ombre, contre-jour, croissants, matiere).
Dessins originaux d apres les descriptions ecrites des articles (CC BY-SA 3.0) ; 173 n est PAS la sculpture d origine."""
import math, random, cairo
from scp_lib import hexc, shadowed

def _mode(c, mode, col, a=1.0, rim=None):
    if mode == 'ombre': c.set_source_rgba(0, 0, 0, a)
    elif mode == 'rim': c.set_source_rgba(*rim)
    else: c.set_source_rgba(*col)

_GRAIN = {}
def _grain(kind):
    """Texture de matiere (cache) : 'peau' fine, 'beton' grossiere, 'goudron' brillante."""
    if kind in _GRAIN: return _GRAIN[kind]
    import numpy as np
    rng = np.random.default_rng({'peau': 1, 'beton': 2, 'goudron': 3}[kind])
    h, w = 1920, 1080
    if kind == 'beton':
        n = rng.random((h//3, w//3)); n = np.kron(n, np.ones((3, 3)))[:h, :w]
        n = (n - .5) * 1.6 + (rng.random((h, w)) - .5) * .6
    elif kind == 'peau':
        n = (rng.random((h//2, w//2)) - .5); n = np.kron(n, np.ones((2, 2)))[:h, :w] * .9
    else:
        n = (rng.random((h, w)) - .5) * .5
    a = np.clip(np.abs(n), 0, 1); v = (n > 0).astype(np.float32)
    buf = np.zeros((h, w, 4), np.uint8)
    buf[..., 3] = (a * 255).astype(np.uint8)
    for ch in range(3): buf[..., ch] = (v * a * 255).astype(np.uint8)   # premultiplie : blanc si n>0, noir sinon
    surf = cairo.ImageSurface.create_for_data(memoryview(buf).cast('B'), cairo.FORMAT_ARGB32, w, h)
    _GRAIN[kind] = (surf, buf); return _GRAIN[kind]

def _passes(c, f, s, rim=None, mat=None, fy=None, haut=900):
    c.save(); c.translate(10*s, 14*s); f(c, 'ombre'); c.restore()
    if rim: c.save(); c.translate(-6*s, -4*s); f(c, 'rim'); c.restore()
    c.push_group(); f(c, 'normal'); fig = c.pop_group()
    c.set_source(fig); c.paint()
    if not mat: return
    # volume : croissant d'ombre en bas a droite, croissant de lumiere en haut a gauche (meme technique que le papier decoupe en relief)
    for (dx, dy, rgb, a) in ((16*s, 18*s, (0, 0, 0), .42), (-6*s, -7*s, (1, .97, .9), .30)):
        c.push_group(); c.set_source_rgba(*rgb, a); c.mask(fig)
        c.set_operator(cairo.OPERATOR_DEST_OUT); c.save(); c.translate(dx, dy); c.set_source(fig); c.paint(); c.restore()
        c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
    # occlusion vers les pieds + texture de matiere
    if fy is not None:
        g = cairo.LinearGradient(0, fy - haut*.45*s, 0, fy)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .45)
        c.push_group(); c.set_source(g); c.mask(fig); c.pop_group_to_source(); c.paint()
    surf, _ = _grain(mat)
    c.push_group(); c.save(); c.identity_matrix(); c.set_source_surface(surf, 0, 0); c.restore(); c.mask(fig); c.pop_group_to_source()
    c.paint_with_alpha({'peau': .22, 'beton': .42, 'goudron': .25}[mat])

# ------------------------------------------------------------------ SCP-096 : voute, un bras au sol, une main sur le visage
def scp096(c, cx, fy, s=1.0, t=0.0, rim=None):
    P, PS, PD = hexc('ddd8cc'), hexc('b3ad9f'), hexc('8d8778')
    br = 4*math.sin(t*1.3)
    def f(c, mode):
        k = lambda col: _mode(c, mode, col, .45, rim)
        c.save(); c.translate(cx, fy); c.scale(s, s)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for sd in (-1, 1):   # jambes tres longues, genoux saillants
            c.move_to(sd*28, -470); c.curve_to(sd*66, -330, sd*74, -260, sd*58, -230)
            c.curve_to(sd*48, -150, sd*42, -60, sd*50, 0); c.line_to(sd*84, 6); c.line_to(sd*14, 10)
            c.curve_to(sd*22, -80, sd*26, -170, sd*30, -230); c.curve_to(sd*20, -300, sd*8, -400, sd*4, -470); c.close_path(); k(P); c.fill()
        # bras gauche ecran : pend jusqu'au sol
        c.set_line_width(34); k(PS if mode == 'normal' else P)
        c.move_to(-78, -748 + br); c.line_to(-128, -430); c.line_to(-112, -90); c.stroke()
        c.set_line_width(11)
        for i in range(4):
            c.move_to(-112, -90); c.curve_to(-118 + i*8, -40, -126 + i*12, -10, -132 + i*14, 18 - abs(i-1.5)*8); c.stroke()
        # torse etroit et voute, epaules osseuses plus hautes que la tete
        c.move_to(-48, -470); c.curve_to(-70, -560, -96, -700, -82, -770 + br); c.curve_to(-40, -800, 40, -800, 82, -770 + br)
        c.curve_to(96, -700, 70, -560, 48, -470); c.close_path(); k(P); c.fill()
        # tete qui pend en avant, plus bas que les epaules
        c.set_line_width(26); k(P); c.move_to(0, -780 + br); c.line_to(10, -830 + br); c.stroke()
        c.save(); c.translate(14, -868 + br); c.rotate(.25); c.scale(1, 1.25); c.arc(0, 0, 50, 0, 2*math.pi); c.restore(); k(P); c.fill_preserve()
        if mode == 'normal': c.set_source_rgba(*PD); c.set_line_width(6); c.stroke()
        else: c.new_path()
        if mode == 'normal':   # ombre portee des epaules sur la tete qui pend
            c.set_source_rgba(0, 0, 0, .22); pass
        # bras droit ecran : replie, la main plaquee sur le visage
        if mode == 'normal':
            c.set_line_width(40); c.set_source_rgba(*PD); c.move_to(78, -748 + br); c.line_to(150, -600); c.line_to(54, -846 + br); c.stroke()
        c.set_line_width(30); k(PS if mode == 'normal' else P)
        c.move_to(78, -748 + br); c.line_to(150, -600); c.line_to(54, -846 + br); c.stroke()
        c.set_line_width(13); k(PS if mode == 'normal' else P)
        for i in range(4):
            x0 = 56 - i*3; c.move_to(x0, -846 + br - i*10); c.curve_to(x0 - 25, -856 - i*12, x0 - 50, -870 - i*14, x0 - 72 + i*4, -884 - i*12 + br); c.stroke()
        if mode == 'normal':
            c.set_source_rgba(*PD); c.set_line_width(5)
            for i in range(4):
                yy = -660 + i*38; c.move_to(-46, yy); c.curve_to(-14, yy + 14, 16, yy + 14, 48, yy - 4); c.stroke()
            for sx in (-1, 1): c.move_to(sx*30, -780); c.line_to(sx*70, -768); c.stroke()   # clavicules
            for sx in (-1, 1):   # genoux noueux
                c.set_source_rgba(*PD); c.set_line_width(4); c.arc(sx*50, -232, 16, math.pi*.1, math.pi*.9); c.stroke()
                c.move_to(sx*44, -300); c.curve_to(sx*50, -280, sx*54, -260, sx*52, -248); c.stroke()
            c.set_source_rgba(.45, .52, .62, .45); c.set_line_width(3)    # veines bleutees sur le bras qui pend
            c.move_to(-120, -420); c.curve_to(-126, -340, -114, -260, -118, -170); c.stroke()
            c.move_to(-124, -360); c.curve_to(-132, -320, -128, -300, -122, -280); c.stroke()
            c.set_source_rgba(*PD); c.set_line_width(3)                     # plis du cou
            for i in range(3): c.move_to(-6, -796 - i*10 + br); c.line_to(16, -800 - i*10 + br); c.stroke()
            c.set_source_rgba(.35, .32, .28, .9)                            # ongles sales
            for i in range(4): c.arc(-132 + i*14, 18 - abs(i-1.5)*8, 4, 0, 2*math.pi); c.fill()
            c.set_source_rgba(.05, .04, .04, .85)     # entre les doigts : une bouche ouverte, noire
            c.save(); c.translate(-6, -828 + br); c.scale(1, 1.7); c.arc(0, 0, 11, 0, 2*math.pi); c.restore(); c.fill()
        c.restore()
    _passes(c, f, s, rim, 'peau', fy, 900)

# ------------------------------------------------------------------ SCP-173 : beton et ferraille, visage peint a la bombe
def scp173(c, cx, fy, s=1.0, t=0.0, rim=None):
    B, B2, B3 = hexc('8e8a80'), hexc('6f6b62'), hexc('4d4a44')
    RB = (.55, .12, .08)
    def f(c, mode):
        k = lambda col: _mode(c, mode, col, .45, rim)
        c.save(); c.translate(cx, fy); c.scale(s, s)
        r = random.Random(173)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        # jambes en colonnes inegales
        for (x0, w) in ((-58, 50), (14, 56)):
            c.move_to(x0, -360); c.line_to(x0 - 6, 0); c.line_to(x0 + w + 6, 0); c.line_to(x0 + w, -360); c.close_path(); k(B2 if mode == 'normal' else B); c.fill()
        # torse grossier, legerement penche
        pts = [(-92, -340), (-104, -520), (-86, -690), (-40, -720), (60, -716), (98, -680), (90, -520), (100, -340)]
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(p[0] + r.uniform(-8, 8), p[1] + r.uniform(-6, 6))
        c.close_path(); k(B); c.fill()
        # bras trop longs, raides, colles au corps, mains en blocs
        c.set_line_width(40); k(B)
        c.move_to(-100, -680); c.line_to(-132, -380); c.line_to(-128, -250); c.stroke()
        c.move_to(96, -680); c.line_to(124, -400); c.line_to(130, -280); c.stroke()
        # ferrailles qui sortent du beton
        c.set_line_width(10); k(B3 if mode == 'normal' else B)
        for (x0, y0, x1, y1) in ((-60, -716, -90, -800), (50, -712, 96, -790), (-128, -250, -150, -200), (128, -440, 180, -460)):
            c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
        # tete : bloc bossele, allonge, trop grand
        hp = [(-74, -700), (-92, -800), (-70, -900), (0, -930), (72, -900), (90, -800), (70, -700)]
        c.move_to(*hp[0])
        for p in hp[1:]: c.line_to(p[0] + r.uniform(-6, 6), p[1] + r.uniform(-6, 6))
        c.close_path(); k(B); c.fill()
        if mode == 'normal':
            c.set_source_rgba(*B3); c.set_line_width(4)
            for (x, y) in ((-60, -560), (40, -440), (60, -680), (-30, -880)):
                c.move_to(x, y)
                for _ in range(4): x += r.uniform(-18, 18); y += r.uniform(10, 30); c.line_to(x, y)
                c.stroke()
            c.set_source_rgba(*B3[:3], .5); c.set_line_width(2)                 # marques de coffrage
            for yy in range(-690, -340, 58): c.move_to(-98, yy + r.uniform(-4, 4)); c.line_to(96, yy + r.uniform(-4, 4)); c.stroke()
            for (x0, y0, x1, y1) in ((-60, -716, -90, -800), (50, -712, 96, -790), (128, -440, 180, -460)):   # rouille qui coule
                g = cairo.LinearGradient(0, y0, 0, y0 + 120); g.add_color_stop_rgba(0, .55, .27, .1, .75); g.add_color_stop_rgba(1, .55, .27, .1, 0)
                c.set_source(g); c.set_line_width(9); c.move_to(x0, y0); c.line_to(x0 + 2, y0 + 120); c.stroke()
            c.set_source_rgba(.78, .76, .70, 1)                              # eclats plus clairs
            for (x, y) in ((70, -600), (-88, -470), (40, -880), (-70, -380)):
                c.move_to(x, y); c.line_to(x + 18, y + 4); c.line_to(x + 12, y + 18); c.line_to(x - 4, y + 12); c.close_path(); c.fill()
            c.set_source_rgba(*B2)
            for _ in range(30): c.arc(r.uniform(-90, 90), r.uniform(-700, -360), r.uniform(3, 8), 0, 2*math.pi); c.fill()
            # visage : deux grandes taches sombres a la bombe, qui coulent ; une entaille a la place de la bouche
            for sx, ry in ((-34, 30), (36, 26)):
                c.set_source_rgba(*RB, .92); c.save(); c.translate(sx, -830); c.scale(1, 1.25); c.arc(0, 0, ry, 0, 2*math.pi); c.restore(); c.fill()
                c.set_source_rgba(.08, .03, .02, 1); c.arc(sx + 3, -826, 9, 0, 2*math.pi); c.fill()
                c.set_source_rgba(*RB, .85); c.set_line_width(6)
                for d in (-10, 8): c.move_to(sx + d, -800); c.line_to(sx + d + 1, -760 - r.uniform(0, 30)); c.stroke()
            c.set_source_rgba(.12, .05, .04, .9); c.set_line_width(7); c.move_to(-30, -745); c.line_to(34, -752); c.stroke()
            c.set_source_rgba(.20, .38, .16, .6); c.set_line_width(12)                     # trace verte de bombe sur la poitrine
            c.move_to(-60, -620); c.curve_to(-20, -600, 10, -650, 60, -610); c.stroke()
        c.restore()
    _passes(c, f, s, rim, 'beton', fy, 930)

# ------------------------------------------------------------------ SCP-106 : vieil homme qui fond, sourire trop large
def scp106(c, cx, fy, s=1.0, t=0.0, rim=None, enfonce=0.0):
    N, N2, YX = hexc('1d1a17'), hexc('3b3027'), hexc('e9e3c9')
    def f(c, mode):
        k = lambda col: _mode(c, mode, col, .45, rim)
        c.save(); c.translate(cx, fy + enfonce*500*s); c.scale(s, s)
        # corps maigre voute, bords qui coulent
        c.move_to(-70, 0); c.curve_to(-90, -200, -130, -380, -80, -520); c.curve_to(-40, -600, 60, -610, 90, -520)
        c.curve_to(120, -400, 100, -200, 80, 0); c.close_path(); k(N); c.fill()
        # bras longs, mains crochues
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(34); k(N)
        c.move_to(-80, -500); c.curve_to(-160, -420, -190, -300, -170, -220); c.stroke()
        c.move_to(88, -500); c.curve_to(160, -420, 210, -330, 230, -260); c.stroke()
        c.set_line_width(10)
        for i in range(4):
            c.move_to(230, -260); c.line_to(236 + i*10, -205 + abs(i-1.5)*6); c.stroke()
            c.move_to(-170, -220); c.line_to(-185 + i*8, -170 + abs(i-1.5)*6); c.stroke()
        # tete penchee
        c.save(); c.translate(20, -640); c.rotate(.15); c.scale(1, 1.15); c.arc(0, 0, 78, 0, 2*math.pi); c.restore(); k(N); c.fill()
        if mode == 'normal':
            # coulures noires et rouille
            r = random.Random(106)
            for _ in range(14):
                x = r.uniform(-90, 100); y = r.uniform(-560, -60); L = r.uniform(30, 90)
                c.set_source_rgba(*N2); c.set_line_width(r.uniform(6, 12)); c.move_to(x, y); c.line_to(x + r.uniform(-4, 4), y + L); c.stroke()
                c.arc(x, y + L, 7, 0, 2*math.pi); c.fill()
            c.set_source_rgba(1, 1, 1, .16); c.set_line_width(7)              # reflets brillants (matiere goudron)
            for (x, y, L) in ((-60, -480, 160), (-78, -300, 120), (52, -560, 80), (-40, -160, 90)):
                c.move_to(x, y); c.curve_to(x - 6, y + L*.3, x - 6, y + L*.7, x - 2, y + L); c.stroke()
            for _ in range(9):                                               # bulles
                x, y, rr = r.uniform(-80, 90), r.uniform(-540, -80), r.uniform(5, 11)
                c.set_source_rgba(*N2); c.arc(x, y, rr, 0, 2*math.pi); c.fill()
                c.set_source_rgba(1, 1, 1, .35); c.arc(x - rr*.3, y - rr*.3, rr*.3, 0, 2*math.pi); c.fill()
            c.set_source_rgba(.42, .18, .07, .55); c.set_line_width(3)       # rides rouille sur le crane
            for i in range(3): c.move_to(-30, -700 + i*12); c.curve_to(0, -708 + i*12, 40, -708 + i*12, 70, -698 + i*12); c.stroke()
            # yeux pales enfonces + sourire trop large
            for sx in (-14, 48):
                c.set_source_rgba(*YX); c.save(); c.translate(sx, -652); c.scale(1.4, .7); c.arc(0, 0, 9, 0, 2*math.pi); c.restore(); c.fill()
            c.set_source_rgba(*YX); c.set_line_width(5)
            c.move_to(-34, -606); c.curve_to(0, -578, 50, -578, 84, -612); c.stroke()
            for i in range(9):
                x = -26 + i*12; c.move_to(x, -598 + abs(i - 4)**1.3); c.line_to(x, -588 + abs(i - 4)**1.3); c.stroke()
        c.restore()
    _passes(c, f, s, rim, 'goudron', fy + enfonce*500*s, 700)
    # flaque noire au sol
    c.save(); c.translate(cx, fy); c.scale(s, s*.22); c.arc(0, 0, 260, 0, 2*math.pi); c.restore()
    c.set_source_rgba(.36, .18, .08, .8); c.fill_preserve(); c.set_source_rgba(.04, .03, .03, .95); c.save(); c.restore(); c.fill()
    c.save(); c.translate(cx, fy); c.scale(s*.85, s*.17); c.arc(0, 0, 260, 0, 2*math.pi); c.restore(); c.set_source_rgba(.03, .02, .02, 1); c.fill()
    c.set_source_rgba(1, 1, 1, .18); c.set_line_width(3*s)                   # reflets sur la flaque
    for (rx, ry, a0) in ((150, 30, 3.5), (200, 40, 3.7), (110, 22, .3)):
        c.save(); c.translate(cx - 30*s, fy); c.scale(s, s*.22); c.arc(0, 0, rx*1.0, a0, a0 + .9); c.restore(); c.stroke()
    for (dx, dr) in ((-190, 14), (170, 10), (230, 7)):                         # petites flaques autour
        c.save(); c.translate(cx + dx*s, fy + 10*s); c.scale(s, s*.3); c.arc(0, 0, dr*2, 0, 2*math.pi); c.restore(); c.set_source_rgba(.04, .03, .03, .95); c.fill()

def yeux_noir(c, x, y, s=1.0, col=(1, .9, .7), a=1.0, ecart=40):
    """Deux yeux qui brillent dans le noir (montrer moins)."""
    for sx in (-ecart, ecart):
        g = cairo.RadialGradient(x + sx*s, y, 0, x + sx*s, y, 40*s)
        g.add_color_stop_rgba(0, *col, .55*a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x + sx*s, y, 40*s, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*col, a); c.save(); c.translate(x + sx*s, y); c.scale(1.5, .8); c.arc(0, 0, 8*s, 0, 2*math.pi); c.restore(); c.fill()

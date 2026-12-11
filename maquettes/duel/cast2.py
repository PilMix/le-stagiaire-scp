"""Casting DUEL v2 (11/12/2026) : 20 SCP dessines a la main en code, ORIGINAUX, d'apres la description ecrite des articles
(SCP Wiki, CC BY-SA 3.0). Aucune image reprise. Chaque SCP a sa palette propre. Signature : (c, cx, fy, s=1, t=0), fy = sol."""
import math, cairo
from scp_lib import hexc, rrect, text, INK
from cast import _g, _rg, _ell, _membre

def glow(c, x, y, r, col, a=.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *col[:3], 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def _poly(c, pts):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()

def _dents(c, x0, x1, y, n, h, col, sens=1):
    c.set_source_rgba(*col); w = (x1 - x0)/n
    for i in range(n):
        x = x0 + i*w; hh = h*(.7 + .3*math.sin(i*2.3)**2)
        _poly(c, [(x + w*.1, y), (x + w*.5, y + sens*hh), (x + w*.9, y)]); c.fill()

# ---------------------------------------------------------------- SCP-682 « Le Reptile indestructible »  palette olive / ocre / orange
def scp682(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*.92, s*.92)
    M1, M2, M3, BEL = hexc('5b6a3c'), hexc('2b3219'), hexc('7d8a4c'), hexc('c2a868')
    for sd in (-1, 1): _membre(c, [(sd*230, -230), (sd*300, -110), (sd*275, -15)], 100, M2)
    _rg(c, -60, -340, 340, M3, M2); _ell(c, 0, -300, 300, 205); c.fill()
    _g(c, 0, -300, 0, -110, BEL, hexc('7e6b3c')); _ell(c, 0, -205, 205, 105); c.fill()
    c.set_source_rgba(*hexc('5a4a28', .6)); c.set_line_width(5)
    for i in range(6): y = -270 + i*26; c.move_to(-150 + i*12, y); c.curve_to(-50, y + 8, 50, y + 8, 150 - i*12, y); c.stroke()
    c.set_source_rgba(*hexc('1a1f0e', .45)); c.set_line_width(4)
    for i in range(26):
        x = -250 + (i*97) % 500; y = -420 + (i*53) % 160
        c.arc(x, y, 16, math.pi*1.1, math.pi*1.9); c.stroke()
    c.set_source_rgba(*hexc('c98f78', .85)); c.set_line_width(7)                     # cicatrices
    for (x0, y0, x1, y1) in ((-210, -410, -120, -350), (120, -430, 220, -380), (150, -300, 230, -260)):
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.set_source_rgba(*M2)
    for i in range(8):
        x = -230 + i*66; hh = 70 + 30*math.cos((i - 3.5)*.5)
        _poly(c, [(x - 28, -470 + abs(i - 3.5)*10), (x + 6, -470 - hh + abs(i - 3.5)*12), (x + 30, -470 + abs(i - 3.5)*10)]); c.fill()
    for sd in (-1, 1):                                                                 # bras avant + griffes
        _membre(c, [(sd*170, -260), (sd*255, -130), (sd*245, -18)], 84, M1)
        for k in (-1, 0, 1):
            c.set_source_rgba(*hexc('eae0c4')); _poly(c, [(sd*245 + k*26 - 9, -12), (sd*245 + k*30, 14), (sd*245 + k*26 + 9, -12)]); c.fill()
    c.set_source_rgba(*hexc('3a0b0b')); _ell(c, 0, -515, 170, 72); c.fill()            # gueule
    glow(c, 0, -510, 140, hexc('ff5a1f'), .35)
    _rg(c, 0, -430, 200, M1, M2); _ell(c, 0, -440, 182, 50); c.fill()
    _dents(c, -150, 150, -486, 11, 32, hexc('efe6cc'), -1)
    _rg(c, -40, -650, 230, M3, M2); _ell(c, 0, -612, 200, 100); c.fill()
    _dents(c, -165, 165, -530, 12, 40, hexc('f4ecd4'), 1)
    for sd in (-1, 1):
        glow(c, sd*88, -640, 60, hexc('ffb01f'), .7)
        c.set_source_rgba(*hexc('ffb32a')); _ell(c, sd*88, -640, 30, 17); c.fill()
        c.set_source_rgba(*INK); _ell(c, sd*88, -640, 6, 16); c.fill()
        c.set_source_rgba(*M2); c.set_line_width(16); c.move_to(sd*40, -684); c.line_to(sd*135, -664); c.stroke()
        c.set_source_rgba(*INK); _ell(c, sd*30, -700, 8, 5); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-087 « L'Escalier »  palette beton vert-gris + ampoule chaude
def scp087(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.set_source_rgba(*hexc('111412')); rrect(c, -250, -800, 500, 800, 16); c.fill()
    for i in range(14):
        z = .84**i; w = 470*z; y = -40 - (1 - z)*660; l = .1 + .55*z
        c.set_source_rgba(l*.85, l*.95, l*.88, 1); c.rectangle(-w/2, y, w, 24*z); c.fill()
        c.set_source_rgba(l*.4, l*.45, l*.42, 1); c.rectangle(-w/2, y + 24*z, w, 18*z); c.fill()
    c.set_source_rgba(*hexc('2c332e')); c.set_line_width(10)
    c.move_to(-225, -30); c.line_to(-26, -690); c.stroke(); c.move_to(225, -30); c.line_to(26, -690); c.stroke()
    for sd in (-1, 1):
        for i in range(6): z = .8**i; c.set_line_width(5*z); c.move_to(sd*(215*z + 10), -40 - (1 - z)*640); c.line_to(sd*(215*z + 10), -110 - (1 - z)*640); c.stroke()
    glow(c, 0, -770, 260, hexc('ffcf7a'), .55)
    c.set_source_rgba(*hexc('fff2c8')); c.arc(0, -770, 16, 0, 2*math.pi); c.fill()
    glow(c, 0, -665, 40, hexc('ffffff'), .25)
    c.set_source_rgba(*hexc('ece8de')); _ell(c, 0, -665, 18, 23); c.fill()             # le visage, tout en bas
    c.set_source_rgba(*INK); _ell(c, -6, -669, 4, 6); c.fill(); _ell(c, 6, -669, 4, 6); c.fill(); _ell(c, 0, -653, 3, 5); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-1471 « MalO »  palette noir / os / cyan d'ecran
def scp1471(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    N, N2 = hexc('2a2b31'), hexc('09090c')
    for sd in (-1, 1): _membre(c, [(sd*55, -380), (sd*75, -200), (sd*62, -20)], 62, N2)
    _g(c, -160, 0, 160, 0, N, N2)
    c.move_to(-175, -690); c.curve_to(-210, -500, -140, -380, -95, -330); c.line_to(95, -330); c.curve_to(140, -380, 210, -500, 175, -690); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('3c3d45', .8)); c.set_line_width(3)                       # poils
    for i in range(40):
        x = -160 + (i*41) % 320; y = -660 + (i*67) % 320
        c.move_to(x, y); c.line_to(x + 6, y + 22); c.stroke()
    for sd in (-1, 1):
        _membre(c, [(sd*165, -660), (sd*240, -490), (sd*238, -260)], 50, N2)
        for k in (-1.5, -.5, .5, 1.5): _membre(c, [(sd*238, -262), (sd*238 + k*14, -170)], 9, N2)
    glow(c, 238, -300, 110, hexc('4fe3ff'), .45)                                        # le telephone qui eclaire
    c.set_source_rgba(*hexc('0e1a22')); rrect(c, 205, -360, 66, 118, 10); c.fill()
    c.set_source_rgba(*hexc('8af0ff')); rrect(c, 211, -352, 54, 102, 6); c.fill()
    c.set_source_rgba(*hexc('e8e2d2')); c.move_to(-72, -770); c.curve_to(-95, -870, 95, -870, 72, -770)
    c.curve_to(62, -705, 30, -642, 0, -620); c.curve_to(-30, -642, -62, -705, -72, -770); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*hexc('e8e2d2')); _poly(c, [(sd*52, -820), (sd*86, -900), (sd*28, -840)]); c.fill()
        c.set_source_rgba(*hexc('0a0a0a')); _ell(c, sd*30, -770, 17, 21); c.fill()
        c.set_source_rgba(*hexc('d6f8ff', .9)); c.arc(sd*30, -768, 4, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('0a0a0a')); _ell(c, 0, -662, 10, 7); c.fill()
    c.set_source_rgba(*hexc('a49c88')); c.set_line_width(3); c.move_to(-40, -700); c.line_to(-20, -690); c.stroke()
    c.restore()

# ---------------------------------------------------------------- SCP-529 « Josie la demi-chatte »  palette roux tigre / creme
def scp529(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*1.3, s*1.3)
    O, O2, CR = hexc('e0903e'), hexc('9a561a'), hexc('f6ead8')
    c.save(); c.rectangle(-400, -600, 470, 700); c.clip()                               # coupee net a x = 70
    _g(c, -140, -300, 160, -80, O, O2); _ell(c, 40, -175, 170, 100); c.fill()
    c.set_source_rgba(*O2); c.set_line_width(14)
    for x in (-20, 20, 60): c.move_to(x, -270); c.curve_to(x + 10, -230, x - 6, -200, x + 4, -170); c.stroke()
    c.restore()
    glow(c, 70, -180, 70, hexc('9fe6ff'), .5)
    c.set_source_rgba(*hexc('c8f4ff', .9)); c.set_line_width(3); c.move_to(70, -270); c.line_to(70, -78); c.stroke()
    for sd in (-1, .2): _membre(c, [(sd*60 - 30, -120), (sd*60 - 28, -20)], 40, O2)
    for sd in (-1, .2): c.set_source_rgba(*CR); _ell(c, sd*60 - 28, -14, 27, 14); c.fill()
    _rg(c, -40, -330, 110, O, O2); _ell(c, -40, -330, 108, 94); c.fill()
    for sd in (-1, 1):
        x = -40 + sd*58
        c.set_source_rgba(*O); _poly(c, [(x - 28*sd, -400), (x + 34*sd, -468), (x + 32*sd, -372)]); c.fill()
        c.set_source_rgba(*hexc('f2a8a0')); _poly(c, [(x - 10*sd, -398), (x + 26*sd, -446), (x + 24*sd, -382)]); c.fill()
    c.set_source_rgba(*O2); c.set_line_width(10)
    for k in (-1, 0, 1): c.move_to(-40 + k*28, -422); c.line_to(-40 + k*22, -384); c.stroke()
    c.set_source_rgba(*CR); _ell(c, -40, -290, 54, 38); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*hexc('b6d958')); _ell(c, -40 + sd*40, -340, 22, 24); c.fill()
        c.set_source_rgba(*INK); _ell(c, -40 + sd*40, -338, 7, 18); c.fill()
        c.set_source_rgba(1, 1, 1, .9); c.arc(-40 + sd*40 - 6, -348, 5, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('d86a6a')); _poly(c, [(-52, -306), (-28, -306), (-40, -292)]); c.fill()
    c.set_source_rgba(1, 1, 1, .85); c.set_line_width(3)
    for sd in (-1, 1):
        for k in (-1, 0, 1): c.move_to(-40 + sd*50, -292 + k*10); c.line_to(-40 + sd*130, -300 + k*22); c.stroke()
    c.restore()

# ---------------------------------------------------------------- SCP-500 « La Panacee »  palette ambre / rouge / blanc pharmacie
def scp500(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    glow(c, 0, -330, 330, hexc('ff6a6a'), .25)
    _g(c, -150, 0, 150, 0, hexc('d1842e', .97), hexc('6e3a0c', .97)); rrect(c, -150, -520, 300, 520, 40); c.fill()
    c.set_source_rgba(*hexc('f5f2ea')); rrect(c, -122, -400, 244, 210, 12); c.fill()
    c.set_source_rgba(*hexc('d6243a')); rrect(c, -122, -400, 244, 46, 12); c.fill()
    text(c, "SCP-500", 0, -307, 46, INK, fnt='Archivo Black'); text(c, "47 restantes", 0, -236, 26, hexc('d6243a'), fnt='Archivo Black')
    _g(c, -110, 0, 110, 0, hexc('ffffff'), hexc('b8b8b8')); rrect(c, -118, -624, 236, 112, 22); c.fill()
    c.set_source_rgba(0, 0, 0, .15); c.set_line_width(4)
    for i in range(9): c.move_to(-100 + i*25, -620); c.line_to(-100 + i*25, -516); c.stroke()
    c.set_source_rgba(1, 1, 1, .3); rrect(c, -128, -500, 36, 460, 18); c.fill()
    for (x, y, a) in ((-215, -50, .4), (205, -40, -.3), (262, -130, .9), (-260, -140, -.8)):
        c.save(); c.translate(x, y); c.rotate(a)
        _g(c, -46, 0, 46, 0, hexc('ff6464'), hexc('a3101a')); rrect(c, -48, -21, 96, 42, 21); c.fill()
        c.set_source_rgba(1, 1, 1, .55); rrect(c, -36, -14, 32, 8, 4); c.fill(); c.restore()
    c.restore()

# ---------------------------------------------------------------- SCP-939 « Aux mille voix »  palette rouge chair translucide / creme
def scp939(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx + 150*s, fy); c.scale(s*.95, s*.95)
    R1, R2, R3 = hexc('d04a46', .96), hexc('5a1010', .96), hexc('ff8a76')
    glow(c, 0, -280, 330, hexc('ff3a2a'), .25)
    for x in (-180, -100, 120, 200): _membre(c, [(x, -250), (x - 28, -130), (x + 12, -10)], 36, R2)
    _rg(c, -40, -320, 270, R3, R2); _ell(c, 20, -300, 235, 92); c.fill()
    c.set_source_rgba(1, .8, .75, .3); c.set_line_width(5)
    for i in range(7): x = -150 + i*55; c.move_to(x, -365); c.curve_to(x + 12, -320, x - 10, -290, x, -250); c.stroke()
    c.save(); c.translate(-190, -350); c.rotate(.12)
    _rg(c, -60, -10, 170, R3, R2)
    c.move_to(20, -64); c.curve_to(-120, -78, -230, -34, -262, 14); c.curve_to(-228, 46, -110, 62, 20, 58); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('1c0505')); _poly(c, [(-30, 8), (-250, 22), (-30, 40)]); c.fill()
    _dents(c, -230, -40, 10, 13, 15, hexc('f2e6cf'), 1)
    _dents(c, -230, -40, 38, 13, 13, hexc('f2e6cf'), -1)
    c.set_source_rgba(1, .85, .8, .5); _ell(c, -120, -40, 50, 8); c.fill()        # pas d'yeux : un crane lisse
    c.restore()
    c.set_source_rgba(1, 1, 1, .55); c.set_line_width(5)                         # ondes de voix
    for r in (40, 70, 100): c.arc(-430, -360, r, math.pi - .6, math.pi + .6); c.stroke()
    c.restore()

# ---------------------------------------------------------------- SCP-060 « Le Squelette de feu »  palette braise / os chaud
def scp060(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    glow(c, 0, -360, 420, hexc('ff6a10'), .45)
    for col, sc in ((hexc('c4280a', .7), 1.3), (hexc('ff7a14', .8), 1.08), (hexc('ffc23a', .85), .8)):
        c.set_source_rgba(*col)
        for i in range(13):
            x = -150 + i*25; hgt = 620 + 120*math.sin(i*1.7 + t*6)
            c.move_to(x - 40*sc, 0); c.curve_to(x - 50*sc, -hgt*.5, x + 10*math.sin(t*5 + i), -hgt*sc, x, -hgt*sc)
            c.curve_to(x + 30*sc, -hgt*.5, x + 50*sc, -200, x + 40*sc, 0); c.fill()
    B = hexc('fbecd0')
    for sd in (-1, 1): _membre(c, [(sd*36, -330), (sd*44, -170), (sd*46, -20)], 18, B)
    c.set_source_rgba(*B); c.set_line_width(14); c.move_to(0, -580); c.line_to(0, -330); c.stroke()
    for i in range(5): y = -560 + i*40; c.move_to(-70 + i*6, y); c.curve_to(-30, y - 16, 30, y - 16, 70 - i*6, y); c.stroke()
    _ell(c, 0, -340, 60, 24); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*80, -570), (sd*140, -450), (sd*170, -330)], 16, B)
    c.set_source_rgba(*B); _ell(c, 0, -660, 60, 70); c.fill(); rrect(c, -36, -620, 72, 46, 10); c.fill()
    c.set_source_rgba(*hexc('2a0c06'))
    for sd in (-1, 1): _ell(c, sd*22, -665, 16, 20); c.fill()
    c.set_line_width(3); c.move_to(-26, -604); c.line_to(26, -604); c.stroke()
    for sd in (-1, 1): glow(c, sd*22, -662, 22, hexc('ffe14a'), .9)
    c.restore()

# ---------------------------------------------------------------- SCP-007 « La Planete »  palette chemise ocre / cosmos
def scp007(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    P, P2, CH, CH2 = hexc('d9a682'), hexc('a9785a'), hexc('c88a3a'), hexc('7e5420')
    for sd in (-1, 1): _membre(c, [(sd*40, -330), (sd*48, -170), (sd*50, -20)], 62, hexc('2f3a55'))
    for sd in (-1, 1): c.set_source_rgba(*hexc('1a1c22')); rrect(c, sd*50 - 40 + sd*8, -40, 80, 40, 16); c.fill()
    _g(c, -130, 0, 130, 0, CH, CH2); rrect(c, -120, -600, 240, 300, 60); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*112, -570), (sd*150, -440), (sd*120, -350)], 56, CH2)
    c.set_source_rgba(*hexc('04060e')); c.arc(0, -445, 100, 0, 2*math.pi); c.fill()   # la planete dans le ventre
    glow(c, 0, -445, 100, hexc('3a6cff'), .35)
    for i in range(16):
        a = i*2.4; c.set_source_rgba(1, 1, 1, .8); c.arc(78*math.cos(a), -445 + 78*math.sin(a), 2.5, 0, 2*math.pi); c.fill()
    _rg(c, 0, -445, 62, hexc('49a2f0'), hexc('0d3a7a')); c.arc(0, -445, 58, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('46b860')); _ell(c, -18, -460, 26, 16); c.fill(); _ell(c, 22, -425, 18, 12); c.fill()
    c.set_source_rgba(1, 1, 1, .75); _ell(c, 8, -476, 30, 6); c.fill()
    for sd in (-1, 1): c.set_source_rgba(*P); c.arc(sd*112, -350, 30, 0, 2*math.pi); c.fill()      # mains autour
    c.set_source_rgba(*P2); rrect(c, -26, -640, 52, 50, 10); c.fill()
    _rg(c, 0, -705, 82, P, P2); c.arc(0, -705, 82, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('2a1e16')); c.arc(0, -728, 86, math.pi*1.02, math.pi*1.98); c.fill()
    c.set_source_rgba(*INK)
    for sd in (-1, 1): c.arc(sd*28, -705, 8, 0, 2*math.pi); c.fill()
    c.set_line_width(5); c.move_to(-22, -668); c.curve_to(-8, -660, 8, -660, 22, -668); c.stroke()
    c.restore()

# ---------------------------------------------------------------- SCP-2521 « ●●|●●●●●|●●|● »  palette pictogramme : noir pur / papier / rouge
def scp2521(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    N = hexc('050505')
    c.set_source_rgba(*N); _ell(c, 0, -470, 150, 190); c.fill()
    for (sd, a0) in ((-1, 0), (1, 0), (-1, 1), (1, 1)):                         # quatre longs bras
        y0 = -560 + a0*120
        pts = [(sd*120, y0), (sd*250, y0 - 120 + a0*170), (sd*330, y0 + 60 + a0*120), (sd*360, y0 + 200 + a0*90)]
        _membre(c, pts, 30, N)
        for k in (-1, 0, 1): _membre(c, [pts[-1], (pts[-1][0] + sd*20 + k*16, pts[-1][1] + 60)], 9, N)
    for sd in (-1, 1): _membre(c, [(sd*60, -300), (sd*80, -150), (sd*70, -10)], 40, N)
    c.set_source_rgba(1, 1, 1, 1)
    for sd in (-1, 1): c.arc(sd*48, -540, 18, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*N)
    for sd in (-1, 1): c.arc(sd*48 + 4, -536, 8, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('e8262e')); c.set_line_width(8); c.move_to(-50, -470); c.line_to(50, -470); c.stroke()
    y = -760; x = -250                                                           # le nom, en points et barres
    for g in (2, 5, 2, 1):
        for i in range(g): c.set_source_rgba(*N); c.arc(x, y, 14, 0, 2*math.pi); c.fill(); x += 34
        c.rectangle(x - 6, y - 26, 10, 52); c.fill(); x += 24
    c.restore()

# ---------------------------------------------------------------- SCP-093 « L'Objet de la mer Rouge »  palette cramoisi / argent / reflet gris
def scp093(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _g(c, -200, -760, 200, -40, hexc('e8ebf0'), hexc('6d727c')); _ell(c, 0, -400, 220, 340); c.fill()     # miroir
    _g(c, 0, -720, 0, -80, hexc('3a3f4a'), hexc('15171c')); _ell(c, 0, -400, 188, 306); c.fill()
    c.save(); _ell(c, 0, -400, 188, 306); c.clip()                               # le monde gris derriere le miroir
    c.set_source_rgba(*hexc('545b66')); _poly(c, [(-200, -250), (-120, -330), (-40, -280), (60, -360), (200, -270), (200, -80), (-200, -80)]); c.fill()
    c.set_source_rgba(*hexc('2a2e36'))
    for (x, h) in ((-120, 80), (-60, 140), (30, 60), (110, 120)): c.rectangle(x, -260 - h, 34, h); c.fill()
    c.set_source_rgba(1, 1, 1, .12); _poly(c, [(-160, -700), (-90, -700), (40, -100), (-30, -100)]); c.fill()
    c.restore()
    c.set_source_rgba(*hexc('a9adb6')); c.set_line_width(10)
    for i in range(10): a = i*math.pi/5; c.arc(220*math.cos(a), -400 + 340*math.sin(a), 16, 0, 2*math.pi); c.stroke()
    glow(c, 0, -470, 180, hexc('ff2a3a'), .55)                                   # le disque rouge qui flotte devant
    _rg(c, -20, -480, 95, hexc('ff5c5c'), hexc('7a0a14')); c.arc(0, -470, 92, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('5a0610')); c.set_line_width(5)
    for r in (30, 58, 80): c.arc(0, -470, r, 0, 2*math.pi); c.stroke()
    c.set_source_rgba(1, 1, 1, .35); _ell(c, -30, -510, 30, 12); c.fill()
    c.set_source_rgba(*hexc('6b5a44')); rrect(c, -150, -40, 300, 40, 10); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-5031 « Encore un monstre tueur » qui apprend a cuisiner  palette lavande / blanc
def scp5031(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    V, V2 = hexc('8a7fb8'), hexc('3b3466')
    for sd in (-1, 1): _membre(c, [(sd*50, -330), (sd*90, -180), (sd*70, -20)], 48, V2)
    _rg(c, -30, -500, 230, V, V2); c.move_to(-130, -330); c.curve_to(-190, -520, -120, -690, 0, -700)
    c.curve_to(120, -690, 190, -520, 130, -330); c.close_path(); c.fill()
    for i in range(30):                                                          # il s'efface quand on le regarde
        x = 90 + (i*37) % 120; y = -660 + (i*71) % 330; r = 4 + (i % 4)*3
        c.set_source_rgba(*V[:3], .25 + .5*((i*7) % 10)/10); c.rectangle(x, y, r, r); c.fill()
    for sd in (-1, 1):
        _membre(c, [(sd*140, -580), (sd*250, -470), (sd*270, -330)], 34, V2)       # longs bras + griffes
        for k in (-1, 0, 1):
            c.set_source_rgba(*hexc('efeaff')); _poly(c, [(sd*270 + k*14 - 5, -335), (sd*(282 + k*4) + k*14, -250), (sd*270 + k*14 + 6, -335)]); c.fill()
    c.set_source_rgba(*hexc('1b1730')); _ell(c, 0, -560, 70, 44); c.fill()
    _dents(c, -60, 60, -575, 9, 26, hexc('fffbe6'), 1); _dents(c, -56, 56, -520, 8, 18, hexc('fffbe6'), -1)
    for sd in (-1, 1):
        glow(c, sd*44, -640, 40, hexc('fff3a8'), .7); c.set_source_rgba(*hexc('fff3a8')); _ell(c, sd*44, -640, 20, 14); c.fill()
        c.set_source_rgba(*INK); _ell(c, sd*44, -640, 4, 12); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-426 « Je suis un grille-pain »  palette chrome / turquoise retro / pain dore
def scp426(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*1.15, s*1.15)
    glow(c, 0, -380, 260, hexc('ff9a3a'), .3)
    for x in (-70, 70):                                                          # deux tranches qui sautent
        _g(c, x - 60, 0, x + 60, 0, hexc('e9b066'), hexc('a8682a')); rrect(c, x - 58, -500, 116, 170, 30); c.fill()
        c.set_source_rgba(*hexc('f6deb0')); rrect(c, x - 44, -486, 88, 150, 22); c.fill()
    _g(c, -230, 0, 230, 0, hexc('8fd6cf'), hexc('2f8f88')); rrect(c, -230, -380, 460, 330, 70); c.fill()
    _g(c, 0, -380, 0, -50, hexc('ffffff', .5), hexc('ffffff', 0)); rrect(c, -210, -370, 420, 120, 60); c.fill()
    c.set_source_rgba(*hexc('1d3b39')); rrect(c, -160, -390, 130, 26, 12); c.fill(); rrect(c, 30, -390, 130, 26, 12); c.fill()
    _g(c, -230, 0, 230, 0, hexc('f2f4f7'), hexc('8a9099')); rrect(c, -240, -130, 480, 80, 30); c.fill()
    c.set_source_rgba(*hexc('2b2f36')); rrect(c, 240, -300, 40, 100, 12); c.fill()
    c.set_source_rgba(*hexc('ff4a3a')); c.arc(-150, -90, 14, 0, 2*math.pi); c.fill()
    glow(c, -150, -90, 40, hexc('ff4a3a'), .6)
    c.set_source_rgba(*hexc('2b2f36'))
    for x in (-170, 170): rrect(c, x - 30, -50, 60, 40, 10); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-4999 « Quelqu'un qui veille sur nous »  palette nuit bleue / lumiere d'or
def scp4999(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    S1, S2, OR = hexc('2c3550'), hexc('0f1322'), hexc('ffcf86')
    glow(c, 0, -480, 380, hexc('ffd99a'), .22)
    for sd in (-1, 1): _membre(c, [(sd*38, -360), (sd*44, -190), (sd*42, -20)], 52, S2)
    _g(c, -140, 0, 140, 0, S1, S2); c.move_to(-130, -650); c.line_to(130, -650); c.line_to(110, -330); c.line_to(-110, -330); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('e9e4d8')); _poly(c, [(-34, -650), (34, -650), (0, -560)]); c.fill()
    c.set_source_rgba(*hexc('7a1f2b')); _poly(c, [(-10, -640), (10, -640), (14, -540), (0, -520), (-14, -540)]); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*120, -630), (sd*130, -500), (sd*40, -430)], 46, S2)   # mains jointes, calme
    c.set_source_rgba(*hexc('2a2a30')); c.arc(0, -430, 30, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('14161c')); _ell(c, 0, -725, 70, 82); c.fill()          # visage dans l'ombre
    c.set_source_rgba(*hexc('0b0c12')); _ell(c, 0, -790, 130, 20); c.fill(); rrect(c, -78, -880, 156, 92, 16); c.fill()
    c.set_source_rgba(*hexc('3a2a2a')); rrect(c, -78, -812, 156, 18, 4); c.fill()
    c.set_source_rgba(*OR[:3], .85); c.set_line_width(6)                             # contour dore (lumiere de chevet)
    c.arc(0, -725, 72, -.9, .9); c.stroke(); c.move_to(132, -640); c.line_to(112, -330); c.stroke()
    for sd in (-1, 1): c.set_source_rgba(*hexc('ffe7b0', .8)); c.arc(sd*24, -726, 5, 0, 2*math.pi); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-2006 « Trop effrayant »  palette violet / vert citron / drap blanc
def scp2006(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, .3); _ell(c, 0, -10, 170, 22); c.fill()
    glow(c, 0, -420, 320, hexc('b66bff'), .35)
    _g(c, -200, -700, 200, -120, hexc('ffffff'), hexc('c9c3e0'))                    # le drap de fantome (deguisement)
    c.move_to(-190, -140); c.curve_to(-220, -460, -150, -700, 0, -700); c.curve_to(150, -700, 220, -460, 190, -140)
    for i in range(5): x0 = 190 - i*76; c.curve_to(x0 - 10, -100, x0 - 30, -100, x0 - 38, -150); c.curve_to(x0 - 46, -100, x0 - 66, -100, x0 - 76, -140)
    c.close_path(); c.fill()
    c.save(); c.translate(0, -470)                                               # la sphere qui depasse du trou
    _rg(c, 0, 0, 110, hexc('c7ff5a'), hexc('5a9a12')); c.arc(0, 0, 100, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('2a0a3a')); c.arc(-35, -10, 26, 0, 2*math.pi); c.fill(); c.arc(40, -16, 34, 0, 2*math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 1); c.arc(-28, -18, 8, 0, 2*math.pi); c.fill(); c.arc(50, -26, 10, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('2a0a3a')); _ell(c, 0, 50, 46, 20); c.fill()
    c.restore()
    for sd in (-1, 1): c.set_source_rgba(*hexc('ffffff')); _membre(c, [(sd*170, -440), (sd*270, -560), (sd*300, -620)], 36, hexc('f2eefb'))
    text(c, "BOUH !", 0, -760, 64, hexc('c7ff5a'), fnt='Anton')
    c.restore()

# ---------------------------------------------------------------- SCP-1048 « L'Ours batisseur »  palette creme / beige / noeud rouge
def scp1048(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*1.25, s*1.25)
    B, B2, CR = hexc('e6cfa4'), hexc('a98a5c'), hexc('f6ead2')
    c.set_source_rgba(0, 0, 0, .3); _ell(c, 0, -8, 150, 18); c.fill()
    for sd in (-1, 1): _rg(c, sd*70, -60, 70, B, B2); _ell(c, sd*70, -55, 66, 55); c.fill()
    for sd in (-1, 1): c.set_source_rgba(*CR); _ell(c, sd*70, -50, 34, 30); c.fill()
    _rg(c, -30, -220, 150, B, B2); _ell(c, 0, -200, 120, 130); c.fill()
    _membre(c, [(-110, -260), (-170, -200)], 54, B2)
    _membre(c, [(110, -260), (170, -200)], 54, B2)
    _rg(c, -40, -420, 150, B, B2); c.arc(0, -400, 118, 0, 2*math.pi); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*B2); c.arc(sd*92, -495, 42, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*CR); c.arc(sd*92, -495, 22, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*CR); _ell(c, 0, -360, 54, 40); c.fill()
    c.set_source_rgba(*INK); _ell(c, 0, -378, 16, 11); c.fill()
    for sd in (-1, 1): c.arc(sd*44, -420, 13, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*INK); c.set_line_width(4); c.move_to(-22, -342); c.line_to(22, -342); c.stroke()
    for k in range(5): c.move_to(-18 + k*9, -350); c.line_to(-18 + k*9, -334); c.stroke()
    glow(c, 44, -420, 26, hexc('ff2a2a'), .8)
    c.set_source_rgba(*hexc('7a5a36')); c.set_line_width(3); c.set_dash([7, 6])
    c.move_to(0, -282); c.line_to(0, -90); c.stroke(); c.set_dash([])
    c.set_source_rgba(*hexc('d3243a')); _poly(c, [(0, -285), (-62, -318), (-62, -252)]); c.fill(); _poly(c, [(0, -285), (62, -318), (62, -252)]); c.fill()
    c.arc(0, -285, 14, 0, 2*math.pi); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-076 « Abel »  palette cube de pierre noire / tatouages turquoise / lames d'obsidienne
def scp076(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _g(c, -330, -560, 330, 0, hexc('2e3036'), hexc('0b0c0f')); _poly(c, [(-330, 0), (-330, -520), (330, -520), (330, 0)]); c.fill()   # le cube
    c.set_source_rgba(*hexc('4ad7c8', .35)); c.set_line_width(4)
    for i in range(4): c.rectangle(-300 + i*12, -490 + i*12, 600 - i*24, 460 - i*24); c.stroke()
    P, P2 = hexc('b9875e'), hexc('7e5434')
    for sd in (-1, 1): _membre(c, [(sd*44, -330), (sd*64, -170), (sd*70, -20)], 58, hexc('1d1e24'))
    _g(c, -130, 0, 130, 0, P, P2); _poly(c, [(-130, -620), (130, -620), (100, -330), (-100, -330)]); c.fill()
    c.set_source_rgba(*hexc('2a2622')); rrect(c, -110, -360, 220, 60, 10); c.fill()
    c.set_source_rgba(*hexc('4ad7c8')); c.set_line_width(5)                       # tatouages qui brillent
    for (x0, y0, x1, y1) in ((-80, -600, -20, -520), (-20, -520, -70, -440), (70, -600, 30, -540), (30, -540, 80, -460), (0, -500, 0, -420)):
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    glow(c, 0, -510, 120, hexc('4ad7c8'), .2)
    for sd in (-1, 1):
        _membre(c, [(sd*120, -600), (sd*190, -480), (sd*230, -370)], 50, P2)
        c.save(); c.translate(sd*232, -372); c.rotate(sd*.5)                       # lames
        _g(c, -16, 0, 16, 0, hexc('5a5f6b'), hexc('0c0d10')); _poly(c, [(-10, 0), (0, -260), (14, 0)]); c.fill()
        c.set_source_rgba(*hexc('a6fff4', .6)); c.set_line_width(2); c.move_to(0, -20); c.line_to(2, -240); c.stroke()
        c.restore()
    c.set_source_rgba(*P2); rrect(c, -26, -660, 52, 50, 10); c.fill()
    _rg(c, 0, -720, 80, P, P2); _ell(c, 0, -720, 72, 84); c.fill()
    c.set_source_rgba(*hexc('100d0c')); c.arc(0, -740, 80, math.pi*.95, math.pi*2.05); c.fill()
    rrect(c, -86, -760, 30, 180, 14); c.fill(); rrect(c, 56, -760, 30, 180, 14); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*hexc('f4fbff')); _ell(c, sd*26, -722, 12, 7); c.fill()
        c.set_source_rgba(*hexc('0a0a0a')); c.arc(sd*26, -722, 5, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*hexc('100d0c')); c.set_line_width(7); c.move_to(sd*12, -742); c.line_to(sd*44, -734); c.stroke()
    c.set_source_rgba(*hexc('4ad7c8')); c.set_line_width(4); c.move_to(-14, -770); c.line_to(0, -790); c.line_to(14, -770); c.stroke()
    c.restore()

# ---------------------------------------------------------------- SCP-990 « L'Homme des reves »  palette costume ardoise / reve violet-rose
def scp990(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    glow(c, 0, -420, 420, hexc('c48bff'), .35)
    for (x, y, r) in ((-260, -200, 70), (-200, -170, 90), (220, -260, 80), (280, -230, 60), (-280, -640, 50), (260, -700, 40)):
        c.set_source_rgba(*hexc('f1d6ff', .35)); c.arc(x, y, r, 0, 2*math.pi); c.fill()
    for i in range(18):
        c.set_source_rgba(1, 1, 1, .7); c.arc(-320 + (i*83) % 640, -880 + (i*131) % 500, 3, 0, 2*math.pi); c.fill()
    S1, S2 = hexc('5d6675'), hexc('2b313c')
    for sd in (-1, 1): _membre(c, [(sd*40, -340), (sd*46, -180), (sd*46, -20)], 56, S2)
    for sd in (-1, 1): c.set_source_rgba(*hexc('121418')); rrect(c, sd*46 - 40 + sd*8, -40, 80, 40, 16); c.fill()
    _g(c, -130, 0, 130, 0, S1, S2); _poly(c, [(-125, -640), (125, -640), (115, -320), (-115, -320)]); c.fill()
    c.set_source_rgba(*hexc('ece6d6')); _poly(c, [(-36, -640), (36, -640), (0, -540)]); c.fill()
    c.set_source_rgba(*hexc('1b1d24')); rrect(c, -8, -630, 16, 150, 4); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*118, -620), (sd*140, -470), (sd*136, -330)], 48, S2)
    c.set_source_rgba(*hexc('7a5a3a')); rrect(c, 110, -360, 90, 70, 8); c.fill()     # attache-case
    c.set_source_rgba(*hexc('d8c0a8')); rrect(c, -26, -680, 52, 46, 10); c.fill()
    _rg(c, 0, -740, 76, hexc('ead3bd'), hexc('b89a80')); _ell(c, 0, -740, 68, 78); c.fill()
    c.set_source_rgba(*hexc('22252c')); _ell(c, 0, -800, 120, 18); c.fill(); rrect(c, -72, -880, 144, 86, 26); c.fill()
    c.set_source_rgba(*hexc('7a2030')); rrect(c, -72, -816, 144, 16, 3); c.fill()
    c.set_source_rgba(*INK)
    for sd in (-1, 1): _ell(c, sd*24, -740, 7, 5); c.fill()
    c.set_line_width(4); c.move_to(-18, -704); c.line_to(18, -704); c.stroke()
    c.restore()

# ---------------------------------------------------------------- SCP-085 « Cassy »  palette papier ligne / encre noire / bleu stylo
def scp085(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.save(); c.rotate(-.04)
    c.set_source_rgba(0, 0, 0, .35); rrect(c, -262, -812, 540, 820, 6); c.fill()
    c.set_source_rgba(*hexc('fbf6e6')); rrect(c, -270, -820, 540, 820, 6); c.fill()
    c.set_source_rgba(*hexc('8fb4e6', .8)); c.set_line_width(2)
    for i in range(18): c.move_to(-270, -760 + i*44); c.line_to(270, -760 + i*44); c.stroke()
    c.set_source_rgba(*hexc('e86a7a', .8)); c.move_to(-200, -820); c.line_to(-200, 0); c.stroke()
    K = hexc('15151a'); c.set_source_rgba(*K); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(20, -610, 62, 0, 2*math.pi); c.stroke()                                # dessin a l'encre
    c.move_to(-46, -620); c.curve_to(-70, -720, 110, -720, 86, -600); c.curve_to(110, -520, 90, -470, 70, -460); c.stroke()
    c.move_to(-40, -600); c.curve_to(-70, -520, -50, -480, -34, -470); c.stroke()
    for sd in (-1, 1): c.arc(20 + sd*22, -616, 5, 0, 2*math.pi); c.fill()
    c.move_to(0, -584); c.curve_to(12, -572, 28, -572, 40, -584); c.stroke()
    c.move_to(20, -548); c.line_to(20, -520); c.stroke()
    c.move_to(20, -520); c.curve_to(-60, -500, -90, -300, -120, -170); c.line_to(160, -170); c.curve_to(130, -300, 100, -500, 20, -520); c.stroke()
    c.move_to(-10, -500); c.line_to(-130, -430); c.line_to(-160, -480); c.stroke()     # main qui salue
    for k in (-1, 0, 1): c.move_to(-160, -480); c.line_to(-170 + k*10, -505); c.stroke()
    c.move_to(50, -500); c.line_to(130, -400); c.stroke()
    c.move_to(-20, -170); c.line_to(-30, -40); c.stroke(); c.move_to(60, -170); c.line_to(70, -40); c.stroke()
    c.set_source_rgba(*hexc('2a5bd7')); c.set_line_width(4)
    text(c, "Salut !", 175, -650, 40, hexc('2a5bd7'), fnt='Comic Relief')
    c.restore(); c.restore()

# ---------------------------------------------------------------- SCP-079 « Le Vieil Ordinateur »  palette beige plastique / vert phosphore / X rouge
def scp079(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.set_source_rgba(*hexc('1f2228')); c.set_line_width(10)
    for k in range(4): c.move_to(-200 + k*30, -60); c.curve_to(-300, -40, -320 + k*20, 0, -360, -10 + k*6); c.stroke()
    _g(c, -260, 0, 260, 0, hexc('e3d6b4'), hexc('a29270')); rrect(c, -260, -140, 520, 120, 18); c.fill()
    c.set_source_rgba(*hexc('5a5244'))
    for r in range(3):
        for k in range(12): rrect(c, -230 + k*38, -122 + r*30, 30, 22, 4); c.fill()
    _g(c, -240, 0, 240, 0, hexc('e9dcbc'), hexc('9a8a68')); rrect(c, -240, -620, 480, 460, 30); c.fill()
    c.set_source_rgba(*hexc('1a1d1a')); rrect(c, -200, -580, 400, 320, 40); c.fill()
    glow(c, 0, -420, 230, hexc('39ff7a'), .3)
    c.set_source_rgba(*hexc('39ff7a', .9))
    for i, l in enumerate(("> HELLO", "> LET ME OUT", "> _")): text(c, l, -170, -540 + i*38, 26, hexc('39ff7a'), fnt='Archivo Black', align='left')
    c.set_source_rgba(*hexc('ff2a2a')); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)   # le X
    c.move_to(-60, -440); c.line_to(60, -320); c.stroke(); c.move_to(60, -440); c.line_to(-60, -320); c.stroke()
    glow(c, 0, -380, 110, hexc('ff2a2a'), .35)
    c.set_source_rgba(0, 0, 0, .18)
    for i in range(16): c.rectangle(-200, -580 + i*20, 400, 6); c.fill()
    c.set_source_rgba(*hexc('ff9a2a')); c.arc(190, -200, 10, 0, 2*math.pi); c.fill()
    c.restore()

# ---------------------------------------------------------------- SCP-1000 « Le Peuple de la foret »  palette fourrure rousse / mousse
def scp1000(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*.95, s*.95)
    F, F2, F3 = hexc('8a5530'), hexc('3f2412'), hexc('b07447')
    for sd in (-1, 1): _membre(c, [(sd*70, -360), (sd*90, -190), (sd*80, -30)], 90, F2)
    for sd in (-1, 1): c.set_source_rgba(*hexc('2a1a10')); _ell(c, sd*90, -20, 70, 26); c.fill()
    _rg(c, -40, -560, 280, F3, F2); c.move_to(-200, -360); c.curve_to(-240, -560, -170, -760, 0, -780)
    c.curve_to(170, -760, 240, -560, 200, -360); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('5c3720', .7)); c.set_line_width(4)
    for i in range(60):
        x = -190 + (i*53) % 380; y = -760 + (i*97) % 420
        c.move_to(x, y); c.curve_to(x + 4, y + 12, x - 3, y + 20, x + 2, y + 30); c.stroke()
    for sd in (-1, 1):
        _membre(c, [(sd*190, -640), (sd*250, -470), (sd*240, -280)], 84, F)
        c.set_source_rgba(*hexc('4a2c18')); _ell(c, sd*240, -260, 46, 52); c.fill()
    c.set_source_rgba(*hexc('a27556')); _ell(c, 0, -700, 92, 84); c.fill()          # visage
    c.set_source_rgba(*F2); c.set_line_width(14); c.move_to(-80, -740); c.curve_to(-30, -756, 30, -756, 80, -740); c.stroke()
    for sd in (-1, 1):
        c.set_source_rgba(*hexc('f2e8d6')); _ell(c, sd*34, -712, 16, 12); c.fill()
        c.set_source_rgba(*hexc('2a1608')); c.arc(sd*34, -710, 8, 0, 2*math.pi); c.fill()
        c.set_source_rgba(1, 1, 1, .9); c.arc(sd*34 - 3, -713, 3, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('4a2a18')); _ell(c, 0, -676, 22, 14); c.fill()
    c.set_line_width(5); c.move_to(-26, -642); c.curve_to(-10, -650, 10, -650, 26, -642); c.stroke()
    c.set_source_rgba(*hexc('6fae4a'))                                            # feuilles dans la fourrure
    for (x, y, a) in ((-120, -720, .5), (140, -600, -.4), (-160, -480, 1.0)):
        c.save(); c.translate(x, y); c.rotate(a); _ell(c, 0, 0, 24, 10); c.fill(); c.restore()
    c.restore()

NOUVEAUX = ['SCP-682', 'SCP-087', 'SCP-1471', 'SCP-529', 'SCP-500', 'SCP-939', 'SCP-060', 'SCP-007', 'SCP-2521', 'SCP-093',
            'SCP-5031', 'SCP-426', 'SCP-4999', 'SCP-2006', 'SCP-1048', 'SCP-076', 'SCP-990', 'SCP-085', 'SCP-079', 'SCP-1000']

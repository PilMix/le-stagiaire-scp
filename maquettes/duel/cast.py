"""Nouveaux SCP du format DUEL (maquette 11/12/2026). Dessins ORIGINAUX d'apres la description ecrite des articles
(SCP Wiki, CC BY-SA 3.0) : aucune image reprise. Chaque fonction : (c, cx, fy, s) avec fy = sol, ~700 px de haut a s = 1."""
import math, cairo
from scp_lib import hexc, rrect, text, INK, YEL, RED

def _g(c, x0, y0, x1, y1, a, b):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *a); g.add_color_stop_rgba(1, *b); c.set_source(g)

def _rg(c, x, y, r, a, b):
    g = cairo.RadialGradient(x - r*.3, y - r*.3, r*.1, x, y, r); g.add_color_stop_rgba(0, *a); g.add_color_stop_rgba(1, *b); c.set_source(g)

def _ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()

def _membre(c, pts, w, coul):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w); c.set_source_rgba(*coul)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()

def _homme(c, peau, peau2, tenue, tenue2, tete=None, h=700):
    """Silhouette humaine simple (origine = sol entre les pieds)."""
    for sd in (-1, 1): _membre(c, [(sd*40, -330), (sd*48, -170), (sd*50, -20)], 62, tenue2)
    for sd in (-1, 1): rrect(c, sd*50 - 40 + sd*8, -40, 80, 40, 16); c.set_source_rgba(*hexc('1a1c22')); c.fill()
    _g(c, -130, 0, 130, 0, tenue, tenue2); rrect(c, -120, -600, 240, 300, 60); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*112, -570), (sd*140, -430), (sd*138, -310)], 56, tenue2)
    for sd in (-1, 1): c.set_source_rgba(*peau); c.arc(sd*138, -300, 30, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*peau2); rrect(c, -26, -640, 52, 50, 10); c.fill()
    _rg(c, 0, -705, 82, peau, peau2); c.arc(0, -705, 82, 0, 2*math.pi); c.fill()

# ============================================================== PROTECTEURS
def scp500(c, cx, fy, s=1.0, t=0.0):
    """Le Panacee : un flacon de pilules rouges qui guerit tout."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _g(c, -150, 0, 150, 0, hexc('b86a1e', .95), hexc('6b3a0c', .95)); rrect(c, -150, -520, 300, 520, 40); c.fill()
    c.set_source_rgba(*hexc('f3f1ea')); rrect(c, -120, -400, 240, 200, 12); c.fill()
    text(c, "SCP-500", 0, -320, 46, INK, fnt='Archivo Black'); text(c, "47", 0, -250, 40, RED, fnt='Archivo Black')
    _g(c, -110, 0, 110, 0, hexc('f5f5f5'), hexc('bdbdbd')); rrect(c, -115, -620, 230, 110, 20); c.fill()
    c.set_source_rgba(1, 1, 1, .25); rrect(c, -125, -500, 40, 460, 20); c.fill()
    for i, (x, y, a) in enumerate(((-210, -60, .4), (200, -40, -.3), (260, -130, .9))):
        c.save(); c.translate(x, y); c.rotate(a); _g(c, -40, 0, 40, 0, hexc('ff5a5a'), hexc('a3101a')); rrect(c, -46, -20, 92, 40, 20); c.fill()
        c.set_source_rgba(1, 1, 1, .5); rrect(c, -34, -14, 30, 8, 4); c.fill(); c.restore()
    c.restore()

def scp662(c, cx, fy, s=1.0, t=0.0):
    """La clochette du majordome : une clochette en laiton qui fait apparaitre M. Deeds, majordome impeccable."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _homme(c, hexc('e9c3a0'), hexc('c29a76'), hexc('2a2c34'), hexc('14151a'))
    c.set_source_rgba(*hexc('f4f4f4')); c.move_to(-50, -600); c.line_to(0, -470); c.line_to(50, -600); c.close_path(); c.fill()
    c.set_source_rgba(*INK); c.move_to(-34, -590); c.line_to(0, -575); c.line_to(34, -590); c.line_to(34, -560); c.line_to(0, -575); c.line_to(-34, -560); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('3a2a20')); c.arc(0, -730, 80, math.pi*1.05, math.pi*1.95); c.fill()       # cheveux plaques
    c.set_source_rgba(*INK)
    for sd in (-1, 1): c.arc(sd*28, -705, 7, 0, 2*math.pi); c.fill()
    c.set_line_width(5); c.move_to(-36, -730); c.line_to(-16, -732); c.stroke(); c.move_to(16, -732); c.line_to(36, -730); c.stroke()
    c.move_to(-24, -668); c.curve_to(-8, -660, 8, -660, 24, -668); c.stroke()
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(1)                                            # plateau + clochette
    c.save(); c.translate(150, -300)
    _g(c, -40, -80, 40, 0, hexc('f7d774'), hexc('a8771c')); c.move_to(-36, 0); c.curve_to(-36, -60, -20, -80, 0, -80); c.curve_to(20, -80, 36, -60, 36, 0); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('6b4a14')); rrect(c, -6, -110, 12, 32, 5); c.fill(); c.restore()
    c.restore()

def scp529(c, cx, fy, s=1.0, t=0.0):
    """Josie, la demi-chatte : une chatte tigree normale... dont la moitie arriere n'existe pas."""
    c.save(); c.translate(cx, fy); c.scale(s*1.3, s*1.3)
    O, O2 = hexc('d98b3a'), hexc('9c5a1d')
    _g(c, -60, -300, 60, -80, O, O2); _ell(c, 0, -190, 120, 110); c.fill()              # avant du corps
    c.set_source_rgba(*hexc('0d0f14', .0));
    for sd in (-1, 1): _membre(c, [(sd*50, -120), (sd*55, -20)], 40, O2)
    for sd in (-1, 1): c.set_source_rgba(*hexc('f3e6d6')); _ell(c, sd*55, -14, 26, 14); c.fill()
    _rg(c, 0, -330, 110, O, O2); _ell(c, 0, -330, 105, 92); c.fill()                      # tete
    for sd in (-1, 1):
        c.set_source_rgba(*O); c.move_to(sd*30, -405); c.line_to(sd*95, -460); c.line_to(sd*90, -360); c.close_path(); c.fill()
        c.set_source_rgba(*hexc('f2a6a0')); c.move_to(sd*45, -400); c.line_to(sd*85, -440); c.line_to(sd*80, -380); c.close_path(); c.fill()
    c.set_source_rgba(*O2); c.set_line_width(10)
    for k in (-1, 0, 1): c.move_to(k*28, -420); c.line_to(k*22, -380); c.stroke()
    c.set_source_rgba(*hexc('f3e6d6')); _ell(c, 0, -290, 52, 36); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*hexc('b8d65a')); _ell(c, sd*40, -340, 22, 24); c.fill()
        c.set_source_rgba(*INK); _ell(c, sd*40, -338, 7, 18); c.fill()
    c.set_source_rgba(*hexc('d36a6a')); c.move_to(-12, -306); c.line_to(12, -306); c.line_to(0, -292); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(3)
    for sd in (-1, 1):
        for k in (-1, 0, 1): c.move_to(sd*50, -292 + k*10); c.line_to(sd*130, -300 + k*22); c.stroke()
    c.set_source_rgba(0, 0, 0, 0)
    c.set_source_rgba(*hexc('7fd6ff', .5)); c.set_line_width(4); c.set_dash([10, 10])       # la moitie qui n'existe pas
    _ell(c, 150, -180, 110, 90); c.stroke(); c.set_dash([])
    c.restore()

def scp2295(c, cx, fy, s=1.0, t=0.0):
    """L'ours au coeur de patchwork : un ours en peluche rapiece qui soigne les enfants blesses."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    B, B2 = hexc('a9774a'), hexc('6b4526')
    for sd in (-1, 1): _rg(c, sd*80, -70, 80, B, B2); _ell(c, sd*80, -70, 80, 70); c.fill()
    _rg(c, 0, -280, 190, B, B2); _ell(c, 0, -270, 170, 190); c.fill()
    c.set_source_rgba(*hexc('d7b38a')); _ell(c, 0, -250, 100, 120); c.fill()
    _rg(c, -40, -300, 110, hexc('e2344a'), hexc('8f0f22')); c.move_to(0, -220)              # coeur rapiece
    c.curve_to(-90, -270, -70, -350, 0, -310); c.curve_to(70, -350, 90, -270, 0, -220); c.fill()
    c.set_source_rgba(*hexc('fbe8c8')); c.set_line_width(4); c.set_dash([8, 8])
    c.move_to(0, -220); c.curve_to(-90, -270, -70, -350, 0, -310); c.curve_to(70, -350, 90, -270, 0, -220); c.stroke(); c.set_dash([])
    for sd in (-1, 1): _membre(c, [(sd*150, -380), (sd*200, -280)], 70, B2)
    _rg(c, 0, -540, 150, B, B2); c.arc(0, -540, 140, 0, 2*math.pi); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*B2); c.arc(sd*110, -650, 50, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*hexc('d7b38a')); c.arc(sd*110, -650, 26, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('5d8fd0')); rrect(c, 30, -620, 90, 70, 8); c.fill()                # piece de tissu bleue
    c.set_source_rgba(*hexc('d7b38a')); _ell(c, 0, -490, 60, 46); c.fill()
    c.set_source_rgba(*INK); _ell(c, 0, -510, 20, 14); c.fill()
    for sd in (-1, 1): c.arc(sd*50, -570, 14, 0, 2*math.pi); c.fill()
    c.set_line_width(5); c.move_to(-20, -470); c.curve_to(-8, -460, 8, -460, 20, -470); c.stroke()
    c.restore()

def scp007(c, cx, fy, s=1.0, t=0.0):
    """La planete abdominale : un homme avec une minuscule planete vivante a la place du ventre."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _homme(c, hexc('dcb28c'), hexc('b38a66'), hexc('c9ccd1'), hexc('8d9199'))
    c.set_source_rgba(*hexc('05070c')); c.arc(0, -440, 98, 0, 2*math.pi); c.fill()
    for i in range(14):
        a = i*2.4; c.set_source_rgba(1, 1, 1, .7); c.arc(70*math.cos(a), -440 + 70*math.sin(a), 2.5, 0, 2*math.pi); c.fill()
    _rg(c, 0, -440, 62, hexc('3b8fe0'), hexc('0d3a7a')); c.arc(0, -440, 60, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('3fae5a')); _ell(c, -18, -455, 26, 16); c.fill(); _ell(c, 22, -420, 18, 12); c.fill()
    c.set_source_rgba(1, 1, 1, .7); _ell(c, 10, -470, 30, 6); c.fill()
    c.set_source_rgba(*hexc('3a2a20')); c.arc(0, -730, 84, math.pi, 2*math.pi); c.fill()
    c.set_source_rgba(*INK)
    for sd in (-1, 1): c.arc(sd*28, -705, 8, 0, 2*math.pi); c.fill()
    c.set_line_width(5); c.move_to(-22, -665); c.curve_to(-8, -672, 8, -672, 22, -665); c.stroke()
    c.restore()

def scp014(c, cx, fy, s=1.0, t=0.0):
    """L'homme de beton : un homme entierement en beton, lent et calme."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _homme(c, hexc('b9b6ad'), hexc('7d7a72'), hexc('a9a69d'), hexc('6f6c65'))
    c.set_source_rgba(*hexc('5d5a53')); c.set_line_width(4)
    for (x0, y0, x1, y1) in ((-60, -560, -20, -480), (40, -520, 80, -430), (-30, -720, 10, -680), (-90, -400, -50, -360)):
        c.move_to(x0, y0); c.line_to((x0 + x1)/2 + 10, (y0 + y1)/2); c.line_to(x1, y1); c.stroke()
    c.set_source_rgba(*hexc('3a3833'))
    for sd in (-1, 1): _ell(c, sd*28, -708, 12, 7); c.fill()
    c.set_source_rgba(0, 0, 0, .18)
    for i in range(40): c.arc(((i*37) % 220) - 110, -320 - ((i*53) % 260), 3, 0, 2*math.pi); c.fill()
    c.restore()

# ============================================================== CAUCHEMARS
def scp682(c, cx, fy, s=1.0, t=0.0):
    """Le reptile indestructible : enorme reptile massif, gueule immense, regard haineux."""
    c.save(); c.translate(cx, fy); c.scale(s*.9, s*.9)
    V, V2 = hexc('5f6b3a'), hexc('2b3219')
    for sd in (-1, 1): _membre(c, [(sd*160, -260), (sd*220, -120), (sd*210, -20)], 90, V2)
    _rg(c, 0, -330, 300, V, V2); _ell(c, 0, -320, 270, 180); c.fill()
    c.set_source_rgba(*V2)
    for i in range(7):                                   # crete dorsale
        x = -200 + i*65; c.move_to(x - 25, -460 + abs(i - 3)*15); c.line_to(x, -540 + abs(i - 3)*20); c.line_to(x + 25, -460 + abs(i - 3)*15); c.fill()
    _rg(c, 0, -600, 190, V, V2); _ell(c, 0, -590, 170, 120); c.fill()   # tete
    c.set_source_rgba(*hexc('2a0c0c')); c.move_to(-150, -560); c.curve_to(-60, -470, 60, -470, 150, -560); c.line_to(130, -520)
    c.curve_to(60, -430, -60, -430, -130, -520); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('e9e2c9'))
    for i in range(9):
        x = -120 + i*30; y = -545 + abs(i - 4)*-4 + (abs(i - 4)**2)*2.2
        c.move_to(x - 9, y); c.line_to(x, y + 26); c.line_to(x + 9, y); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*hexc('f2c230')); _ell(c, sd*80, -640, 30, 18); c.fill()
        c.set_source_rgba(*INK); _ell(c, sd*80, -640, 6, 16); c.fill()
        c.set_source_rgba(*V2); c.set_line_width(12); c.move_to(sd*40, -680); c.line_to(sd*120, -665); c.stroke()
    c.restore()

def scp939(c, cx, fy, s=1.0, t=0.0):
    """« Aux nombreuses voix » : quadrupede rouge translucide sans yeux, longue gueule, imite les voix humaines."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    R1, R2 = hexc('c23a3a', .95), hexc('5e1212', .95)
    for x in (-170, -90, 110, 190): _membre(c, [(x, -260), (x - 20, -130), (x + 10, -10)], 34, R2)
    _rg(c, 0, -320, 260, R1, R2); _ell(c, 10, -310, 230, 95); c.fill()
    c.set_source_rgba(1, .7, .7, .25)
    for i in range(6): c.set_line_width(5); c.move_to(-150 + i*55, -360); c.curve_to(-140 + i*55, -320, -160 + i*55, -290, -150 + i*55, -260); c.stroke()
    c.save(); c.translate(-230, -360); c.rotate(.25)
    _rg(c, 0, 0, 150, R1, R2); c.move_to(0, -60); c.curve_to(-120, -60, -210, -20, -230, 20); c.curve_to(-200, 50, -100, 60, 0, 60); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('1c0606')); c.move_to(-40, 10); c.line_to(-220, 25); c.line_to(-40, 40); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('eee3cf'))
    for i in range(8): x = -60 - i*20; c.move_to(x - 5, 14 - i*.4); c.line_to(x, 26); c.line_to(x + 5, 14 - i*.4); c.fill()
    c.restore()
    c.restore()

def scp087(c, cx, fy, s=1.0, t=0.0):
    """L'escalier sans fin : cage d'escalier qui descend a l'infini ; tout en bas, un visage blanc vous fixe."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.set_source_rgba(*hexc('1a1c22')); rrect(c, -230, -760, 460, 760, 20); c.fill()
    for i in range(12):
        z = .86**i; w = 440*z; y = -60 - (1 - z)*640
        c.set_source_rgba(.45*z + .05, .46*z + .05, .5*z + .06, 1); c.rectangle(-w/2, y, w, 26*z); c.fill()
        c.set_source_rgba(.2*z, .2*z, .22*z, 1); c.rectangle(-w/2, y + 26*z, w, 16*z); c.fill()
    c.set_source_rgba(*hexc('d7d2c6')); c.set_line_width(10)
    c.move_to(-210, -40); c.line_to(-30, -660); c.stroke(); c.move_to(210, -40); c.line_to(30, -660); c.stroke()
    _rg(c, 0, -640, 34, hexc('f2efe6'), hexc('9c978c')); _ell(c, 0, -640, 26, 32); c.fill()     # le visage
    c.set_source_rgba(*INK)
    for sd in (-1, 1): _ell(c, sd*9, -646, 6, 9); c.fill()
    _ell(c, 0, -625, 5, 8); c.fill()
    c.restore()

def scp1471(c, cx, fy, s=1.0, t=0.0):
    """MalO : une appli ; ensuite, une grande silhouette noire a crane de chien apparait dans vos photos."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    N, N2 = hexc('25262b'), hexc('08090b')
    for sd in (-1, 1): _membre(c, [(sd*50, -380), (sd*70, -200), (sd*60, -20)], 60, N2)
    _g(c, -150, 0, 150, 0, N, N2); c.move_to(-170, -680); c.curve_to(-200, -500, -130, -380, -90, -330); c.line_to(90, -330)
    c.curve_to(130, -380, 200, -500, 170, -680); c.close_path(); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*160, -650), (sd*230, -480), (sd*230, -250)], 50, N2)
    for sd in (-1, 1):                                      # longs doigts
        for k in (-1, 0, 1): _membre(c, [(sd*230, -250), (sd*230 + k*18, -175)], 10, N2)
    c.set_source_rgba(*hexc('e8e3d6')); c.move_to(-70, -760); c.curve_to(-90, -850, 90, -850, 70, -760)      # crane de chien
    c.curve_to(60, -700, 30, -640, 0, -620); c.curve_to(-30, -640, -60, -700, -70, -760); c.fill()
    c.set_source_rgba(*INK)
    for sd in (-1, 1): _ell(c, sd*30, -770, 16, 20); c.fill()
    _ell(c, 0, -660, 9, 6); c.fill()
    c.set_source_rgba(*hexc('e8e3d6'))
    for sd in (-1, 1): c.move_to(sd*50, -810); c.line_to(sd*80, -880); c.line_to(sd*30, -830); c.fill()
    c.restore()

def scp060(c, cx, fy, s=1.0, t=0.0):
    """Le squelette en flammes, ne quand on brule les chenes du bosquet."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    for k, (col, sc) in enumerate(((hexc('ff5a14', .55), 1.25), (hexc('ffb020', .75), 1.05))):
        c.set_source_rgba(*col)
        for i in range(13):
            x = -150 + i*25; hgt = 640 + 120*math.sin(i*1.7 + t*6)
            c.move_to(x - 40*sc, 0); c.curve_to(x - 50*sc, -hgt*.5, x + 10*math.sin(t*5 + i), -hgt*sc, x, -hgt*sc); c.curve_to(x + 30*sc, -hgt*.5, x + 50*sc, -200, x + 40*sc, 0); c.fill()
    B = hexc('efe7d4')
    for sd in (-1, 1): _membre(c, [(sd*36, -330), (sd*44, -170), (sd*46, -20)], 18, B)
    c.set_source_rgba(*B); c.set_line_width(14)
    c.move_to(0, -580); c.line_to(0, -330); c.stroke()
    for i in range(5):
        y = -560 + i*40; c.move_to(-70 + i*6, y); c.curve_to(-30, y - 16, 30, y - 16, 70 - i*6, y); c.stroke()
    _ell(c, 0, -340, 60, 24); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*80, -570), (sd*140, -450), (sd*170, -330)], 16, B)
    c.set_source_rgba(*B); _ell(c, 0, -660, 60, 70); c.fill(); rrect(c, -36, -620, 72, 46, 10); c.fill()
    c.set_source_rgba(*hexc('2a0c06'))
    for sd in (-1, 1): _ell(c, sd*22, -665, 16, 20); c.fill()
    c.set_source_rgba(*hexc('ffd24a'))
    for sd in (-1, 1): c.arc(sd*22, -662, 6, 0, 2*math.pi); c.fill()
    c.restore()

def scp008(c, cx, fy, s=1.0, t=0.0):
    """La fiole : un echantillon du prion 008, confine dans un cylindre de securite biologique."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.set_source_rgba(*hexc('3a3f48')); rrect(c, -170, -90, 340, 90, 14); c.fill(); rrect(c, -170, -640, 340, 80, 14); c.fill()
    _g(c, -140, 0, 140, 0, hexc('a6c9d6', .35), hexc('4e6c78', .35)); rrect(c, -140, -570, 280, 490, 30); c.fill()
    _g(c, -60, 0, 60, 0, hexc('8cff6a'), hexc('2c9a1c')); rrect(c, -55, -440, 110, 300, 40); c.fill()
    c.set_source_rgba(1, 1, 1, .4); rrect(c, -40, -420, 18, 250, 9); c.fill(); rrect(c, -120, -550, 24, 440, 12); c.fill()
    c.set_source_rgba(*hexc('2e3338')); rrect(c, -50, -480, 100, 50, 10); c.fill()
    c.set_source_rgba(*YEL); c.arc(0, -40, 34, 0, 2*math.pi); c.fill()                    # symbole biologique simplifie
    c.set_source_rgba(*INK)
    for a in (0, 2.09, 4.19): c.arc(16*math.cos(a - 1.57), -40 + 16*math.sin(a - 1.57), 12, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*YEL); c.arc(0, -40, 7, 0, 2*math.pi); c.fill()
    c.restore()

def scp003(c, cx, fy, s=1.0, t=0.0):
    """La carte mere biologique : un ordinateur fait de tissus vivants et de circuits, chaud et pulsant."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.set_source_rgba(*hexc('2d3a2e')); rrect(c, -260, -560, 520, 560, 30); c.fill()
    c.set_source_rgba(*hexc('d9b347')); c.set_line_width(6)
    for i in range(9):
        y = -520 + i*58; c.move_to(-240, y); c.line_to(-120, y); c.line_to(-90, y + 25); c.line_to(240, y + 25); c.stroke()
    pul = 1 + .04*math.sin(t*4)
    for (x, y, r) in ((-80, -340, 110), (110, -250, 90), (0, -140, 80)):
        _rg(c, x, y, r*pul, hexc('e08a8a'), hexc('8a3a46')); _ell(c, x, y, r*pul, r*.8*pul); c.fill()
        c.set_source_rgba(*hexc('7a2a38')); c.set_line_width(5)
        c.move_to(x - r*.6, y); c.curve_to(x - r*.2, y - r*.3, x + r*.2, y + r*.3, x + r*.6, y); c.stroke()
    for i in range(6):
        c.set_source_rgba(*hexc('7cff9a')); c.arc(-220 + i*85, -40, 9, 0, 2*math.pi); c.fill()
    c.restore()

def scp966(c, cx, fy, s=1.0, t=0.0):
    """Les tueurs de sommeil : grands predateurs maigres aux longues griffes, invisibles a l'oeil nu."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    G, G2 = hexc('8a8f98', .9), hexc('3c4048', .9)
    for sd in (-1, 1): _membre(c, [(sd*40, -380), (sd*70, -200), (sd*50, -20)], 36, G2)
    _g(c, -90, 0, 90, 0, G, G2); _ell(c, 0, -520, 90, 180); c.fill()
    for sd in (-1, 1):
        _membre(c, [(sd*80, -640), (sd*150, -480), (sd*190, -330)], 26, G2)
        for k in (-1, 0, 1):
            c.set_source_rgba(*hexc('e6e1d4')); c.move_to(sd*190 + k*12, -335); c.line_to(sd*(205 + k*4) + k*10, -230); c.line_to(sd*190 + k*12 + 8, -335); c.fill()
    _rg(c, 0, -760, 70, G, G2); _ell(c, 0, -760, 56, 80); c.fill()
    c.set_source_rgba(*hexc('0b0c10')); c.move_to(-30, -720); c.line_to(30, -720); c.line_to(0, -690); c.close_path(); c.fill()
    for sd in (-1, 1): c.set_source_rgba(1, .9, .4, .9); _ell(c, sd*22, -775, 10, 6); c.fill()
    c.restore()

def scp372(c, cx, fy, s=1.0, t=0.0):
    """Le sauteur peripherique : longue creature-ruban qu'on ne voit qu'au coin de l'oeil."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    for k, (w, a) in enumerate(((54, .35), (34, .9))):
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w)
        _g(c, -200, -700, 200, 0, hexc('d7c9a6', a), hexc('6e5f44', a))
        c.move_to(-180, -40); c.curve_to(-260, -260, 240, -280, 160, -440); c.curve_to(100, -560, -200, -540, -60, -700); c.stroke()
    c.set_source_rgba(*hexc('e9dcbc')); _ell(c, -60, -710, 46, 30); c.fill()
    c.set_source_rgba(*INK); _ell(c, -78, -716, 7, 7); c.fill(); _ell(c, -44, -716, 7, 7); c.fill()
    c.set_source_rgba(1, 1, 1, .35); c.set_line_width(3)
    for i in range(5): c.move_to(-300, -100 - i*130); c.line_to(-230, -100 - i*130); c.stroke()   # traits de vitesse
    c.restore()

def scp513(c, cx, fy, s=1.0, t=0.0):
    """La cloche a vache : quand elle sonne, une silhouette tres maigre au visage creuse se met a vous suivre."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    N = hexc('17181c', .95)
    for sd in (-1, 1): _membre(c, [(sd*24, -420), (sd*28, -220), (sd*30, -20)], 18, N)
    c.set_source_rgba(*N); _ell(c, 0, -560, 60, 170); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*50, -690), (sd*90, -520), (sd*100, -320)], 16, N)
    c.set_source_rgba(*N); _ell(c, 0, -790, 46, 70); c.fill()
    c.set_source_rgba(*hexc('d9d0bd', .9)); _ell(c, 0, -790, 34, 54); c.fill()
    c.set_source_rgba(*INK); _ell(c, -13, -800, 9, 14); c.fill(); _ell(c, 13, -800, 9, 14); c.fill(); _ell(c, 0, -755, 8, 14); c.fill()
    c.save(); c.translate(-130, -420); c.rotate(-.25)                                         # la cloche rouillee
    _g(c, -70, -150, 70, 0, hexc('b5652c'), hexc('5a2c12')); c.move_to(-60, 0); c.line_to(-46, -140); c.line_to(46, -140); c.line_to(60, 0); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('3a1c0c')); c.arc(0, 8, 14, 0, 2*math.pi); c.fill(); rrect(c, -14, -180, 28, 44, 8); c.fill()
    c.restore()
    c.set_source_rgba(1, 1, 1, .5); c.set_line_width(4)
    for r in (40, 70): c.arc(-130, -500, r, 3.6, 5.4); c.stroke()
    c.restore()

def scp457(c, cx, fy, s=1.0, t=0.0):
    """L'homme qui brule : un feu conscient, de forme humaine, qui grandit avec ce qu'il consume."""
    c.save(); c.translate(cx, fy); c.scale(s, s)
    for k, (col, sc) in enumerate(((hexc('d9300e', .7), 1.0), (hexc('ff8a1a', .85), .78), (hexc('ffe27a', .95), .5))):
        c.save(); c.scale(sc, 1); c.set_source_rgba(*col)
        c.move_to(-120, 0); c.curve_to(-170, -300, -90, -420, -110, -560); c.curve_to(-150, -640, -60, -760, 0, -820 - 30*math.sin(t*7))
        c.curve_to(60, -760, 150, -640, 110, -560); c.curve_to(90, -420, 170, -300, 120, 0); c.close_path(); c.fill()
        for sd in (-1, 1): _membre(c, [(sd*90, -560), (sd*190, -420), (sd*230, -300)], 60*sc + 10, col)
        c.restore()
    c.set_source_rgba(*hexc('2a0a02'))
    for sd in (-1, 1): _ell(c, sd*26, -680, 14, 9); c.fill()
    c.restore()

PROTECTEURS = ['SCP-999', 'SCP-131', 'SCP-914', 'SCP-500', 'SCP-662', 'SCP-529', 'SCP-2295', 'SCP-007', 'SCP-014', 'SCP-001']
CAUCHEMARS = ['SCP-096', 'SCP-173', 'SCP-106', 'SCP-049', 'SCP-682', 'SCP-939', 'SCP-087', 'SCP-035', 'SCP-3008', 'SCP-1471',
              'SCP-060', 'SCP-008', 'SCP-002', 'SCP-003', 'SCP-966', 'SCP-372', 'SCP-513', 'SCP-457']

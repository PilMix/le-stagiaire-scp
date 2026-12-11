"""Casting DUEL v3 (11/12/2026) : 13 SCP qui font peur et peuvent attaquer. Dessins ORIGINAUX d'apres la description
ecrite des articles (SCP Wiki, CC BY-SA 3.0), aucune image reprise, aucun gore. Une palette propre par SCP."""
import math, cairo
from scp_lib import hexc, rrect, text, INK
from cast import _g, _rg, _ell, _membre
from cast2 import glow, _poly, _dents

# ------------------------------------------------- SCP-966 « Les Tueurs de sommeil »  palette vision nocturne (vert IR)
def scp966(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    G1, G2, G3 = hexc('b8ffb0'), hexc('2f7a3a'), hexc('0c2a12')
    glow(c, 0, -450, 420, hexc('5cff6a'), .2)
    for sd in (-1, 1): _membre(c, [(sd*40, -380), (sd*80, -210), (sd*52, -20)], 34, G3)
    _g(c, -100, 0, 100, 0, G2, G3); _ell(c, 0, -530, 92, 190); c.fill()
    c.set_source_rgba(*G1[:3], .35); c.set_line_width(3)
    for i in range(6): y = -640 + i*34; c.move_to(-60, y); c.curve_to(-20, y - 10, 20, y - 10, 60, y); c.stroke()
    for sd in (-1, 1):
        _membre(c, [(sd*80, -660), (sd*160, -500), (sd*210, -340)], 26, G3)
        for k in (-1, 0, 1):
            c.set_source_rgba(*G1); _poly(c, [(sd*208 + k*12 - 5, -345), (sd*(228 + k*6) + k*12, -220), (sd*208 + k*12 + 6, -345)]); c.fill()
    _rg(c, -10, -790, 80, G2, G3); _ell(c, 0, -780, 58, 84); c.fill()
    c.set_source_rgba(*hexc('020a04')); _ell(c, 0, -722, 32, 22); c.fill()
    _dents(c, -28, 28, -730, 6, 12, G1, 1)
    for sd in (-1, 1): glow(c, sd*22, -800, 26, hexc('eaffd8'), 1); c.set_source_rgba(1, 1, 1, 1); _ell(c, sd*22, -800, 9, 5); c.fill()
    c.set_source_rgba(0, 0, 0, .25)
    for i in range(40): c.rectangle(-400, -900 + i*24, 800, 4); c.fill()           # lignes de camera IR
    c.restore()

# ------------------------------------------------- SCP-513 « La Cloche »  palette os pale / rouille
def scp513(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    N, N2 = hexc('2b2620'), hexc('0e0c0a')
    c.set_source_rgba(0, 0, 0, .35); _ell(c, 0, -8, 90, 14); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*24, -430), (sd*30, -230), (sd*26, -20)], 16, N2)
    _g(c, -70, 0, 70, 0, N, N2); _ell(c, 0, -570, 58, 175); c.fill()
    c.set_source_rgba(*hexc('6a5e50', .6)); c.set_line_width(3)
    for i in range(5): y = -660 + i*26; c.move_to(-38, y); c.curve_to(-10, y - 8, 10, y - 8, 38, y); c.stroke()
    for sd in (-1, 1): _membre(c, [(sd*48, -700), (sd*80, -520), (sd*88, -300), (sd*92, -250)], 14, N2)
    _rg(c, 0, -810, 60, hexc('e8dccb'), hexc('a3927c')); _ell(c, 0, -800, 40, 62); c.fill()    # visage creuse, sans nez
    c.set_source_rgba(*hexc('0a0806')); _ell(c, -14, -812, 10, 16); c.fill(); _ell(c, 14, -812, 10, 16); c.fill()
    _ell(c, 0, -762, 10, 16); c.fill()
    c.set_source_rgba(*hexc('7a6a56', .7)); c.set_line_width(2)
    for sd in (-1, 1): c.move_to(sd*30, -790); c.line_to(sd*24, -760); c.stroke()
    c.save(); c.translate(-210, -380); c.rotate(-.35)                                    # la cloche rouillee qui sonne
    glow(c, 0, -60, 120, hexc('ffb46a'), .25)
    _g(c, -60, -150, 60, 0, hexc('c87a3c'), hexc('5c2a10')); c.move_to(-62, 0); c.curve_to(-60, -70, -44, -140, 0, -146); c.curve_to(44, -140, 60, -70, 62, 0); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('8a4a22')); c.set_line_width(6); c.move_to(-60, -10); c.line_to(60, -10); c.stroke()
    c.set_source_rgba(*hexc('3a1a08')); c.arc(0, 12, 14, 0, 2*math.pi); c.fill(); rrect(c, -12, -186, 24, 44, 8); c.fill()
    c.set_source_rgba(*hexc('d98a4a', .8))
    for (x, y) in ((-30, -90), (20, -60), (-10, -40)): c.arc(x, y, 6, 0, 2*math.pi); c.fill()
    c.restore()
    c.set_source_rgba(1, .85, .6, .55); c.set_line_width(4)
    for r in (50, 85): c.arc(-210, -440, r, 3.4, 5.0); c.stroke()
    c.restore()

# ------------------------------------------------- SCP-457 « L'Homme qui brule »  palette blanc-jaune / magenta / rouge sombre
def scp457(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    glow(c, 0, -420, 440, hexc('ff2a5a'), .35)
    for col, sc in ((hexc('8a0a2a', .8), 1.08), (hexc('ff2a5a', .85), .9), (hexc('ff9a2a', .9), .68), (hexc('fff2b0', .95), .4)):
        c.save(); c.scale(sc, 1); c.set_source_rgba(*col)
        c.move_to(-120, 0); c.curve_to(-170, -300, -90, -420, -110, -560); c.curve_to(-150, -650, -60, -770, 0, -840 - 30*math.sin(t*7))
        c.curve_to(60, -770, 150, -650, 110, -560); c.curve_to(90, -420, 170, -300, 120, 0); c.close_path(); c.fill()
        c.restore()
        for sd in (-1, 1): _membre(c, [(sd*90*sc, -580), (sd*200*sc + sd*40, -440), (sd*240*sc + sd*60, -320)], 64*sc + 6, col)
    for i in range(14):                                                               # flammeches
        a = i*1.3; x = 260*math.cos(a); y = -500 + 330*math.sin(a*1.7)
        c.set_source_rgba(*hexc('ffd27a', .8)); c.arc(x, y, 5 + (i % 3)*2, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('3a0010'))
    for sd in (-1, 1): _poly(c, [(sd*10, -700), (sd*44, -712), (sd*40, -688)]); c.fill()
    _ell(c, 0, -640, 22, 12); c.fill()
    c.restore()

# ------------------------------------------------- SCP-372 « Le Sauteur peripherique »  palette sable / ocre / flou
def scp372(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    for k, (dx, a) in enumerate(((60, .12), (30, .25), (0, 1))):                     # trainees de vitesse
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(56 if k == 2 else 70)
        _g(c, -200, -760, 200, 0, hexc('e8d4a8', a), hexc('8a6a3a', a))
        c.move_to(-180 + dx, -40); c.curve_to(-280 + dx, -260, 240 + dx, -300, 150 + dx, -460); c.curve_to(80 + dx, -580, -200 + dx, -560, -40 + dx, -720); c.stroke()
    c.set_source_rgba(*hexc('5a4222', .7)); c.set_line_width(4)
    for i in range(14):
        u = i/13; x = -180 + (330 - 180)*u; y = -40 - 420*u
        c.move_to(x - 20, y); c.line_to(x + 20, y - 8); c.stroke()
    c.save(); c.translate(-40, -730); c.rotate(-.3)
    _rg(c, 0, 0, 80, hexc('f2e2bc'), hexc('a3824c')); _ell(c, 0, 0, 74, 42); c.fill()
    c.set_source_rgba(*hexc('1a0e04')); _ell(c, -54, 6, 26, 16); c.fill()
    _dents(c, -76, -34, -2, 5, 10, hexc('fff6dc'), 1)
    for k in (-1, 1): c.set_source_rgba(*hexc('120a04')); _ell(c, 10 + k*24, -16, 9, 9); c.fill(); c.set_source_rgba(1, .9, .5, 1); c.arc(10 + k*24, -18, 3, 0, 2*math.pi); c.fill()
    c.restore()
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(3)
    for i in range(6): c.move_to(-340, -120 - i*120); c.line_to(-250, -120 - i*120); c.stroke()
    c.restore()

# ------------------------------------------------- SCP-3000 « Anantashesha », la murene geante  palette abysse turquoise / or
def scp3000(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _g(c, 0, -900, 0, 0, hexc('0e4a5a'), hexc('020a10')); rrect(c, -420, -900, 840, 900, 20); c.fill(); rrect(c, -420, -900, 840, 900, 20); c.clip()
    for i in range(5):
        c.set_source_rgba(*hexc('7fe6ff', .07)); _poly(c, [(-300 + i*150, -900), (-240 + i*150, -900), (-80 + i*120, 0), (-160 + i*120, 0)]); c.fill()
    E1, E2 = hexc('5a6a3a'), hexc('1a2010')
    _g(c, -400, 0, 400, 0, E2, E1)                                                    # le corps qui serpente
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(170)
    c.move_to(420, -80); c.curve_to(200, -40, 300, -380, 60, -420); c.stroke()
    c.set_source_rgba(*hexc('c9b25a', .35))
    for i in range(30): x = -200 + (i*61) % 600; y = -470 + (i*43) % 420; c.arc(x, y, 7, 0, 2*math.pi); c.fill()
    _rg(c, -60, -560, 260, E1, E2); c.move_to(180, -440); c.curve_to(120, -700, -200, -720, -330, -600)
    c.line_to(-340, -520); c.curve_to(-200, -480, 60, -380, 180, -360); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('1a0606')); _poly(c, [(-330, -560), (-60, -560), (-300, -470)]); c.fill()      # gueule
    _dents(c, -320, -90, -560, 10, 26, hexc('f0e6c0'), 1)
    _dents(c, -300, -120, -490, 8, 20, hexc('f0e6c0'), -1)
    glow(c, -150, -640, 70, hexc('ffd23a'), .8)
    c.set_source_rgba(*hexc('ffd23a')); _ell(c, -150, -640, 26, 20); c.fill()
    c.set_source_rgba(*INK); _ell(c, -150, -640, 6, 18); c.fill()
    for i in range(16):
        c.set_source_rgba(*hexc('bff8ff', .6)); c.set_line_width(3); c.new_path(); c.arc(-380 + (i*97) % 760, -860 + (i*61) % 800, 5 + i % 4, 0, 2*math.pi); c.stroke()
    c.restore()

# ------------------------------------------------- SCP-2845 « Le Cerf »  palette cramoisi / bois d'or / cosmos violet
def scp2845(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*.9, s*.9)
    R1, R2, OR = hexc('b0202a'), hexc('4a060c'), hexc('f2c45a')
    glow(c, 0, -620, 480, hexc('8a4aff'), .3)
    for i in range(20): c.set_source_rgba(1, 1, 1, .8); c.arc(-400 + (i*137) % 800, -1000 + (i*89) % 500, 2.5, 0, 2*math.pi); c.fill()
    for x in (-170, -110, 120, 180): _membre(c, [(x, -360), (x + 10, -190), (x - 4, -20)], 30, R2)
    for x in (-170, -110, 120, 180): c.set_source_rgba(*hexc('1a0a06')); _ell(c, x - 4, -14, 18, 12); c.fill()
    _rg(c, -40, -420, 260, R1, R2); _ell(c, 0, -420, 230, 110); c.fill()
    _rg(c, 60, -600, 150, R1, R2); _poly(c, [(80, -480), (180, -480), (150, -700), (60, -700)]); c.fill()   # cou
    c.save(); c.translate(110, -760)
    c.set_source_rgba(*OR); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):                                                                 # bois
        c.move_to(sd*30, -60); c.curve_to(sd*80, -160, sd*60, -240, sd*130, -320); c.stroke()
        for (a, b, x2, y2) in ((60, -150, 150, -190), (70, -230, 0, -300), (100, -280, 200, -330)):
            c.move_to(sd*a, b); c.line_to(sd*x2, y2); c.stroke()
    glow(c, 0, -150, 140, OR, .25)
    _rg(c, 0, 0, 90, hexc('f4ece2'), hexc('b8a898')); _ell(c, 0, 0, 62, 86); c.fill()       # visage humain, impassible
    c.set_source_rgba(*INK)
    for sd in (-1, 1): _ell(c, sd*22, -10, 8, 5); c.fill()
    c.set_line_width(3); c.move_to(-4, 10); c.line_to(0, 30); c.line_to(6, 30); c.stroke(); c.move_to(-16, 52); c.line_to(16, 52); c.stroke()
    for sd in (-1, 1): c.set_source_rgba(*R1); _poly(c, [(sd*56, -40), (sd*110, -70), (sd*70, -10)]); c.fill()
    c.restore()
    c.restore()

# ------------------------------------------------- SCP-017 « L'Ombre d'enfant »  palette noir d'encre / violet / projecteurs blancs
def scp017(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*1.25, s*1.25)
    for (x, a) in ((-300, .6), (300, -.6)):                                            # projecteurs
        c.save(); c.translate(x, -700); c.rotate(a)
        g = cairo.LinearGradient(0, 0, 0, 700); g.add_color_stop_rgba(0, 1, 1, .95, .45); g.add_color_stop_rgba(1, 1, 1, .95, 0); c.set_source(g)
        _poly(c, [(-20, 0), (20, 0), (160, 700), (-160, 700)]); c.fill(); c.restore()
    c.set_source_rgba(*hexc('2a0a3a', .5))
    for i in range(9):                                                                 # volutes d'ombre
        a = i*.7; c.set_line_width(14 - i); c.move_to(0, -300); c.curve_to(120*math.cos(a), -420 + 80*math.sin(a), 180*math.cos(a + 1), -300, 230*math.cos(a + 2), -200 + 60*math.sin(a)); c.stroke()
    _g(c, -120, 0, 120, 0, hexc('1a0f24'), hexc('020104'))
    c.move_to(-130, 0); c.curve_to(-150, -150, -110, -330, -70, -370); c.curve_to(-90, -470, -40, -520, 0, -520)
    c.curve_to(40, -520, 90, -470, 70, -370); c.curve_to(110, -330, 150, -150, 130, 0)
    for i in range(6): x0 = 130 - i*44; c.line_to(x0 - 22, -30 - (i % 2)*20); c.line_to(x0 - 44, 0)
    c.close_path(); c.fill()
    c.set_source_rgba(*hexc('b07aff', .35)); c.set_line_width(3)
    c.move_to(-60, -380); c.curve_to(-80, -250, -90, -120, -100, -20); c.stroke()
    c.restore()

# ------------------------------------------------- SCP-1499 « Le Masque a gaz »  palette vert-de-gris / jaune maladif / tours noires
def scp1499(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _g(c, 0, -900, 0, 0, hexc('3a3a2a'), hexc('0e0e0a')); rrect(c, -400, -1010, 800, 1010, 20); c.fill(); rrect(c, -400, -1010, 800, 1010, 20); c.clip()
    c.set_source_rgba(*hexc('07070a'))
    for (x, w, h) in ((-360, 60, 700), (-260, 40, 520), (250, 70, 760), (340, 40, 480)): c.rectangle(x, -h, w, h); c.fill()
    D1, D2 = hexc('4a4632'), hexc('14130c')
    for sd in (-1, 1): _membre(c, [(sd*50, -420), (sd*62, -220), (sd*56, -20)], 50, D2)
    _rg(c, -30, -580, 230, D1, D2); _ell(c, 0, -580, 140, 230); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*120, -720), (sd*200, -520), (sd*210, -300)], 40, D2)
    c.set_source_rgba(*hexc('7a7a4a', .45)); c.set_line_width(5)                     # visqueux
    for i in range(7): x = -100 + i*33; c.move_to(x, -760); c.curve_to(x + 8, -700, x - 6, -640, x + 2, -560 - (i % 3)*30); c.stroke()
    _rg(c, 0, -860, 100, D1, D2); _ell(c, 0, -850, 90, 100); c.fill()
    for (x, y, r) in ((-40, -880, 16), (30, -900, 12), (55, -850, 10), (-60, -830, 9), (5, -840, 14), (-20, -910, 8)):   # yeux nombreux
        glow(c, x, y, r*2.4, hexc('f2e24a'), .7); c.set_source_rgba(*hexc('f7ec7a')); c.arc(x, y, r, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*INK); c.arc(x, y, r*.4, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('0a0806')); _ell(c, 0, -790, 46, 14); c.fill()
    c.save(); c.translate(220, -120); c.rotate(.2)                                   # le masque au premier plan
    _g(c, -90, 0, 90, 0, hexc('6f7a5a'), hexc('2c3322')); _ell(c, 0, -80, 90, 110); c.fill()
    for sd in (-1, 1):
        c.set_source_rgba(*hexc('1a1e14')); c.arc(sd*36, -110, 30, 0, 2*math.pi); c.fill()
        c.set_source_rgba(*hexc('9ad0d6', .6)); c.arc(sd*36, -110, 22, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('2a2e22')); c.arc(0, -20, 34, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('5a6048')); c.arc(0, -20, 20, 0, 2*math.pi); c.fill()
    c.restore()
    c.restore()

# ------------------------------------------------- SCP-280 « Les Yeux dans le noir »  palette noir absolu / blanc / rouge IR
def scp280(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    glow(c, 0, -450, 460, hexc('ff1a2a'), .22)
    N = hexc('000000')
    c.set_source_rgba(*N)
    c.move_to(-170, 0); c.curve_to(-220, -260, -260, -420, -200, -560); c.curve_to(-220, -700, -120, -830, 0, -830)
    c.curve_to(120, -830, 220, -700, 200, -560); c.curve_to(260, -420, 220, -260, 170, 0)
    for i in range(8): x0 = 170 - i*42.5; c.curve_to(x0 - 10, -40, x0 - 30, 20, x0 - 42.5, 0)
    c.close_path(); c.fill()
    for sd in (-1, 1): _membre(c, [(sd*190, -560), (sd*310, -420), (sd*330, -250)], 46, N)
    for sd in (-1, 1):
        for k in (-1, 0, 1): _membre(c, [(sd*330, -250), (sd*(340 + k*14), -180)], 12, N)
    for sd in (-1, 1):                                                                # deux grands yeux blancs, sans pupille
        glow(c, sd*62, -660, 80, hexc('ffffff'), .35)
        c.set_source_rgba(1, 1, 1, 1); _ell(c, sd*62, -660, 46, 30); c.fill()
    c.restore()

# ------------------------------------------------- SCP-4666 « L'Homme de Yule »  palette bleu nuit / neige / rouge sombre
def scp4666(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s*.92, s*.92)
    glow(c, 0, -600, 480, hexc('9ac4ff'), .18)
    C1, C2, FUR = hexc('1f2a44'), hexc('070a14'), hexc('dfe6ee')
    _g(c, -200, 0, 200, 0, C1, C2)                                                    # long manteau, tres grand
    _poly(c, [(-110, -880), (110, -880), (230, -20), (-230, -20)]); c.fill()
    c.set_source_rgba(*hexc('6a1020')); c.set_line_width(10); c.move_to(0, -860); c.line_to(0, -30); c.stroke()
    c.set_source_rgba(*FUR); rrect(c, -240, -50, 480, 50, 24); c.fill()
    for sd in (-1, 1): c.set_source_rgba(*FUR); _poly(c, [(sd*20, -880), (sd*120, -880), (sd*140, -600), (sd*60, -620)]); c.fill()
    for sd in (-1, 1):
        _membre(c, [(sd*110, -860), (sd*200, -640), (sd*220, -420)], 56, C2)
        c.set_source_rgba(*hexc('cfc6bd'));
        for k in (-1.5, -.5, .5, 1.5): _membre(c, [(sd*222, -420), (sd*222 + k*16, -330)], 9, hexc('cfc6bd'))
    c.save(); c.translate(-250, -280)                                                  # le sac
    _g(c, -90, 0, 90, 0, hexc('5a3a2a'), hexc('2a1a10')); _ell(c, 0, 40, 100, 130); c.fill()
    c.set_source_rgba(*hexc('2a1a10')); c.set_line_width(8); c.move_to(-30, -80); c.line_to(30, -80); c.stroke()
    c.restore()
    c.set_source_rgba(*C2); _ell(c, 0, -960, 120, 150); c.fill()                     # capuche
    c.set_source_rgba(*FUR); c.set_line_width(26); _ell(c, 0, -950, 92, 122); c.stroke()
    _rg(c, 0, -950, 90, hexc('d9d0c6'), hexc('8a8078')); _ell(c, 0, -950, 60, 92); c.fill()    # visage long et pale
    c.set_source_rgba(*hexc('050608')); _ell(c, -22, -975, 13, 17); c.fill(); _ell(c, 22, -975, 13, 17); c.fill()
    glow(c, -22, -975, 14, hexc('9ac4ff'), .6); glow(c, 22, -975, 14, hexc('9ac4ff'), .6)
    c.set_source_rgba(*FUR)                                                           # longue barbe blanche
    c.move_to(-52, -930); c.curve_to(-66, -820, -24, -720, 0, -680); c.curve_to(24, -720, 66, -820, 52, -930)
    c.curve_to(30, -900, -30, -900, -52, -930); c.fill()
    c.set_source_rgba(*hexc('0a0a0a')); _ell(c, 0, -912, 16, 6); c.fill()
    for i in range(40): c.set_source_rgba(1, 1, 1, .85); c.arc(-420 + (i*131) % 840, -1250 + (i*97) % 1240, 3 + i % 3, 0, 2*math.pi); c.fill()
    c.restore()

# ------------------------------------------------- SCP-1128 « Le Predateur aquatique »  palette ocean nuit / ecume / oeil blanc
def scp1128(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _g(c, 0, -900, 0, 0, hexc('0a2a4a'), hexc('01040a')); rrect(c, -420, -900, 840, 900, 20); c.fill(); rrect(c, -420, -900, 840, 900, 20); c.clip()
    c.set_source_rgba(*hexc('2a5a8a')); c.move_to(-420, -760)
    for i in range(9): c.curve_to(-420 + i*105 + 30, -790, -420 + i*105 + 70, -730, -420 + (i + 1)*105, -760)
    c.line_to(420, -900); c.line_to(-420, -900); c.close_path(); c.fill()
    c.set_source_rgba(*hexc('e8f4ff', .7)); c.set_line_width(4)
    for i in range(9): c.move_to(-420 + i*105, -762); c.curve_to(-420 + i*105 + 30, -785, -420 + i*105 + 70, -740, -420 + (i + 1)*105, -762); c.stroke()
    c.set_source_rgba(*hexc('6a3a1a')); _poly(c, [(-60, -790), (60, -790), (40, -760), (-40, -760)]); c.fill()   # petite barque
    c.set_source_rgba(*hexc('020608', .95))                                         # l'immense silhouette dessous
    _ell(c, 0, -330, 330, 230); c.fill()
    for (a, l) in ((-2.6, 380), (-2.1, 420), (-1.0, 420), (-.5, 380), (2.5, 300), (.6, 300)):
        c.set_line_width(46); c.set_line_cap(cairo.LINE_CAP_ROUND)
        x1, y1 = l*math.cos(a), -330 + l*math.sin(a)
        c.move_to(0, -330); c.curve_to(x1*.5, -330 + (y1 + 330)*.2, x1*.8 + 40, y1 + 60, x1, y1); c.stroke()
    glow(c, 90, -400, 110, hexc('dff4ff'), .6)
    c.set_source_rgba(*hexc('eef8ff')); _ell(c, 90, -400, 40, 24); c.fill()
    c.set_source_rgba(*INK); _ell(c, 90, -400, 7, 20); c.fill()
    c.restore()

# ------------------------------------------------- SCP-2399 « Le Destructeur defectueux »  palette Jupiter orange / acier / coeur rouge
def scp2399(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    _g(c, 0, -900, 0, 0, hexc('d98a4a'), hexc('5a2a14')); rrect(c, -420, -900, 840, 900, 20); c.fill(); rrect(c, -420, -900, 840, 900, 20); c.clip()
    for i in range(9):                                                                # bandes de Jupiter
        c.set_source_rgba(*(hexc('f2c08a', .35) if i % 2 else hexc('8a3a1a', .35))); c.rectangle(-420, -900 + i*100, 840, 50 + (i % 3)*20); c.fill()
    _g(c, -300, 0, 300, 0, hexc('8a8e96'), hexc('2a2c32'))
    _poly(c, [(-260, -200), (-320, -420), (-180, -700), (180, -700), (320, -420), (260, -200), (120, -120), (-120, -120)]); c.fill()
    c.set_source_rgba(*hexc('1a1b1f')); c.set_line_width(8)
    for (x0, y0, x1, y1) in ((-180, -700, -120, -420), (180, -700, 120, -420), (-320, -420, -120, -420), (320, -420, 120, -420), (-120, -120, -120, -420), (120, -120, 120, -420)):
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    for sd in (-1, 1):                                                                # canons / bras
        _membre(c, [(sd*300, -400), (sd*400, -300), (sd*410, -160)], 40, hexc('3a3c42'))
        c.set_source_rgba(*hexc('ff4a2a')); c.arc(sd*410, -150, 14, 0, 2*math.pi); c.fill()
    glow(c, 0, -420, 200, hexc('ff2a1a'), .7)
    c.set_source_rgba(*hexc('ff3a2a')); c.arc(0, -420, 80, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('ffd0a0')); c.arc(0, -420, 30, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('1a1b1f')); c.set_line_width(6)
    for (x0, y0, x1, y1) in ((-150, -620, -60, -560), (140, -300, 210, -250)): c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()   # fissures
    for i in range(6):                                                                # drones reparateurs
        x = -340 + i*130; y = -800 + (i % 2)*60; c.set_source_rgba(*hexc('2a2c32')); _ell(c, x, y, 18, 10); c.fill()
        c.set_source_rgba(*hexc('ffd04a')); c.arc(x, y, 4, 0, 2*math.pi); c.fill()
    c.restore()

# ------------------------------------------------- SCP-008 « Le Prion » (un employe infecte)  palette vert maladif / blouse grise / jaune biohazard
def scp008(c, cx, fy, s=1.0, t=0.0):
    c.save(); c.translate(cx, fy); c.scale(s, s)
    P, P2 = hexc('9aae7a'), hexc('56684a')
    glow(c, 0, -500, 380, hexc('8aff4a'), .15)
    for sd in (-1, 1): _membre(c, [(sd*40, -330), (sd*60, -170), (sd*48, -20)], 60, hexc('2e3340'))
    for sd in (-1, 1): c.set_source_rgba(*hexc('1a1c22')); rrect(c, sd*50 - 40, -40, 80, 40, 16); c.fill()
    _g(c, -140, 0, 140, 0, hexc('d8dcd6'), hexc('8a8f8a')); _poly(c, [(-130, -620), (130, -620), (150, -260), (40, -250), (60, -300), (-20, -250), (-150, -270)]); c.fill()
    c.set_source_rgba(*hexc('5a5f5a')); c.set_line_width(4); c.move_to(0, -620); c.line_to(0, -270); c.stroke()
    c.set_source_rgba(*hexc('f2d02a')); rrect(c, 40, -560, 70, 50, 6); c.fill()
    c.set_source_rgba(*INK); c.arc(75, -535, 12, 0, 2*math.pi); c.set_line_width(4); c.stroke()
    for sd in (-1, 1): _membre(c, [(sd*120, -600), (sd*200, -560), (sd*310, -560)], 48, hexc('b8bcb6'))    # bras tendus
    for sd in (-1, 1): c.set_source_rgba(*P); c.arc(sd*320, -560, 30, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*P2); rrect(c, -26, -660, 52, 50, 10); c.fill()
    _rg(c, 0, -720, 82, P, P2); c.arc(0, -720, 80, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('3a4430', .6)); c.set_line_width(4)
    for (x0, y0, x1, y1) in ((-60, -760, -30, -700), (40, -770, 60, -720), (-20, -680, 10, -660)): c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.set_source_rgba(*hexc('2a2418')); c.arc(0, -748, 82, math.pi*1.05, math.pi*1.7); c.fill()
    for sd in (-1, 1): glow(c, sd*28, -720, 26, hexc('e8ffb0'), .7); c.set_source_rgba(*hexc('f4ffe0')); _ell(c, sd*28, -720, 14, 10); c.fill()
    c.set_source_rgba(*hexc('1a1a12')); _ell(c, 0, -672, 24, 12); c.fill()
    c.restore()

NOUVEAUX = ['SCP-966', 'SCP-513', 'SCP-457', 'SCP-372', 'SCP-3000', 'SCP-2845', 'SCP-017', 'SCP-1499', 'SCP-280', 'SCP-4666',
            'SCP-1128', 'SCP-2399', 'SCP-008']

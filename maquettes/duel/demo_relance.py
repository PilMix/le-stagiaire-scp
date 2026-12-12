"""Apercu condense (25 s, muet) d'un episode DUEL de 1:30-1:45 avec ROUE DU RETOURNEMENT au milieu.
python3 demo_relance.py SORTIE.webm [planche]"""
import sys, os, io, math, random, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pilote as P
from pilote import *
from duel import _arche, font
from multiprocessing import Pool

OR = dict(fond0=hexc('140c02'), fond1=hexc('6a4508'), acc=hexc('ffc93d'), clair=hexc('fff0c2'), sombre=hexc('2a1a04'))
EVTS = [("PANNE DE COURANT", "BLACKOUT", 'ampoule'), ("UN 2E CAUCHEMAR", "A 2ND NIGHTMARE", 'yeux'),
        ("PORTE VERROUILLÉE", "LOCKED DOOR", 'cadenas'), ("TON PROTECTEUR FUIT", "YOUR PROTECTOR RUNS", 'fuite'),
        ("ALARME GÉNÉRALE", "FULL ALARM", 'alarme')]

def icone(c, kind, t):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == 'ampoule':
        c.set_source_rgba(.25, .22, .18, 1); c.arc(0, -20, 62, 0, 2*math.pi); c.fill()
        c.set_source_rgba(.6, .6, .6, 1); c.rectangle(-30, 40, 60, 40); c.fill()
        c.set_source_rgba(*OR['acc']); c.set_line_width(10); c.move_to(-90, -110); c.line_to(90, 80); c.stroke()
    elif kind == 'yeux':
        c.set_source_rgba(0, 0, 0, 1); c.arc(0, 0, 90, 0, 2*math.pi); c.fill()
        for sd in (-1, 1):
            c.set_source_rgba(1, .2, .25, 1); c.save(); c.translate(sd*36, -6); c.scale(1, .55); c.arc(0, 0, 22, 0, 2*math.pi); c.restore(); c.fill()
    elif kind == 'cadenas':
        c.set_source_rgba(.75, .75, .8, 1); c.set_line_width(18); c.arc(0, -30, 45, math.pi, 2*math.pi); c.stroke()
        c.set_source_rgba(*OR['acc']); rrect(c, -70, -30, 140, 110, 14); c.fill()
        c.set_source_rgba(0, 0, 0, 1); c.arc(0, 15, 14, 0, 2*math.pi); c.fill(); c.rectangle(-5, 15, 10, 35); c.fill()
    elif kind == 'fuite':
        c.set_source_rgba(*BLEU['acc']); c.arc(20, -70, 24, 0, 2*math.pi); c.fill(); c.set_line_width(20)
        c.move_to(10, -40); c.line_to(-10, 20); c.line_to(30, 80); c.stroke(); c.move_to(-10, 20); c.line_to(-60, 70); c.stroke()
        c.move_to(-50, -20); c.line_to(0, -30); c.line_to(50, 0); c.stroke()
        c.set_source_rgba(1, 1, 1, .5); c.set_line_width(8)
        for k in range(3): c.move_to(-110, -40 + k*35); c.line_to(-70, -40 + k*35); c.stroke()
    elif kind == 'alarme':
        c.set_source_rgba(1, .15, .2, 1); c.move_to(-60, 60); c.line_to(-50, -40); c.arc(0, -40, 50, math.pi, 2*math.pi); c.line_to(60, 60); c.close_path(); c.fill()
        c.set_source_rgba(.3, .3, .3, 1); c.rectangle(-80, 60, 160, 26); c.fill()
        c.set_source_rgba(1, .8, .3, 1); c.set_line_width(8)
        for a in (-2.4, -1.57, -.74): c.move_to(110*math.cos(a), -20 + 110*math.sin(a)); c.line_to(140*math.cos(a), -20 + 140*math.sin(a)); c.stroke()

def carte_evt(c, i, lit=1.0, mystere=False, t=0.0):
    w, h = 270, 390; x, y = -w/2, -h/2
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *OR['fond1'][:3], 1); g.add_color_stop_rgba(1, *OR['fond0'][:3], 1)
    _arche(c, x, y, w, h); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*OR['acc']); c.set_line_width(8); c.stroke()
    if mystere:
        text(c, "?", 0, 40, 200, OR['acc'], fnt='Anton')
    else:
        c.save(); c.translate(0, -40); icone(c, EVTS[i][2], t); c.restore()
        fr, en = EVTS[i][0], EVTS[i][1]; s = L(fr, en); sz = 40
        font(c, 'Anton', sz)
        while c.text_extents(s).width > 240: sz -= 2; font(c, 'Anton', sz)
        c.set_source_rgba(0, 0, 0, .6); c.rectangle(x + 8, 110, w - 16, 70); c.fill()
        text(c, s, 0, 160, sz, BLANC, fnt='Anton')
    if lit < 1: _arche(c, x, y, w, h); c.set_source_rgba(0, 0, 0, 1 - lit); c.fill()

def roue_evt(c, cy, cible, p, arrete, t):
    base = int(math.floor(p)); items = sorted(((abs(i - p), i) for i in range(base - 3, base + 5)), reverse=True)
    for d, i in items:
        k = cible if i == cible else [j for j in range(len(EVTS)) if j != cible][i % (len(EVTS) - 1)]
        sc = 1 - .17*min(d, 2.2); x = 540 + (i - p)*ESP*(1 - .05*min(d, 2))
        c.save(); c.translate(x, cy); c.scale(sc, sc)
        carte_evt(c, k, lit=1 - .55*min(d, 1.4)/1.4, mystere=(i == cible and not arrete), t=t); c.restore()
    c.set_source_rgba(*OR['acc']); c.set_line_width(8)
    x0, x1, y0, y1, Lg = 380, 700, cy - 222, cy + 222, 54
    for (x, y, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        c.move_to(x, y + dy*Lg); c.line_to(x, y); c.line_to(x + dx*Lg, y); c.stroke()

T0R, T1R = 10.6, 13.6
def relance(c, t):
    fond_radar(c, 0, H, OR, cy=960, t=t)
    u = eout(seg(t, T0R - .4, T0R))
    neon(c, L("ROUE DU", "TWIST"), 540, 330 - 300*(1 - u), 90, OR)
    neon(c, L("RETOURNEMENT", "WHEEL"), 540, 470 - 300*(1 - u), 120, OR)
    roue_evt(c, 960, 1, pos_roue(t, T0R, T1R, 1, tours=13), t >= T1R, t)
    if T1R <= t < T1R + .35: c.set_source_rgba(1, .9, .5, .5*(1 - (t - T1R)/.35)); c.paint()
def ui_relance(c, t):
    if t < T1R: sous_titre(c, L("MAIS ATTENDS…", "BUT WAIT…"), ("ATTENDS…", "WAIT…"))
    else: sous_titre(c, L("UN 2E CAUCHEMAR ARRIVE.", "A 2ND NIGHTMARE COMES."), ("2E", "2ND"))

def scene_double(t0, zoom=None):
    """Consequence du tirage : SCP-106 sort du sol derriere toi, 096 au fond, 173 entre vous."""
    def fond(c, t):
        couloir_alb(c, t); point(c, 430, 1082, 80, (0, 0, 0), .7, ry=14); SV2.scp096(c, 430, 1080, .36, t=t, rim=hexc('ff6070'))
    def persos(c, t):
        point(c, 680, 1402, 200, (0, 0, 0), .8, ry=30); SV2.scp173(c, 680, 1400, .72, t=0, rim=hexc('9fd4ff'))
        e = eout(seg(t, t0 + .3, t0 + 2.2))
        c.set_source_rgba(.05, .03, .02, .95); c.save(); c.translate(860, 1820); c.scale(1, .22); c.arc(0, 0, 230, 0, 2*math.pi); c.restore(); c.fill()
        c.save(); c.rectangle(0, 0, W, 1820); c.clip(); SV2.scp106(c, 860, 1820 + 700*(1 - e), .8, t=t, enfonce=0); c.restore()
        point(c, 170, 1702, 230, (0, 0, 0), .8, ry=34)
        S2.dessiner(c, 170, 1700, .78, pose='terreur', expr='terreur', t=t, sueur=True, rim=(.8, .9, 1, 1))
    def lum(c, t):
        f = neon_flick(t); cone(c, 540, 320, 160, 540, 1800, 1200, FROID, .24*f, .08*f)
        point(c, 680, 1250, 600, BLEU_L, .3); point(c, 430, 1000, 380, R_, .8); point(c, 860, 1600, 600, (.45, 1, .4), .45)
    def vol(c, t):
        point(c, 860, 1700, 420, (.3, .8, .3), .2)
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - math.hypot(x - 860, y - 1650)/500), (.6, 1, .6), 90, 8, .8)
    def emi(c, t):
        f = neon_flick(t); c.set_source_rgba(.9, .96, 1, f); c.rectangle(474, 304, 132, 18); c.fill()
    ui = st(L("SCP-106 SORT DU SOL.", "SCP-106 RISES FROM THE FLOOR."), ("106", "106"), t0 + .4)
    return lambda t: rendu(t, [(fond, 3), (persos, 0, False)], lum, ambiance=(.03, .035, .05), volumes=vol, emissif=emi, ui=ui,
                           bloom=.7, seuil=.7, zoom=zoom)

def frise(base, t, d):
    """Repere en haut : ou on est dans l'episode reel de 1:30-1:45."""
    def f(tt):
        a = base(tt); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        rrect(c, 40, 40, 520, 64, 32); c.set_source_rgba(0, 0, 0, .65); c.fill()
        text(c, L("APERÇU · ÉPISODE ", "PREVIEW · EPISODE ") + d, 300, 84, 28, BLANC, fnt='Archivo Black')
        s.flush(); return a
    return f

PLANS = [
    (0.0, 4.7, plat(P.roues, P.ui_roues), "0:00"),
    (4.7, 6.6, plat(P.versus, st(L("SURVIVRAS-TU ?", "WILL YOU SURVIVE?"), ("SURVIVRAS", "SURVIVE"), 5.0)), "0:05"),
    (6.6, 10.2, scene_couloir(lambda t: (1 + .14*seg(t, 6.6, 10.2), 580, 900), 6.8), "0:15"),
    (10.2, 15.2, plat(relance, ui_relance), "0:45"),
    (15.2, 19.4, scene_double(15.2, lambda t: (1.08 - .08*seg(t, 15.2, 19.4), 540, 1300)), "0:50"),
    (19.4, 22.6, P.scene_fin(19.4, lambda t: (1 + .1*seg(t, 19.4, 22.6), 540, 700)), "1:25"),
    (22.6, 25.0, plat(lambda c, t: P.fin_carte(c, t, 22.6)), "1:35"),
]
PLANS = [(a, b, frise(f, a, d), d) for a, b, f, d in PLANS]
DUREE = PLANS[-1][1]

def image_t(t):
    for a, b, f, _ in PLANS:
        if a <= t < b: return f(t)
    return PLANS[-1][2](t)

def jpeg(i):
    from PIL import Image
    a = image_t(i/FPS); b = io.BytesIO(); Image.fromarray(a[..., [2, 1, 0]]).save(b, 'JPEG', quality=93); return b.getvalue()

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        from PIL import Image
        ts = [float(x) for x in sys.argv[2].split(',')] if sys.argv[2] != 'planche' else [1.0, 5.6, 8.5, 11.5, 14.5, 17.8, 21.5, 24.5]
        pl = Image.new('RGB', (len(ts)*300, 533))
        for k, t in enumerate(ts): pl.paste(Image.fromarray(image_t(t)[..., [2, 1, 0]]).resize((300, 533)), (k*300, 0))
        pl.save(out); sys.exit()
    n = int(round(DUREE*FPS)); mj = out + '.mjpeg'; t0 = time.time()
    with open(mj, 'wb') as fh, Pool(8) as p:
        for k, b in enumerate(p.imap(jpeg, range(n), chunksize=3)):
            fh.write(b)
            if k % 150 == 0: print(k, n, f"{time.time() - t0:.0f}s", flush=True)
    ff = os.path.expanduser('~/.cache/ms-playwright/ffmpeg-1013/ffmpeg-linux')
    subprocess.run([ff, '-y', '-loglevel', 'error', '-framerate', str(FPS), '-f', 'image2pipe', '-c:v', 'mjpeg', '-i', mj,
                    '-c:v', 'libvpx-vp9', '-crf', '30', '-b:v', '0', '-row-mt', '1', '-deadline', 'good', '-cpu-used', '4', out], check=True)
    os.remove(mj); print("ok", out, f"{time.time() - t0:.0f}s")

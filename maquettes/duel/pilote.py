"""Maquette du pilote DUEL #1 (muette, ~33 s) : intro + debut du recit + extrait acte 3 + outro.
python3 pilote.py SORTIE.webm [planche]"""
import sys, os, io, math, random, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p6_cine import *
import cast2 as K, cast3 as K3
from scp import scp001, scp035
from multiprocessing import Pool

FIGS['SCP-001'] = (lambda c, x, y: scp001.dessiner(c, x, y, 1.0), 'THAUMIEL')
for n in ('SCP-682', 'SCP-1471', 'SCP-939', 'SCP-966', 'SCP-457', 'SCP-2521'):
    m = K3 if n in K3.NOUVEAUX else K; fn = getattr(m, n.lower().replace('-', ''))
    FIGS[n] = ((lambda fn: lambda c, x, y: fn(c, x, y, 1.0))(fn), 'KETER')
BL1 = (['SCP-682', 'SCP-173', 'SCP-1471', 'SCP-001', 'SCP-939'], 1)
RG1 = (['SCP-106', 'SCP-096', 'SCP-966', 'SCP-3008', 'SCP-457'], 1)

def bandeau(c, txt, y, a=1.0, coul=BLANC, sz=64):
    c.set_source_rgba(0, 0, 0, .72*a); c.rectangle(0, y - sz*1.1, W, sz*1.7); c.fill()
    text(c, txt, 540, y + sz*.35, sz, col(coul, a=a), fnt='Anton', stroke=8)

# ------------------------------------------------------------------ INTRO
TB, TR = 2.6, 4.3
def roues(c, t):
    pb = pos_roue(t, 0, TB, 1, tours=12); pr = pos_roue(t, 0, TR, 1, tours=19)
    ecran_double(c, t, BL1, RG1, pb, pr, t >= TB, t >= TR)
    for ts, y0, y1 in ((TB, 0, SEP), (TR, SEP, H)):
        if ts <= t < ts + .35:
            c.set_source_rgba(1, 1, 1, .45*(1 - (t - ts)/.35)); c.rectangle(0, y0, W, y1 - y0); c.fill()
def ui_roues(c, t):
    if t < 2.2:
        a = clamp((2.2 - t)/.3)
        bandeau(c, L("UNE ROUE TE PROTÈGE.", "ONE WHEEL PROTECTS YOU."), 700, a, BLEU['clair'])
        bandeau(c, L("L'AUTRE VEUT TA PEAU.", "THE OTHER WANTS YOU DEAD."), 900, a, ROUGE['clair'])
def versus(c, t): ecran_versus(c, t, 'SCP-173', 'SCP-096', (6, 8), u=seg(t, 4.7, 5.15))

# ------------------------------------------------------------------ RECIT : la photo
def scene_photo(t0, zoom=None):
    def bureau(c, t):
        c.set_source_rgba(*hexc('5a4030')); c.paint()
        c.set_source_rgba(0, 0, 0, .18); c.set_line_width(5)
        for k in range(14):
            y = 140*k + 40; c.move_to(0, y); c.curve_to(360, y + 30, 720, y - 30, W, y + 10); c.stroke()
        for (x, y, a) in ((240, 520, -.25), (820, 1500, .18)):
            c.save(); c.translate(x, y); c.rotate(a); c.set_source_rgba(*hexc('e9e4d8')); c.rectangle(-170, -120, 340, 240); c.fill()
            c.set_source_rgba(.3, .3, .3, 1)
            for i in range(7): c.rectangle(-140, -90 + i*26, 250 - (i % 3)*40, 6); c.fill()
            c.restore()
        cafe(c, 860, 640, .42)
        u = eout(seg(t, t0 + .9, t0 + 1.5)); k = math.cos(math.pi*u)          # la photo se retourne
        c.save(); c.translate(540, 900); c.rotate(-.06); c.scale(max(abs(k), .02), 1)
        c.set_source_rgba(0, 0, 0, .35); c.rectangle(-290 + 14, -340 + 18, 580, 680); c.fill()
        c.set_source_rgba(*hexc('f4f1ea')); c.rectangle(-290, -340, 580, 680); c.fill()
        if k > 0:
            text(c, L("NE PAS REGARDER", "DO NOT LOOK"), 0, 260, 50, hexc('b3121d'), fnt='Comic Relief', bold=True)
            c.set_source_rgba(*hexc('b3121d')); c.set_line_width(6); c.move_to(-200, 290); c.line_to(200, 280); c.stroke()
        else:
            c.save(); c.rectangle(-250, -300, 500, 500); c.clip()
            c.set_source_rgba(*hexc('1a181e')); c.paint()
            SV2.scp096(c, 0, 1650, 2.1, t=0, rim=hexc('ff4058'))
            c.set_source_rgba(.6, 0, .05, .25); c.paint()
            c.restore()
        c.restore()
    def lum(c, t):
        point(c, 540, 900, 900, (1, .82, .55), .42); point(c, 980, 250, 500, (.4, .5, 1), .3)
    def vol(c, t):
        cone(c, 540, -50, 120, 540, 1300, 900, (1, .85, .6), .06, 0)
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - math.hypot(x - 540, y - 900)/700), (1, .85, .6), 80, 5, .7)
    def ui(c, t):
        if t > t0 + 1.6: st(L("TU AS VU SON VISAGE.", "YOU SAW ITS FACE."), ("VISAGE.", "FACE."), t0 + 1.6)(c, t)
        else: st(L("UNE PHOTO SUR TON BUREAU…", "A PHOTO ON YOUR DESK…"), ("PHOTO", "PHOTO"), t0 + .1)(c, t)
    return lambda t: rendu(t, [(bureau, 0)], lum, ambiance=(.05, .045, .05), volumes=vol, ui=ui, bloom=.6, seuil=.7, zoom=zoom,
                           secousse=4 if t0 + 1.5 < t < t0 + 1.9 else 0)

# ------------------------------------------------------------------ ACTE 3 : la sculpture s'interpose
def scene_173(t0, zoom=None):
    def fond(c, t):
        couloir_alb(c, t); point(c, 560, 1082, 80, (0, 0, 0), .7, ry=14)
        SV2.scp096(c, 430, 1080, .32 + .12*seg(t, t0, t0 + 4), t=t, rim=hexc('ff6070'))
    def persos(c, t):
        point(c, 680, 1402, 200, (0, 0, 0), .8, ry=30)
        SV2.scp173(c, 680, 1400, .72, t=0, rim=hexc('9fd4ff'))
        point(c, 170, 1702, 230, (0, 0, 0), .8, ry=34)
        S2.dessiner(c, 170, 1700, .78, pose='recule', expr='terreur', t=t, sueur=True, rim=(.8, .9, 1, 1))
    def lum(c, t):
        f = neon_flick(t)
        cone(c, 540, 320, 160, 540, 1800, 1200, FROID, .26*f, .08*f)
        point(c, 680, 1250, 600, BLEU_L, .3); point(c, 430, 1000, 380, R_, .8 + .2*math.sin(t*6))
    def vol(c, t):
        f = neon_flick(t)
        cone(c, 540, 325, 130, 540, 1700, 900, FROID, .14*f, 0); point(c, 680, 1150, 450, BLEU_L, .14)
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - math.hypot(x - 560, y - 1150)/650), (.6, .85, 1), 120, 8, .9)
    def emi(c, t):
        f = neon_flick(t); c.set_source_rgba(.9, .96, 1, f); c.rectangle(474, 304, 132, 18); c.fill()
    ui = st(L("ELLE S'EST MISE ENTRE VOUS.", "IT STEPPED BETWEEN YOU."), ("ENTRE", "BETWEEN"), t0 + .3)
    return lambda t: rendu(t, [(fond, 3), (persos, 0, False)], lum, ambiance=(.03, .035, .06), volumes=vol, emissif=emi, ui=ui,
                           bloom=.7, seuil=.7, zoom=zoom)

def noir(t0):
    def f(t):
        import numpy as np
        a = np.zeros((H, W, 4), np.uint8); a[..., 3] = 255
        s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        if t > t0 + .3: st(L("FERME LES YEUX.", "CLOSE YOUR EYES."), ("FERME", "CLOSE"), t0 + .3)(c, t)
        if t > t0 + 1.6:
            text(c, "…", 540, 1150, 160, col(BLANC, a=clamp((t - t0 - 1.6)/.4)), fnt='Archivo Black')
        s.flush(); return a
    return f

# ------------------------------------------------------------------ OUTRO
def scene_fin(t0, zoom=None):
    def fond(c, t):
        couloir_alb(c, t)
    def bete(c, t):
        SV2.scp173(c, 540, 3150, 2.9, t=0, rim=hexc('ff4058'))
    def lum(c, t):
        f = neon_flick(t + 1)
        point(c, 540, 300, 1300, FROID, .5*f); point(c, 1000, 1700, 900, R_, .55)
    def vol(c, t):
        poussiere_eclairee(c, t, lambda x, y: max(0, 1 - math.hypot(x - 540, y - 700)/900), FROID, 90, 4, .7)
    def ui(c, t):
        if t < t0 + 1.8: st(L("ELLE T'A SAUVÉ…", "IT SAVED YOU…"), ("SAUVÉ…", "SAVED"), t0 + .2)(c, t)
        else: st(L("MAINTENANT, NE CLIGNE PLUS.", "NOW, DON'T BLINK."), ("CLIGNE", "BLINK."), t0 + 1.8)(c, t)
    return lambda t: rendu(t, [(fond, 10), (bete, 0, False)], lum, ambiance=(.03, .03, .045), volumes=vol, ui=ui,
                           aberr=4, teinte_ombres=(.03, .02, .06), seuil=.7, zoom=zoom, secousse=5 if t > t0 + 3.4 else 0)

def fin_carte(c, t, t0=29.4):
    c.set_source_rgba(*BLEU['fond0']); c.paint(); fond_radar(c, 0, H, BLEU, cy=760, t=t)
    u = eout(seg(t, t0, t0 + .4))
    g = cairo.RadialGradient(540, 760, 30, 540, 760, 520); g.add_color_stop_rgba(0, *BLEU['acc'][:3], .5); g.add_color_stop_rgba(1, *BLEU['acc'][:3], 0)
    c.set_source(g); c.arc(540, 760, 520, 0, 2*math.pi); c.fill()
    c.save(); c.translate(540, 1130); c.scale(1, .16); c.set_source_rgba(0, 0, 0, .55); c.arc(0, 0, 260, 0, 2*math.pi); c.fill(); c.restore()
    c.save(); c.translate(540, 1130); k = .8 + .2*u; c.scale(k, k); c.translate(-540, -1130)
    SV2.scp173(c, 540, 1130, .9, t=0, rim=BLEU['clair']); c.restore()
    neon(c, L("DUEL #1", "DUEL #1"), 540, 200, 100, dict(acc=YEL))
    if t < t0 + .25: c.set_source_rgba(1, 1, 1, .6*(1 - (t - t0)/.25)); c.paint()
    text(c, L("LE PROTECTEUR GAGNE", "THE PROTECTOR WINS"), 540, 1215, 78, BLEU['clair'], fnt='Anton', stroke=10)
    text(c, L("SCP-096 · RECONFINÉ", "SCP-096 · RECONTAINED"), 540, 1305, 46, ROUGE['clair'], fnt='Archivo Black', stroke=8)
    if t > t0 + .9:
        a = clamp((t - t0 - .9)/.3)
        c.set_source_rgba(0, 0, 0, .6*a); rrect(c, 90, 1420, 900, 300, 30); c.fill()
        text(c, L("ET TOI, QUI SORT SUR TES ROUES ?", "WHO DO YOUR WHEELS PICK?"), 540, 1520, 52, col(BLANC, a=a), fnt='Archivo Black')
        text(c, L("Écris ton duel en commentaire", "Write your duel in the comments"), 540, 1610, 44, col(YEL, a=a), fnt='Archivo Black')
        text(c, L("Prochain duel : demain 18 h", "Next duel: tomorrow 6 PM"), 540, 1690, 36, col(BLEU['clair'], a=a*.8), fnt='Archivo Black')

lin = lambda a, b, z0, z1, cx, cy: (lambda t: (z0 + (z1 - z0)*seg(t, a, b), cx, cy))
PLANS = [  # (debut, fin, rendu(t), etiquette)
    (0.0, 4.7, plat(roues, ui_roues), "INTRO"),
    (4.7, 7.4, plat(versus, st(L("SURVIVRAS-TU ?", "WILL YOU SURVIVE?"), ("SURVIVRAS", "SURVIVE"), 5.2)), "INTRO"),
    (7.4, 9.8, scene_horloge(lin(7.4, 9.8, 1.0, 1.08, 540, 1000), 7.6), "ACTE 1"),
    (9.8, 13.6, scene_photo(9.8, lin(9.8, 13.6, 1.0, 1.12, 540, 1050)), "ACTE 1"),
    (13.6, 16.8, scene_couloir(lin(13.6, 16.8, 1.0, 1.14, 580, 900), 13.9), "ACTE 1"),
    (16.8, 18.6, scene_096(lambda t: (1 + .15*eout(seg(t, 16.8, 17.2)), 560, 800), 17.0), "ACTE 1"),
    (18.6, 22.4, scene_173(18.6, lin(18.6, 22.4, 1.0, 1.10, 560, 1150)), "ACTE 3"),
    (22.4, 24.8, noir(22.4), "ACTE 3"),
    (24.8, 29.4, scene_fin(24.8, lin(24.8, 29.4, 1.0, 1.12, 540, 700)), "OUTRO"),
    (29.4, 33.0, plat(fin_carte), "OUTRO"),
]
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
        from PIL import Image, ImageDraw
        ts = [1.0, 3.6, 6.4, 8.6, 10.6, 12.8, 15.5, 17.6, 21.0, 24.2, 25.8, 28.4, 32.5]
        pl = Image.new('RGB', (7*300, 2*560), (20, 20, 20)); d = ImageDraw.Draw(pl)
        for k, t in enumerate(ts):
            pl.paste(Image.fromarray(image_t(t)[..., [2, 1, 0]]).resize((300, 533)), ((k % 7)*300, (k // 7)*560))
            et = next(e for a, b, _, e in PLANS if a <= t < b) if t < DUREE else "OUTRO"
            d.text(((k % 7)*300 + 6, (k // 7)*560 + 536), f"{t:.1f}s {et}", fill=(230, 230, 230))
        pl.save(out); sys.exit()
    n = int(round(DUREE*FPS)); mj = out + '.mjpeg'; t0 = time.time()
    with open(mj, 'wb') as fh, Pool(10) as p:
        for k, b in enumerate(p.imap(jpeg, range(n), chunksize=3)):
            fh.write(b)
            if k % 120 == 0: print(k, n, f"{time.time() - t0:.0f}s", flush=True)
    ff = os.path.expanduser('~/.cache/ms-playwright/ffmpeg-1013/ffmpeg-linux')
    subprocess.run([ff, '-y', '-loglevel', 'error', '-framerate', str(FPS), '-f', 'image2pipe', '-c:v', 'mjpeg', '-i', mj,
                    '-c:v', 'libvpx-vp9', '-crf', '30', '-b:v', '0', '-row-mt', '1', '-deadline', 'good', '-cpu-used', '4', out], check=True)
    os.remove(mj); print("ok", out, f"{time.time() - t0:.0f}s")

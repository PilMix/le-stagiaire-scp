"""Video de demonstration du format DUEL (muette, ~22 s) : python3 demo_duel.py SORTIE.webm [planche]"""
import sys, os, io, math, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p6_cine import *
from multiprocessing import Pool

TB, TR = 2.4, 3.8                                     # arret roue bleue / roue rouge
def roues(c, t):
    pb = pos_roue(t, 0, TB, 2, tours=12); pr = pos_roue(t, 0, TR, 2, tours=19)
    ecran_double(c, t, BL, RG, pb, pr, t >= TB, t >= TR)
    for ts, y0, y1 in ((TB, 0, SEP), (TR, SEP, H)):    # flash a l'arret
        if ts <= t < ts + .35:
            c.set_source_rgba(1, 1, 1, .45*(1 - (t - ts)/.35)); c.rectangle(0, y0, W, y1 - y0); c.fill()
def versus(c, t): ecran_versus(c, t, 'SCP-999', 'SCP-096', (4, 9), u=seg(t, 4.4, 4.85))

lin = lambda a, b, z0, z1, cx, cy: (lambda t: (z0 + (z1 - z0)*seg(t, a, b), cx, cy))
PLANS = [  # (debut, fin, rendu(t))
    (0.0, 4.4, plat(roues)),
    (4.4, 6.8, plat(versus, st(L("SURVIVRAS-TU ?", "WILL YOU SURVIVE?"), ("SURVIVRAS", "SURVIVE"), 5.0))),
    (6.8, 9.4, scene_horloge(lin(6.8, 9.4, 1.0, 1.08, 540, 1000), 7.1)),
    (9.4, 13.0, scene_couloir(lin(9.4, 13.0, 1.0, 1.14, 580, 900), 9.8)),
    (13.0, 15.0, scene_096(lambda t: (1 + .15*eout(seg(t, 13.0, 13.4)), 560, 800), 13.3)),
    (15.0, 18.6, scene_protecteur(lin(15.0, 18.6, 1.06, 1.0, 540, 1100), 15.4)),
    (18.6, 22.0, scene_chute(lin(18.6, 22.0, 1.0, 1.05, 540, 1100), 19.4)),
]
DUREE = PLANS[-1][1]

def image_t(t):
    for a, b, f in PLANS:
        if a <= t < b: return f(t)
    return PLANS[-1][2](t)

def jpeg(i):
    from PIL import Image
    a = image_t(i/FPS); b = io.BytesIO(); Image.fromarray(a[..., [2, 1, 0]]).save(b, 'JPEG', quality=93); return b.getvalue()

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:                               # planche de controle
        from PIL import Image
        ts = [1.2, 3.0, 4.2, 5.4, 8.0, 11.0, 14.0, 16.5, 20.0]
        pl = Image.new('RGB', (9*240, 427))
        for k, t in enumerate(ts): pl.paste(Image.fromarray(image_t(t)[..., [2, 1, 0]]).resize((240, 427)), (k*240, 0))
        pl.save(out); sys.exit()
    n = int(round(DUREE*FPS)); mj = out + '.mjpeg'; t0 = time.time()
    with open(mj, 'wb') as fh, Pool(10) as p:
        for k, b in enumerate(p.imap(jpeg, range(n), chunksize=3)):
            fh.write(b)
            if k % 60 == 0: print(k, n, f"{time.time() - t0:.0f}s", flush=True)
    ff = os.path.expanduser('~/.cache/ms-playwright/ffmpeg-1013/ffmpeg-linux')
    subprocess.run([ff, '-y', '-loglevel', 'error', '-framerate', str(FPS), '-f', 'image2pipe', '-c:v', 'mjpeg', '-i', mj,
                    '-c:v', 'libvpx-vp9', '-crf', '30', '-b:v', '0', '-row-mt', '1', '-deadline', 'good', '-cpu-used', '4', out], check=True)
    os.remove(mj); print("ok", out, f"{time.time() - t0:.0f}s")

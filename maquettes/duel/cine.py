"""Rendu « cinema » des scenes du recit (maquette 11/12/2026) : on dessine la scene a plat (albedo), puis on l'eclaire
avec une carte de lumieres colorees (tout ce qui n'est pas eclaire reste dans le noir), on ajoute la brume volumetrique,
les sources lumineuses (emissif), le halo (bloom), la profondeur de champ et un etalonnage couleur.
Uniquement numpy + PIL + pycairo."""
import math, random, cairo, numpy as np
from PIL import Image, ImageFilter
import scp_lib as _sl
from scp_lib import W, H, hexc

# ---------------------------------------------------------------- conversions
def _surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def _np(s):
    s.flush(); return np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32)/255   # B G R A premultiplie

CAM = [None]
def _cam(c):
    if CAM[0]:
        z, cx, cy = CAM[0]; c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)

def calque(fn, t, fond=None):
    s, c = _surf(); _cam(c)
    if fond is not None: c.set_source_rgba(*fond); c.paint()
    fn(c, t); return _np(s)

def flou(a, r, ech=4):
    """Flou gaussien rapide (reduction, flou PIL, agrandissement). a : float H x W x 4 (0-1)."""
    if r <= 0: return a
    h, w = H//ech, W//ech
    im = Image.fromarray((a.clip(0, 1)*255).astype(np.uint8), 'RGBA').resize((w, h), Image.BOX)
    im = im.filter(ImageFilter.GaussianBlur(max(.5, r/ech))).resize((W, H), Image.BILINEAR)
    return np.asarray(im, np.float32)/255

def sur(dst, src):
    return src + dst*(1 - src[..., 3:4])

# ---------------------------------------------------------------- texture (beton / peinture usee), calculee une fois
def _texture():
    r = np.random.default_rng(11)
    t = np.zeros((H, W), np.float32)
    for sc, amp in ((8, .5), (32, .3), (120, .2)):
        n = r.normal(0, 1, (H//sc + 2, W//sc + 2)).astype(np.float32)
        im = Image.fromarray(((n - n.min())/(n.max() - n.min())*255).astype(np.uint8)).resize((W + sc*2, H + sc*2), Image.BICUBIC)
        t += amp*(np.asarray(im, np.float32)[:H, :W]/255 - .5)
    return (1 + .38*t)[..., None]
TEX = _texture()

# ---------------------------------------------------------------- rendu complet
def rendu(t, couches, lumieres, ambiance=(.05, .06, .09), gain=2.4, volumes=None, emissif=None, bloom=.9, seuil=.55,
          teinte_ombres=(.02, .05, .09), teinte_lum=(1.0, .96, .9), aberr=2, secousse=0.0, texture=True, ui=None, zoom=None):
    """couches : [(fn(c, t), flou_px, texture?)] du fond vers l'avant (albedo, eclairage plat).
    lumieres : fn(c, t) dessine les lumieres (gradients colores) ; on les additionne. ambiance : lumiere minimale.
    volumes : fn(c, t) brume eclairee, rayons (ajoutes, floutes). emissif : fn(c, t) sources (neons, ecrans, yeux) non eclairees.
    ui : fn(c, t) dessine APRES l'etalonnage (sous-titres, HUD). Renvoie le tableau BGRA uint8 grain + vignette compris."""
    CAM[0] = zoom(t) if callable(zoom) else zoom
    alb = np.zeros((H, W, 4), np.float32)
    for k in couches:
        fn, r = k[0], k[1]; tx = k[2] if len(k) > 2 else texture
        a = calque(fn, t)
        if tx: a[..., :3] *= TEX
        alb = sur(alb, flou(a, r, 2) if r else a)
    s, c = _surf(); c.set_source_rgba(*ambiance, 1); c.paint(); c.set_operator(cairo.OPERATOR_ADD); _cam(c); lumieres(c, t)
    lum = _np(s)[..., :3]
    lum = flou(np.dstack([lum, np.ones((H, W, 1), np.float32)]), 24, 8)[..., :3]
    img = alb[..., :3]*lum*gain
    if volumes:
        v = calque(volumes, t); img += flou(v, 30, 8)[..., :3]
    if emissif:
        e = calque(emissif, t); img = img*(1 - e[..., 3:4]) + e[..., :3]
    if bloom:
        b = np.clip(img - seuil, 0, None)
        b4 = np.dstack([b.clip(0, 1), np.ones((H, W, 1), np.float32)])
        img += bloom*(flou(b4, 40, 8)[..., :3] + .6*flou(b4, 120, 16)[..., :3])
    # etalonnage : ombres teintees, hautes lumieres chaudes, courbe en S douce
    l = img.mean(axis=2, keepdims=True).clip(0, 1)
    img = img + np.array(teinte_ombres[::-1], np.float32)*(1 - l)**3
    img = img*(np.array(teinte_lum[::-1], np.float32)*l + (1 - l))
    img = img/(1 + .35*img)*1.35                               # compression douce des hautes lumieres
    img = np.clip(img, 0, 1)
    img = img*img*(3 - 2*img)*.35 + img*.65                     # contraste
    if aberr:                                                    # aberration chromatique sur les bords
        img[..., 2] = np.roll(img[..., 2], aberr, axis=1); img[..., 0] = np.roll(img[..., 0], -aberr, axis=1)
    out = np.zeros((H, W, 4), np.uint8); out[..., :3] = (img*255).astype(np.uint8); out[..., 3] = 255
    if secousse:
        r = random.Random(int(t*30)); dx, dy = int(r.uniform(-1, 1)*secousse), int(r.uniform(-1, 1)*secousse)
        out = np.roll(np.roll(out, dx, axis=1), dy, axis=0)
    CAM[0] = None
    if ui:
        s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); ui(c, t); s.flush()
    return _sl.post(out, t)

# ---------------------------------------------------------------- briques de lumiere
def point(c, x, y, r, coul, a=1.0, ry=None):
    c.save(); c.translate(x, y)
    if ry: c.scale(1, ry/r)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, r)
    g.add_color_stop_rgba(0, *coul[:3], a); g.add_color_stop_rgba(.35, *coul[:3], a*.45); g.add_color_stop_rgba(1, *coul[:3], 0)
    c.set_source(g); c.arc(0, 0, r, 0, 2*math.pi); c.fill(); c.restore()

def cone(c, x0, y0, w0, x1, y1, w1, coul, a=1.0, a_bout=0.0):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *coul[:3], a); g.add_color_stop_rgba(1, *coul[:3], a_bout)
    c.move_to(x0 - w0/2, y0); c.line_to(x0 + w0/2, y0); c.line_to(x1 + w1/2, y1); c.line_to(x1 - w1/2, y1); c.close_path()
    c.set_source(g); c.fill()

def poussiere_eclairee(c, t, zone, coul=(1, 1, 1), n=70, graine=4, a=.7):
    """Poussieres qui ne brillent que dans le faisceau : zone(x, y) -> 0..1."""
    r = random.Random(graine)
    for _ in range(n):
        x0, y0, v = r.uniform(0, W), r.uniform(0, H), r.uniform(8, 30)
        x = (x0 + math.sin(t*.6 + x0)*25) % W; y = (y0 + t*v) % H
        k = zone(x, y)
        if k > .02:
            c.set_source_rgba(*coul[:3], a*k*r.uniform(.3, 1)); c.arc(x, y, r.uniform(1.5, 4), 0, 2*math.pi); c.fill()

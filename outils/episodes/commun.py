"""Outils communs aux episodes (a partir du Jour 2) : coups de tension (camera + flash + son), talkie du superviseur,
obscurite a la lampe, cellule d'acier, porte blindee, trace au sol. Tout est en sons purs (jamais de bruit)."""
import math, random, numpy as np, cairo
from scp_lib import *
from scp_son import SR

class Coups:
    """Liste de (instant, force). camera() : zoom brusque + secousse ; flash() : eclair blanc ; glitchs() : pour rendre_video."""
    def __init__(self, coups): self.l = coups
    def camera(self, c, t, cx=540, cy=960):
        z, sh = 1.0, 0.0
        for a, f in self.l:
            if a <= t < a + 0.8:
                u = (t - a)/0.8; z += 0.16*f*(1 - u)**2; sh += 28*f*(1 - u)**3
        r = random.Random(int(t*FPS)*13)
        c.translate(cx + r.uniform(-1, 1)*sh, cy + r.uniform(-1, 1)*sh); c.scale(z, z); c.translate(-cx, -cy)
    def flash(self, c, t):
        for a, f in self.l:
            if a <= t < a + 0.1: c.set_source_rgba(1, 1, 1, 0.55*f*(1 - (t - a)/0.1)); c.paint()
    def glitchs(self, extra=()):
        return sorted([(a - 0.03, a + 0.12 + 0.12*f, f) for a, f in self.l] + list(extra))

def secousse(c, t, force):
    r = random.Random(int(t*FPS)*29); c.translate(r.uniform(-1, 1)*force, r.uniform(-1, 1)*force)

def zoom(c, z, cx=540, cy=960):
    c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)

# ---------------------------------------------------------------- sons de tension
def stinger(b, at, g=1.0):
    """Coup : accord dissonant tres court + impact grave."""
    L = int(1.6*SR); k = np.arange(L)/SR
    env = np.minimum(1, k/0.004)*np.exp(-k/0.45)
    s = sum(np.sin(2*np.pi*f*k)*a for f, a in ((233.1, 0.30), (246.9, 0.30), (349.2, 0.22), (493.9, 0.18), (987.8, 0.08)))
    b._add(b.sfx, s*env, at, 0.55*g); b.boum(at, 0.9*g)

def montee(b, at, duree, g=0.35):
    """Son qui monte avant un coup."""
    L = int(duree*SR); k = np.arange(L)/SR; f = 300 + 900*(k/duree)**2
    s = (np.sin(2*np.pi*np.cumsum(f)/SR) + 0.5*np.sin(2*np.pi*np.cumsum(f*1.06)/SR))*(k/duree)**1.5
    b._add(b.sfx, s, at, g)

def bips(b, at, n=5, g=0.35):
    """Gresillement du talkie, en bips purs."""
    L = int(0.07*SR); k = np.arange(L)/SR
    for i in range(n):
        b._add(b.sfx, np.sign(np.sin(2*np.pi*(1300 + 300*(i % 2))*k))*0.4*np.minimum(1, (0.07 - k)/0.01), at + i*0.09, g)

def boing(b, at, g=0.4, f0=180):
    """Rebond comique (glissando doux), pour une gelee qui saute."""
    L = int(0.35*SR); k = np.arange(L)/SR; f = f0 + 500*k/0.35
    b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k/0.15), at, g)

def cloche(b, at, g=0.6):
    """Cloche claire (fin de cycle d'une machine)."""
    L = int(2.0*SR); k = np.arange(L)/SR
    s = sum(np.sin(2*np.pi*f*k)*a for f, a in ((880, 0.5), (1320, 0.25), (2210, 0.12)))*np.exp(-k/0.7)
    b._add(b.sfx, s, at, g)

def tictac(b, debut, fin, ecart=0.25, g=0.35):
    """Tic-tac d'horlogerie."""
    L = int(0.03*SR); k = np.arange(L)/SR
    for i, tt in enumerate(np.arange(debut, fin, ecart)):
        f = 3200 if i % 2 else 2500
        b._add(b.sfx, np.sin(2*np.pi*f*k)*np.exp(-k/0.004), tt, g)

# ---------------------------------------------------------------- decors
def obscurite(c, x, y, r, noir=0.94):
    g = cairo.RadialGradient(x, y, r*0.35, x, y, r)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, noir); g.set_extend(cairo.EXTEND_PAD)
    c.set_source(g); c.paint()

def rouge(c, t, k=1.0):
    c.set_source_rgba(0.9, 0.05, 0.1, (0.28 + 0.18*math.sin(t*14))*k); c.paint()

def talkie(c, t, t0, lignes, rouges=(), cri=False):
    """Talkie-walkie du superviseur (les autres personnages ne parlent que par texte)."""
    u = eout(seg(t, t0, t0 + 0.35)); c.save()
    c.translate(540 + (10*math.sin(t*70) if cri else 0), 760 + (1-u)*1400); c.rotate(0.04 + (0.02*math.sin(t*50) if cri else 0))
    def corps(c, sh, a):
        c.rectangle(150, -560, 34, 160); fillc(c, sh, hexc('1b1f25'), a); c.fill()
        rrect(c, -330, -420, 660, 820, 40); fillc(c, sh, hexc('232831'), a); c.fill()
    shadowed(c, corps, 12, 16, 0.5)
    c.set_source_rgba(*(hexc('2a0a0e') if cri else hexc('0f1a12'))); rrect(c, -280, -360, 560, 470, 18); c.fill()
    vert = hexc('7dffa0')
    n = 999 if cri else int(clamp((t - t0 - 0.25)/1.3)*sum(len(l) for l in lignes)); k = 0
    for i, l in enumerate(lignes):
        s = l[:max(0, n - k)]; k += len(l)
        text(c, s, -250, (-250 + i*105) if cri else (-300 + i*44), 88 if cri else 32, RED if (i in rouges or cri) else vert,
             fnt='Anton' if cri else 'DejaVu Sans Mono', align='l', bold=True)
    for i in range(6):
        c.set_source_rgba(0.05, 0.05, 0.06, 1); c.rectangle(-200 + i*70, 170, 40, 160); c.fill()
    c.set_source_rgba(*(RED if int(t*(10 if cri else 3)) % 2 == 0 else hexc('5a1018'))); c.arc(240, 360, 16, 0, 2*math.pi); c.fill()
    c.restore()

def trace_sol(c, t, u, couleur=(0.95, 0.55, 0.12, 0.85)):
    """Trace qui file vers le fond du couloir (perspective), u : 0 -> 1 longueur visible."""
    c.save(); c.set_source_rgba(*couleur)
    for k in range(int(14*u)):
        y = 1900 - k*70; w = 120 - k*7; x = 540 + 30*math.sin(k*0.9)
        c.save(); c.translate(x, y); c.scale(1, 0.32); c.arc(0, 0, max(8, w), 0, 2*math.pi); c.restore(); c.fill()
    c.restore()

def couloir_fond(c, t, f=1.0):
    """Couloir en perspective vers le fond (sol, murs, plafonniers)."""
    c.set_source_rgba(*col(WALL, k=f)); c.paint()
    c.set_source_rgba(*col(hexc('11161f'), k=f))
    c.move_to(0, 1920); c.line_to(440, 1000); c.line_to(640, 1000); c.line_to(1080, 1920); c.close_path(); c.fill()
    c.set_source_rgba(*col(WALL2, k=f))
    c.move_to(0, 0); c.line_to(440, 760); c.line_to(440, 1000); c.line_to(0, 1920); c.close_path(); c.fill()
    c.move_to(1080, 0); c.line_to(640, 760); c.line_to(640, 1000); c.line_to(1080, 1920); c.close_path(); c.fill()
    c.set_source_rgba(0.02, 0.02, 0.03, 1); c.rectangle(440, 760, 200, 240); c.fill()
    for k in range(4):
        y = 120 + k*190; w = 300 - k*60
        c.set_source_rgba(1, 0.96, 0.85, 0.5*f); c.rectangle(540 - w/2, y, w, 18 - k*3); c.fill()

def porte_blindee(c, t, plaque="SCP-682", classe="KETER", tremble=0.0, f=1.0):
    """Grande porte blindee de confinement vue de face, avec plaque."""
    c.save(); secousse(c, t, tremble)
    c.set_source_rgba(*col(WALL, k=f)); c.paint()
    hazard(c, 80, 260, 920, 50); hazard(c, 80, 1330, 920, 50)
    def porte(c, sh, a): rrect(c, 120, 320, 840, 1000, 16); fillc(c, sh, hexc('4b5361'), a); c.fill()
    shadowed(c, porte, 10, 14, 0.5)
    c.set_source_rgba(*col(hexc('3a414d'), k=f)); c.rectangle(538, 320, 6, 1000); c.fill()
    c.set_source_rgba(*col(hexc('6c7584'), k=f))
    for x in (170, 910):
        for y in range(380, 1300, 120): c.arc(x, y, 12, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0.06, 0.06, 0.07, 1); rrect(c, 300, 520, 480, 230, 14); c.fill()
    text(c, plaque, 540, 650, 110, RED, fnt='Anton')
    text(c, T("classe") + T(classe) if classe in ("SUR", "EUCLIDE", "KETER", "THAUMIEL") else classe, 540, 720, 40, hexc('f2f2f2'), fnt='DejaVu Sans Mono', bold=True)
    c.restore()

# ---------------------------------------------------------------- episodes bilingues (ajout du 01/12/2026)
import json as _json, os as _os, re as _re

def langue_env():
    """Langue de l'episode : SCP_LANGUE=fr|en (defaut fr)."""
    return _os.environ.get("SCP_LANGUE", "fr")

def charger_voix(dossier):
    """Durees des wav d'un dossier de voix (cle -> secondes)."""
    import soundfile as sf
    return {f[:-4]: sf.info(f"{dossier}/{f}").duration for f in _os.listdir(dossier) if f.endswith(".wav")}

def ecrit(texte, numeros=()):
    """Texte a afficher (sous-titres) a partir du texte dit : {SCP} + numero en lettres -> SCP-XXX, '...' -> '…'."""
    t = texte[0] if isinstance(texte, list) else texte
    for dit, num in numeros: t = t.replace("{SCP} " + dit, num)
    t = t.replace("{SCP}", "SCP").replace("...", "…")
    return t

def morceaux(texte, maxc=14, maxm=3):
    """Decoupe en morceaux courts (1 a 3 mots, <= maxc caracteres) en majuscules, coupure apres la ponctuation."""
    mots = _re.sub(r'\s+([:!?])', '\u00a0\\1', texte.upper()).split(' '); mots = [m for m in mots if m]   # ponctuation collee au mot (espace insecable)
    out, cur = [], []
    for m in mots:
        essai = " ".join(cur + [m])
        if cur and (len(essai) > maxc or len(cur) >= maxm or _re.search(r"[.,!?…:]$", cur[-1])):
            out.append(" ".join(cur)); cur = [m]
        else: cur.append(m)
    if cur: out.append(" ".join(cur))
    return out

def sous_titres_auto(st, specs, voix_dir, V, numeros=(), y=1660, sauf=()):
    """Ajoute les sous-titres de toutes les repliques placees (V : cle -> instant)."""
    for k, at in V.items():
        if k in sauf or k not in specs: continue
        st.ajouter(f"{voix_dir}/{k}.wav", at, morceaux(ecrit(specs[k]["texte"], numeros)), y)

# ---------------------------------------------------------------- accroche (1,5 s) + boucle de fin (ajout du 01/12/2026)
def produire(mode, nom, dessin, son, duree, glitchs, t_source, textes_accroche, inst, out="/home/claude/sortie", d0=1.5,
             coupe1=None, coupe2=None):
    """Episode complet avec accroche au debut et fondu en boucle a la fin (assets.avec_accroche + scp_son.son_accroche).
    inst : instants de controle (temps de l'episode, sans accroche). textes_accroche : {'fr': ..., 'en': ...}."""
    import subprocess
    from assets import avec_accroche
    from scp_son import son_accroche
    import scp_lib
    DESSIN, TOTAL = avec_accroche(dessin, t_source, duree, textes_accroche[scp_lib.LANGUE], d0)
    G2 = [(0.0, 0.12, 1.0), (d0 - 0.05, d0 + 0.15, 1.0)] + [(a + d0, b + d0, f) for a, b, f in glitchs]
    if mode == "controle":
        return images_controle(DESSIN, [0.3, 1.2] + [x + d0 for x in inst] + [TOTAL - 0.5, TOTAL - 0.1], f"{out}/{nom}.png", G2)
    if mode == "recoller":
        recoller(DESSIN, TOTAL, G2, f"{out}/muette-{nom}.mp4", d0 + coupe1, d0 + coupe2)
    else:
        rendre_video(DESSIN, TOTAL, f"{out}/muette-{nom}.mp4", G2)
    son(f"{out}/son_ep-{nom}.wav"); son_accroche(TOTAL, f"{out}/son_acc-{nom}.wav", d0)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{out}/son_acc-{nom}.wav", '-i', f"{out}/son_ep-{nom}.wav", '-filter_complex',
                    f"[1]adelay={int(d0*1000)}:all=1[e];[0][e]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]", '-map', '[a]',
                    f"{out}/son-{nom}.wav"], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{out}/muette-{nom}.mp4", '-i', f"{out}/son-{nom}.wav", '-map', '0:v',
                    '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', f"{out}/{nom}.mp4"], check=True)
    return f"{out}/{nom}.mp4 {round(TOTAL, 1)}"

def _encoder(dessin, i0, i1, sortie, glitchs):
    import subprocess
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', sortie], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(image(dessin, i/FPS, glitchs).tobytes())
    p.stdin.close(); assert p.wait() == 0

def recoller(dessin, total, glitchs, sortie, t1, t2):
    """Mise a jour rapide d'un episode existant (SCP_ANCIEN_MP4) : on ne dessine que [0, t1) et [t2, fin) ; entre les deux,
    on reprend l'ancienne video decalee de SCP_DELTA images (reencodee aux memes reglages), puis concat -c copy."""
    import subprocess, os, tempfile
    ancien, delta = os.environ["SCP_ANCIEN_MP4"], int(os.environ["SCP_DELTA"])
    a, b, n = int(round(t1*FPS)), int(round(t2*FPS)), int(round(total*FPS))
    d = tempfile.mkdtemp()
    _encoder(dessin, 0, a, f"{d}/a.mp4", glitchs)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', ancien, '-an', '-vf',
                    f"select='between(n,{a - delta},{b - delta - 1})',setpts=N/{FPS}/TB", '-r', str(FPS),
                    '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f"{d}/b.mp4"], check=True)
    _encoder(dessin, b, n, f"{d}/c.mp4", glitchs)
    open(f"{d}/l.txt", "w").write("".join(f"file '{d}/{x}.mp4'\n" for x in "abc"))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f"{d}/l.txt", '-c', 'copy', sortie], check=True)

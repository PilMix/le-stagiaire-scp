"""Detecte les sifflantes (s, ch, z) d'un wav : segments ou l'energie > 4 kHz domine. Sert a reperer un « S-SCP » begaye."""
import numpy as np, soundfile as sf, sys
def segments(wav, t0=0.0, t1=None):
    a, sr = sf.read(wav); a = a if a.ndim == 1 else a.mean(1)
    a = a[int(t0*sr): int(t1*sr) if t1 else None]
    n = int(0.01*sr); F = np.abs(np.fft.rfft(a[:len(a)//n*n].reshape(-1, n)*np.hanning(n), axis=1))**2
    f = np.fft.rfftfreq(n, 1/sr); hi = F[:, f > 4000].sum(1); tot = F.sum(1) + 1e-12
    e = 10*np.log10(tot + 1e-12); r = hi/tot
    on = (r > 0.45) & (e > e.max() - 40)
    segs, deb = [], None
    for i, v in enumerate(list(on) + [False]):
        if v and deb is None: deb = i
        if not v and deb is not None:
            if i - deb >= 3: segs.append((round(t0 + deb*0.01, 2), round(t0 + i*0.01, 2)))
            deb = None
    return segs
if __name__ == "__main__":
    for w in sys.argv[1:]: print(w, segments(w))

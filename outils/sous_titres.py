"""Calcule quand afficher chaque morceau de sous-titre : la duree est repartie sur les moments
ou la voix parle vraiment (les pauses ne comptent pas), au prorata du nombre de lettres."""
import numpy as np, soundfile as sf
def minutage(wav, morceaux, debut):
    a, sr = sf.read(wav); fr = int(0.02*sr); n = len(a)//fr
    e = np.array([np.sqrt(np.mean(a[i*fr:(i+1)*fr]**2)) for i in range(n)])
    parle = e > 0.04*e.max()
    cum = np.cumsum(parle)/max(1, parle.sum())          # part de parole ecoulee a chaque trame
    poids = np.cumsum([0]+[len(m.replace(' ', '')) for m in morceaux]); poids = poids/poids[-1]
    res = []
    for k, m in enumerate(morceaux):
        i0 = int(np.searchsorted(cum, poids[k]+1e-6)); i1 = int(np.searchsorted(cum, poids[k+1]-1e-6))
        res.append((m, round(debut + i0*0.02, 2), round(debut + (i1+1)*0.02, 2)))
    return res

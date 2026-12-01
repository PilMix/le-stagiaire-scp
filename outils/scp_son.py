"""Bande son de « Le Stagiaire SCP » : musique d'ambiance faite de notes (jamais de souffle ni de bruit blanc),
effets sonores synthetiques et voix off. Tout est en 48 kHz stereo.

    b = Bande(duree)
    b.tics(roulette.instants_tics()); b.boum(4.6); b.tampon(11.2); b.sirene(16.2, 0.8); b.carillon(17.5)
    b.musique(fin=16.2)
    b.voix("l1.wav", 0.3) ...
    b.ecrire("son.wav")
"""
import math, numpy as np, soundfile as sf

SR = 48000

class Bande:
    def __init__(self, duree):
        self.n = int(duree*SR); self.t = np.arange(self.n)/SR
        self.sfx = np.zeros(self.n); self.mus = np.zeros(self.n); self.vox = np.zeros(self.n)

    def _add(self, piste, sig, at, g=1.0):
        i = int(at*SR); j = min(self.n, i + len(sig))
        if i < self.n: piste[i:j] += g*sig[:j-i]

    # ---- effets sonores (sons purs, sans bruit)
    def tics(self, instants, g=0.35):
        """Clics de la roulette."""
        L = int(0.05*SR); k = np.arange(L)/SR
        click = (np.sin(2*np.pi*2300*k) + 0.5*np.sin(2*np.pi*1150*k))*np.exp(-k/0.006)
        for tt in instants: self._add(self.sfx, click, tt, g)

    def boum(self, at, g=0.9):
        """Impact grave (arret de la roulette, revelation, porte qui claque)."""
        L = int(2.5*SR); k = np.arange(L)/SR
        f = 40 + 90*np.exp(-k/0.08)
        self._add(self.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k/0.7), at, g)

    def tampon(self, at, g=0.9):
        """Coup sourd (tampon sur la fiche, pas lourd, objet qui tombe)."""
        L = int(0.4*SR); k = np.arange(L)/SR
        self._add(self.sfx, np.sin(2*np.pi*70*k)*np.exp(-k/0.07), at, g)

    def sirene(self, at, duree=0.8, g=0.6):
        """Alarme de breche de confinement."""
        L = int(duree*SR); k = np.arange(L)/SR
        s = np.sin(2*np.pi*np.cumsum(600 + 250*np.sin(2*np.pi*3*k))/SR)*0.25*np.minimum(1, (duree-k)/0.1)
        self._add(self.sfx, s, at, g)

    def grincement(self, at, duree=1.2, g=0.4):
        """Porte qui grince (glissando aigu et rugueux, sans bruit)."""
        L = int(duree*SR); k = np.arange(L)/SR
        f = 380 + 160*np.sin(2*np.pi*0.7*k) + 40*np.sin(2*np.pi*23*k)
        s = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.15*np.sin(np.pi*k/duree)
        self._add(self.sfx, s, at, g)

    def carillon(self, at, g=1.0):
        """Petit carillon grave (ecran « À suivre »)."""
        L = int(1.0*SR); k = np.arange(L)/SR
        self._add(self.sfx, (np.sin(2*np.pi*196*k)*0.3 + np.sin(2*np.pi*277*k)*0.2)*np.exp(-k/0.5), at, g)

    def battement(self, at, n=4, ecart=0.55, g=0.8):
        """Battements de coeur (tension)."""
        for i in range(n):
            for dt, a in ((0, 1.0), (0.16, 0.7)):
                self.tampon(at + i*ecart + dt, g*a)

    # ---- musique d'ambiance : notes seulement
    def musique(self, debut=0.0, fin=None, niveau=0.05, graine=3,
                accords=((110.0, 130.8, 164.8), (87.3, 110.0, 130.8), (73.4, 87.3, 110.0), (82.4, 103.8, 123.5))):
        """Nappe grave en La mineur (Am F Dm E, 4 s par accord) + notes de boite a musique toutes les 2 s.
        niveau 0.05 = nettement sous la voix. S'arrete en fondu a `fin`."""
        fin = fin if fin is not None else self.n/SR
        def note(f, d, amp, att=0.8, rel=1.2):
            L = int(d*SR); k = np.arange(L)/SR
            env = np.minimum(1, k/att)*np.clip((d-k)/rel, 0, 1)
            return (np.sin(2*np.pi*f*k) + 0.3*np.sin(2*np.pi*2*f*k + 0.5) + 0.12*np.sin(2*np.pi*3*f*k))*env*amp*(1 + 0.06*np.sin(2*np.pi*0.3*k))
        for i, tt in enumerate(np.arange(debut, fin, 4.0)):
            for f in accords[i % len(accords)]: self._add(self.mus, note(f, 4.6, niveau), tt)
        r = np.random.default_rng(graine); box = [440.0, 523.3, 587.3, 659.3, 784.0, 880.0]
        for tt in np.arange(debut + 1.0, fin - 1, 2.0):
            L = int(1.6*SR); k = np.arange(L)/SR; f = box[r.integers(len(box))]
            self._add(self.mus, (np.sin(2*np.pi*f*k) + 0.25*np.sin(2*np.pi*4*f*k))*np.exp(-k/0.5)*niveau*0.6, tt)
        m = self.t >= fin; self.mus[m] *= np.exp(-(self.t[m]-fin)*6)

    # ---- voix
    def voix(self, wav, at, g=1.25):
        v, sr = sf.read(wav)
        if v.ndim > 1: v = v.mean(1)
        v = np.interp(np.arange(int(len(v)*SR/sr))*sr/SR, np.arange(len(v)), v)
        self._add(self.vox, v, at, g)

    def ecrire(self, chemin):
        """Mixage : la musique baisse doucement (fenetre 0,8 s) quand la voix parle ; limiteur doux."""
        parle = (np.abs(self.vox) > 0.01).astype(float)
        duck = np.convolve(parle, np.ones(int(0.8*SR))/(0.8*SR), 'same')
        mix = self.sfx + self.mus*(1 - 0.4*np.clip(duck*2, 0, 1)) + self.vox
        mix = np.clip(np.tanh(mix*1.1)/np.tanh(1.1)*0.89, -0.95, 0.95)
        sf.write(chemin, np.stack([mix, mix], 1).astype(np.float32), SR)
        return chemin


# ===================================================================== signature sonore (ajout du 01/12/2026)
THEME = (440.0, 523.3, 659.3, 622.3, 440.0)   # La - Do - Mi - Re# - La : petit motif de boite a musique, un peu faux

def _boite(f, d=1.2):
    k = np.arange(int(d*SR))/SR
    return (np.sin(2*np.pi*f*k) + 0.25*np.sin(2*np.pi*4*f*k) + 0.1*np.sin(2*np.pi*5.4*f*k))*np.exp(-k/0.45)

def leitmotiv(b, at, g=0.22, tempo=0.32):
    """Theme du Stagiaire : 5 notes de boite a musique (a placer au debut et/ou a la fin de chaque episode)."""
    for i, f in enumerate(THEME):
        b._add(b.mus, _boite(f, 1.6 if i == len(THEME) - 1 else 1.0), at + i*tempo, g)
    k = np.arange(int(2.0*SR))/SR
    b._add(b.mus, np.sin(2*np.pi*110*k)*np.exp(-k/0.9)*np.minimum(1, k/0.05), at + (len(THEME) - 1)*tempo, g*0.8)

def jingle_presque(b, t_presque, t_arret, g=0.5):
    """« Presque ! » : 3 tics lents et une note qui monte pendant que la roulette hesite sur la case sure,
    puis petit glissando descendant juste avant la bascule sur le SCP."""
    L = int(0.05*SR); k = np.arange(L)/SR
    click = (np.sin(2*np.pi*2300*k) + 0.5*np.sin(2*np.pi*1150*k))*np.exp(-k/0.006)
    d = t_arret - t_presque
    for i in range(3): b._add(b.sfx, click, t_presque + 0.1 + i*d*0.22, 0.4)
    L = int(d*0.7*SR); k = np.arange(L)/SR; f = 330*2**(k/(d*0.7)*0.6)
    b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*(k/(d*0.7))*0.25, t_presque, g)
    L = int(0.35*SR); k = np.arange(L)/SR; f = 880*2**(-k/0.35*1.2)
    b._add(b.sfx, np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k/0.2)*0.4, t_arret - 0.35, g)

def son_accroche(duree, chemin, d0=1.5):
    """Piste de l'accroche (boum + courte sirene) ; a mixer sous la piste de l'episode decalee de d0 :
    ffmpeg -i accroche.wav -i episode.wav -filter_complex "[1]adelay=1500:all=1[e];[0][e]amix=inputs=2:normalize=0" ..."""
    b = Bande(duree); b.boum(0.03, 1.0); b.sirene(0.05, d0 - 0.1); b.boum(d0 - 0.05, 0.8)
    return b.ecrire(chemin)

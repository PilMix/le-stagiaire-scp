"""Voix off du stagiaire, generee PAR BLOCS (voix constante d'une replique a l'autre) et verifiee par Whisper.

Pourquoi des blocs : generer chaque replique separement fait varier le timbre (impression de "plusieurs voix").
Un bloc = plusieurs repliques consecutives dites d'une traite ; on le decoupe ensuite aux pauses, une replique par morceau.

Entree JSON (repliques.json) :
  {"blocs": [["h1", "l1", "m1"], ["m2", "m3"]],          # optionnel : sinon blocs de ~5 repliques dans l'ordre
   "l1": {"texte": "...{SCP}...", "attendu": "...", "obligatoires": [...], "question": false}, ...}
  - "texte" peut etre une liste de variantes (essayees a tour de role d'une prise a l'autre).
  - « p1 » (« Ah non, presque ») et toute replique avec "calme": true : avec Qwen, ton decu (reference refs/qwen_xx_decu.wav)
    et une prise ou Whisper entend un « ! » est penalisee (elle sonnait enjouee). SCP_EMOTION ne sert qu'a Chatterbox.
Usage : SCP_LANGUE=fr|en [SCP_MOTEUR=qwen|chatterbox|pocket] [SCP_DEVICE=cpu|cuda] python3 voix.py repliques.json DOSSIER_SORTIE
Sortie : DOSSIER/<cle>.wav pour chaque replique + resume JSON (duree, ce que Whisper entend, fidelite).
"""
import sys, os, re, json, difflib, unicodedata, subprocess, tempfile, importlib.util

MODELES = os.environ.get("SCP_MODELES", "/home/claude/modeles")   # rempli par installer.sh
LANGUE = os.environ.get("SCP_LANGUE", "fr")       # fr (Le Stagiaire SCP), en (The SCP Intern), es (El Becario SCP)
# qwen (valide le 13/12/2026) ; chatterbox (ancienne voix, secours automatique) ; pocket (secours, plus rapide)
MOTEUR = os.environ.get("SCP_MOTEUR", "qwen")
QWEN_MODELE = f"{MODELES}/qwen3-tts/Qwen3-TTS-12Hz-1.7B-Base"
if MOTEUR == "qwen":
    # Qwen exige transformers 4.57 et Chatterbox 5.2 : installer_cloud.sh met Qwen et ses bibliotheques a part (SCP_QWEN_LIBS)
    QWEN_LIBS = os.environ.get("SCP_QWEN_LIBS", "/home/claude/qwen-libs")
    if os.path.isdir(QWEN_LIBS): sys.path.insert(0, QWEN_LIBS)
    if importlib.util.find_spec("qwen_tts") is None or not os.path.exists(f"{QWEN_MODELE}/model.safetensors"):
        if os.path.isdir(QWEN_LIBS): sys.path.remove(QWEN_LIBS)
        print("ATTENTION : Qwen3-TTS indisponible (bibliotheques ou modele absents) -> voix de SECOURS Chatterbox. "
              "Mettre alors le credit Chatterbox dans les legendes et prevenir l'utilisateur.", file=sys.stderr)
        MOTEUR = "chatterbox"
import numpy as np, soundfile as sf, pyworld as pw, sherpa_onnx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# voix validees : fr = CML-TTS 1770 (CC BY 4.0) ; en = voice-donations 30c5 (kyutai/tts-voices, CC0)
REF = os.environ.get("SCP_REF", f"{MODELES}/refs/" + {"fr": "voix_stagiaire.wav", "en": "voix_intern.wav", "es": "voix_becario.wav"}[LANGUE])
ASR = f"{MODELES}/whisper-small/"
SCP_ECRITURES = {"fr": ["SCP", "Esse-cé-pé", "SCP"] if MOTEUR == "pocket" else ["ès-cé-pé", "Ès-cé-pé", "ès-cé-pé"],
                 "en": ["SCP"] if MOTEUR == "pocket" else ["ess-see-pee", "Ess-see-pee", "ess-see-pee"],  # « S.C.P. » donnait « SSP » (remarque utilisateur 10/12/2026)
                 "es": ["ese-ce-pe", "Ese ce pe", "S.C.P."]}[LANGUE]  # ES : lettres epelees a l'espagnole (a valider a l'ecoute)  # FR : « ès-cé-pé » (« esse » donnait « S-SCP »)
SEUIL = float(os.environ.get("SCP_SEUIL", "0.88"))          # fidelite minimale d'une replique (0-1)
MAX_PRISES = 6        # prises par bloc
PRISES_MIN = int(os.environ.get("SCP_PRISES_MIN", "1"))   # on s arrete des qu une prise atteint le seuil (1 = plus rapide)
TAILLE_BLOC = 5       # repliques par bloc si "blocs" n'est pas donne

rec = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=ASR + "small-encoder.int8.onnx", decoder=ASR + "small-decoder.int8.onnx",
    tokens=ASR + "small-tokens.txt", language=LANGUE, task="transcribe", num_threads=2)

# ------------------------------------------------------------------ moteurs
class Pocket:
    def __init__(self):
        from pocket_tts_onnx import PocketTTSOnnx
        b = "french_24l" if LANGUE == "fr" else "english_2026-04"
        self.m = PocketTTSOnnx(models_dir=f"{MODELES}/pocket", language=b, tokenizer_path=f"{MODELES}/pocket/{b}/tokenizer.model",
                               device="cpu", temperature=0.7, lsd_steps=4)
        self.sr = self.m.sample_rate
    def dire(self, texte):
        return np.asarray(self.m.generate(text=texte, voice=REF, frames_after_eos=8)).squeeze()

class Chatterbox:
    """Chatterbox Multilingual (Resemble AI, MIT). Poids dans MODELES/chatterbox. exaggeration = intensite emotionnelle."""
    # reglages valides le 01/12/2026 : fr emotion 0.75 / cfg 0.3 (plus expressif) ; en emotion 0.5 / cfg 0.5
    def __init__(self, exaggeration=float(os.environ.get("SCP_EMOTION", {"fr": "0.75", "en": "0.5", "es": "0.6"}[LANGUE])),
                 cfg=float(os.environ.get("SCP_CFG", {"fr": "0.3", "en": "0.5", "es": "0.4"}[LANGUE]))):
        import torch
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        torch.set_num_threads(os.cpu_count() or 2)
        t3 = os.environ.get("SCP_T3")          # "v3" = Chatterbox Multilingual V3 (a valider a l'ecoute avant d'en faire le defaut)
        self.m = (ChatterboxMultilingualTTS.from_local(f"{MODELES}/chatterbox", os.environ.get("SCP_DEVICE", "cpu"), t3_model=t3) if t3
                  else ChatterboxMultilingualTTS.from_local(f"{MODELES}/chatterbox", os.environ.get("SCP_DEVICE", "cpu")))
        self.m.prepare_conditionals(REF, exaggeration=exaggeration)
        self.sr, self.ex, self.cfg = self.m.sr, exaggeration, cfg
    def dire(self, texte):
        import torch
        with torch.inference_mode():
            w = self.m.generate(texte, language_id=LANGUE, exaggeration=self.ex, cfg_weight=self.cfg, temperature=0.8)
        return w.squeeze().cpu().numpy()

class Turbo:
    """Chatterbox-Turbo (anglais seulement, MIT, 350M) : plus rapide sur CPU et balises [sigh] [laugh] [gasp]...
    dans le texte. Poids dans MODELES/chatterbox-turbo. Pas de reglage d'emotion (exaggeration ignore)."""
    def __init__(self):
        import torch
        from chatterbox.tts_turbo import ChatterboxTurboTTS
        torch.set_num_threads(os.cpu_count() or 2)
        self.m = ChatterboxTurboTTS.from_local(f"{MODELES}/chatterbox-turbo", "cpu")
        self.m.prepare_conditionals(REF)
        self.sr = self.m.sr
    def dire(self, texte):
        import torch
        with torch.inference_mode():
            w = self.m.generate(texte, temperature=0.8)
        return w.squeeze().cpu().numpy()

class Qwen:
    """Qwen3-TTS-12Hz-1.7B-Base (Alibaba Qwen, Apache 2.0), voix choisies par l'utilisateur le 13/12/2026 : FR = « E »,
    EN = « C », concues avec Qwen3-TTS VoiceDesign. Clonage de refs/qwen_xx.wav (+ sa transcription exacte .txt) ;
    refs/qwen_xx_decu.wav = la meme voix sur un ton decu (pour « Ah non, presque »). CPU (float32) ou GPU (SCP_DEVICE=cuda, bf16)."""
    def __init__(self):
        import torch
        from qwen_tts import Qwen3TTSModel
        gpu = os.environ.get("SCP_DEVICE", "cpu") == "cuda"
        if not gpu: torch.set_num_threads(os.cpu_count() or 2)
        self.m = Qwen3TTSModel.from_pretrained(QWEN_MODELE, device_map="cuda:0" if gpu else "cpu",
                                               dtype=torch.bfloat16 if gpu else torch.float32,
                                               **({"attn_implementation": "sdpa"} if gpu else {}))
        def prompt(w): return self.m.create_voice_clone_prompt(ref_audio=w, ref_text=open(w[:-4] + ".txt").read().strip())
        r = os.environ.get("SCP_REF_QWEN", f"{MODELES}/refs/qwen_{LANGUE}")
        self.p = prompt(r + ".wav")
        self.pd = prompt(r + "_decu.wav") if os.path.exists(r + "_decu.wav") else self.p
        self.lang = {"fr": "French", "en": "English", "es": "Spanish"}[LANGUE]
        self.sr = 24000
    def dire(self, texte, decu=False):
        import torch
        with torch.inference_mode():
            w, sr = self.m.generate_voice_clone(text=texte, language=self.lang, voice_clone_prompt=self.pd if decu else self.p)
        assert sr == self.sr, sr
        return np.asarray(w[0], dtype=np.float32)

moteur = (Qwen() if MOTEUR == "qwen" else Pocket() if MOTEUR == "pocket" else Turbo() if MOTEUR == "turbo"
          else Chatterbox())
SR = moteur.sr

# ------------------------------------------------------------------ outils
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'\bun\b', '1', s); s = re.sub(r'\bone\b', '1', s)
    for a in ('quatre-vingt-seize', 'quatre vingt seize', 'ninety-six', 'ninety six'): s = s.replace(a, '96')
    # graphies phonetiques que Whisper peut ecrire pour « SCP » (EN) et « Keter » (FR)
    s = re.sub(r'\bess[- ]?see[- ]?pee\b', 'scp', s); s = re.sub(r'\bk[e]t[e]?r+e?\b', 'keter', s)
    return re.sub(r'[^a-z0-9]', '', s)

def transcrire(a):
    st = rec.create_stream()
    try: st.set_option('max_tokens_per_second', '25')  # sinon fins de phrases coupees (has_option ment avec sherpa-onnx 2.x)
    except Exception: pass
    st.accept_waveform(SR, a.astype(np.float32)); rec.decode_stream(st)
    return st.result.text.strip()

def fidelite(hyp, spec):
    r = difflib.SequenceMatcher(None, norm(hyp), norm(spec["attendu"])).ratio()
    manquants = [m for m in spec.get("obligatoires", []) if norm(m) not in norm(hyp)]
    # « quel SCP » : la voix Qwen FR avale parfois le « quel » (Whisper entend « qu'à l'SCP ») -> prise refaite
    if LANGUE == "fr" and re.search(r"\bquel\s+SCP", spec["attendu"], re.I) and not re.search(r"\bquel", hyp, re.I):
        manquants.append("quel")
    return r - 0.2*len(manquants)

def trim(a, thr=0.02, pad=0.06):
    idx = np.where(np.abs(a) > thr*np.abs(a).max())[0]
    return a[max(0, idx[0] - int(pad*SR)): idx[-1] + int(pad*SR)]

def montee_finale(a):
    f0, _ = pw.harvest(a.astype(np.float64), SR, frame_period=10)
    v = np.where(f0 > 0)[0]
    if len(v) < 20: return 0.0
    return float(np.log2(np.median(f0[v[-15:]]) / np.median(f0[v])) * 12)

def energie(a, fr):
    n = len(a)//fr
    return np.array([np.sqrt(np.mean(a[i*fr:(i+1)*fr]**2)) for i in range(n)])

def pauses(a, mini=0.08):
    """Milieux des silences d'au moins `mini` s (en echantillons), avec leur duree."""
    fr = int(0.01*SR); e = energie(a, fr); seuil = 0.03*e.max(); out, debut = [], None
    for i, x in enumerate(e):
        if x < seuil and debut is None: debut = i
        if x >= seuil and debut is not None:
            if (i - debut)*0.01 >= mini: out.append(((debut + i)//2*fr, i - debut))
            debut = None
    return out

def decouper(a, specs_n):
    """Decoupe le bloc en autant de morceaux que de repliques, en choisissant les points de coupe (parmi les pauses)
    qui maximisent la fidelite de la PIRE replique, d'apres Whisper. Renvoie [(morceau, entendu, fidelite)] ou None."""
    n = len(specs_n)
    if n == 1:
        m = trim(a); h = transcrire(m); return [(m, h, fidelite(h, specs_n[0]))]
    p = pauses(a)
    if len(p) < n - 1: return None
    p = sorted(sorted(p, key=lambda x: -x[1])[:n + 2])            # les plus longues, remises dans l'ordre
    bornes = [0] + [x[0] for x in p] + [len(a)]
    cache = {}
    def eval_(i, j, k):                                              # morceau bornes[i]..bornes[j] pour la replique k
        if (i, j, k) not in cache:
            m = trim(a[bornes[i]:bornes[j]]); h = transcrire(m) if len(m) > 0.2*SR else ""
            cache[(i, j, k)] = (m, h, fidelite(h, specs_n[k]))
        return cache[(i, j, k)]
    from functools import lru_cache
    @lru_cache(None)
    def meilleur(i, k):                                              # repliques k.. a partir de la borne i
        if k == n - 1: r = eval_(i, len(bornes) - 1, k); return (r[2], [(i, len(bornes) - 1)])
        best = (-9, None)
        for j in range(i + 1, len(bornes) - (n - 1 - k)):
            r = eval_(i, j, k); suite = meilleur(j, k + 1)
            s_ = min(r[2], suite[0])
            if s_ > best[0]: best = (s_, [(i, j)] + suite[1])
        return best
    sc, chemin = meilleur(0, 0)
    return [eval_(i, j, k) for k, (i, j) in enumerate(chemin)]

def resserrer(a, pause_max=0.28, vitesse=1.0):
    """Raccourcit les silences trop longs ; vitesse > 1 accelere sans changer la hauteur (ffmpeg atempo)."""
    fr = int(0.02*SR); e = energie(a, fr); parle = e > 0.02*e.max(); out, s = [], 0
    for i in range(len(e)):
        s = 0 if parle[i] else s + 1
        if s*0.02 <= pause_max: out.append(a[i*fr:(i+1)*fr])
    a = np.concatenate(out)
    if vitesse != 1:
        d = tempfile.mkdtemp(); i, o = os.path.join(d, 'i.wav'), os.path.join(d, 'o.wav'); sf.write(i, a, SR)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', i, '-filter:a', f'atempo={vitesse}', o], check=True)
        a, _ = sf.read(o)
    return a

def couper_amorce(a):
    """Coupe le mot jetable du debut ("Bon.") : tout ce qui precede le premier silence >= 0,1 s dans la 1re seconde."""
    fr = int(0.01*SR); e = energie(a[:int(1.2*SR)], fr); seuil = 0.03*np.abs(a).max(); run = 0
    for i in range(10, len(e)):
        run = run + 1 if e[i] < seuil else 0
        if run >= 10:
            j = i
            while j < len(e) and e[j] < seuil: j += 1
            return a[max(0, j*fr - int(0.03*SR)):]
    return a

VITESSE = float(os.environ.get("SCP_VITESSE", "1.1" if MOTEUR == "pocket" else "1.0"))

# ------------------------------------------------------------------ un bloc
# Prononciations imposees par l'utilisateur (10/12/2026) : FR « Keter » se dit « kétère » (pas « kété ») ;
# EN « SCP » epele lettre par lettre. S'applique aussi aux « SCP » ecrits en clair dans les textes.
def prononcer(t, p=0):
    t = t.replace("{SCP}", SCP_ECRITURES[p % len(SCP_ECRITURES)])
    if MOTEUR != "pocket": t = re.sub(r"\bS\.C\.P\b\.?|\bSCP\b", SCP_ECRITURES[p % len(SCP_ECRITURES)], t)
    if LANGUE == "fr": t = re.sub(r"\b[Kk][ée]ter\b", "Kétère", t)
    return t

def bloc(cles, specs):
    """Genere les repliques `cles` d'une traite, plusieurs prises ; garde la prise dont la PIRE replique est la meilleure."""
    meilleur, score_max = None, -9
    for p in range(MAX_PRISES):
        textes = []
        for k in cles:
            v = specs[k]["texte"]; v = v if isinstance(v, list) else [v]
            textes.append(prononcer(v[p % len(v)], p))
        amorce = {"fr": "Bon. ", "en": "Okay. ", "es": "Bueno. "}[LANGUE]
        decu = MOTEUR == "qwen" and all(specs[k].get("calme", k == "p1") for k in cles)
        a = couper_amorce(trim(moteur.dire(amorce + " ".join(textes), decu=True) if decu
                               else moteur.dire(amorce + " ".join(textes))))
        decoupe = decouper(a, [specs[k] for k in cles])
        if decoupe is None:
            print(f"  bloc {cles[0]}… prise {p+1} : pauses introuvables", file=sys.stderr); continue
        res = []
        for k, (m, h, r) in zip(cles, decoupe):
            if decu and "!" in h: r -= 0.3        # Whisper entend un « ! » : la prise sonne enjouee, pas decue
            m = resserrer(m, vitesse=VITESSE); m = m/np.abs(m).max()*0.9
            res.append((k, m, h, r))
        pire = min(r[3] for r in res)
        bonus = sum(0.01*montee_finale(r[1]) for r in res if specs[r[0]].get("question"))
        print(f"  bloc {cles[0]}… prise {p+1} : pire {pire:.2f} | " + " / ".join(f"{r[0]}:{r[3]:.2f} « {r[2]} »" for r in res), file=sys.stderr)
        if pire + bonus > score_max: meilleur, score_max = res, pire + bonus
        if pire >= SEUIL and p >= PRISES_MIN - 1: break
    return meilleur

if __name__ == "__main__":
    specs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    cles = [k for k in specs if k != "blocs"]
    blocs = specs.get("blocs") or [cles[i:i+TAILLE_BLOC] for i in range(0, len(cles), TAILLE_BLOC)]
    resume = {}
    for b in blocs:
        for k, m, hyp, r in bloc(b, specs) or []:
            sf.write(f"{out}/{k}.wav", m, SR)
            resume[k] = {"duree": round(len(m)/SR, 3), "entendu": hyp, "fidelite": round(r, 2)}
    print(json.dumps(resume, ensure_ascii=False, indent=1))

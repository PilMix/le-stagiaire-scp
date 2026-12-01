"""Exemple complet (essai valide le 30/11/2026, 18 s) : Jour 1, SCP-096.
Un vrai episode suit la meme forme mais dure >= 61 s (voir la skill : structure d'un episode).

Etapes : 1) repliques.json -> python3 voix.py repliques.json DOSSIER (prises verifiees par Whisper)
         2) caler les instants (TL) sur les durees des voix
         3) python3 exemple_jour1_scp096.py controle  (planche de controle, a regarder)
         4) python3 exemple_jour1_scp096.py video     (MP4 final avec le son)
"""
import sys, os, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scp_lib import *
from scp_son import Bande
from scp import scp096

VOIX = sys.argv[2] if len(sys.argv) > 2 else "/home/claude"   # dossier des l1.wav ... l4.wav
OUT = "/home/claude/sortie"; os.makedirs(OUT, exist_ok=True)
JOUR, DUREE = 1, 18.0
LANGUE = os.environ.get("SCP_LANGUE", "fr"); choisir_langue(LANGUE)
TX = {"fr": dict(surnom="LE TIMIDE", regle="NE JAMAIS REGARDER SON VISAGE.", photo=("SCP-096", "(ne pas", "regarder)"),
                 s1=["JOUR 1,", "LA ROULETTE", "CHOISIT MON", "PREMIER SCP."],
                 s3=["CLASSE EUCLIDE.", "POUR SURVIVRE :", "NE JAMAIS", "REGARDER", "SON VISAGE."],
                 s4=["EST-CE QUE", "ÇA COMPTE…", "EN PHOTO ?"], hl={"SCP.", "EUCLIDE.", "VISAGE.", "JAMAIS", "PHOTO", "?"}),
      "en": dict(surnom="THE SHY GUY", regle="NEVER LOOK AT ITS FACE.", photo=("SCP-096", "(do not", "look)"),
                 s1=["DAY 1.", "THE ROULETTE", "PICKS MY", "FIRST SCP."],
                 s3=["CLASS: EUCLID.", "TO SURVIVE…", "NEVER, EVER", "LOOK AT", "ITS FACE."],
                 s4=["UH… DOES IT", "COUNT IF IT'S", "A PHOTO?"], hl={"SCP.", "EUCLID.", "FACE.", "NEVER,", "PHOTO?"})}[LANGUE]

# instants (secondes) : voix l1 0.3 | arret roulette 4.6 | l2 4.9 | fiche 7.4 | l3 7.9 | stagiaire 12.4 | l4 13.2 | alarme 16.2 | fin 17.0
TL = dict(arret=4.6, fiche=7.4, surnom=7.6, classe=7.9, regle=9.4, tampon=11.2, stagiaire=12.4, l4=13.2, alarme=16.2, noir=17.0)

roulette = Roulette("SCP-096", TX["surnom"], "EUCLIDE", lambda c, cx, fy: scp096.dessiner(c, cx, fy, 0.92), JOUR, t_arret=TL['arret'])
fiche = Fiche("SCP-096", TX["surnom"], "EUCLIDE", TX["regle"],
              lambda c, cx, fy, s: scp096.dessiner(c, cx, fy, s), TL['fiche'], TL['surnom'], TL['classe'], TL['regle'], TL['tampon'])
st = SousTitres(surligner=TX["hl"])
st.ajouter(f"{VOIX}/l1.wav", 0.3, TX["s1"], 1640)
st.ajouter(f"{VOIX}/l3.wav", TL['classe'], TX["s3"], 1660)
st.ajouter(f"{VOIX}/l4.wav", TL['l4'], TX["s4"], 1780)
GLITCHS = [(TL['arret'], TL['arret'] + 0.25, 1.0), (TL['stagiaire'] - 0.05, TL['stagiaire'] + 0.12, 1.0),
           (TL['alarme'], TL['alarme'] + 0.3, 0.7), (TL['noir'] - 0.05, TL['noir'] + 0.2, 1.0)]

def dessin(c, t):
    if t < TL['stagiaire']:
        roulette.dessiner(c, t, titre=t < TL['fiche'], revelation=t < TL['fiche'])
        if t >= TL['fiche']:
            c.set_source_rgba(0, 0, 0, 0.6*eout(seg(t, TL['fiche'], TL['fiche'] + 0.4))); c.paint()
            hud(c, t, JOUR); fiche.dessiner(c, t)
    elif t < TL['noir']:
        alarme = t >= TL['alarme']
        couloir(c, t, alarme=alarme, gresille=alarme and t < TL['noir'] - 0.2)
        doigts_porte(c, t, TL['alarme'] + 0.25)
        stagiaire(c, t, regard=(0.6, 0.25) if t < TL['l4'] else (0, 0), inclinaison=0.12 if t < TL['l4'] else 0,
                  expression='panique' if alarme else ('inquiet' if t >= TL['l4'] else 'neutre'),
                  tremble=alarme, sueur=TL['l4'] + 0.3, clignements=(TL['stagiaire'] + 0.5, TL['l4'] + 1.2),
                  objet='photo', objet_texte=TX["photo"], gobelet_tombe=TL['alarme'] + 0.05)
        hud(c, t, JOUR)
    else:
        ecran_fin(c, t, TL['noir'] + 0.25, JOUR + 1)
    st.dessiner(c, t)

def son(chemin):
    b = Bande(DUREE)
    b.tics(roulette.instants_tics()); b.boum(TL['arret']); b.tampon(TL['tampon'] + 0.03)
    b.sirene(TL['alarme'], 0.8); b.carillon(TL['noir'] + 0.25)
    b.musique(fin=TL['alarme'])
    for nom, at in (("l1", 0.3), ("l2", 4.9), ("l3", TL['classe']), ("l4", TL['l4'])): b.voix(f"{VOIX}/{nom}.wav", at)
    return b.ecrire(chemin)

if __name__ == "__main__":
    if sys.argv[1] == "controle":
        print(images_controle(dessin, [2.0, 5.5, 10.5, 14.5, 16.6, 17.5], f"{OUT}/planche.png", GLITCHS))
    else:
        rendre_video(dessin, DUREE, f"{OUT}/muette.mp4", GLITCHS); son(f"{OUT}/son.wav")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{OUT}/muette.mp4", '-i', f"{OUT}/son.wav", '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', f"{OUT}/jour01-scp096-{LANGUE}.mp4"], check=True)
        print(f"{OUT}/jour01-scp096-{LANGUE}.mp4")

"""Demo des assets signature (FR, ~20 s) : roulette « presque ! » -> camera de surveillance -> schema de confinement
-> couloir 3D + jauge de survie -> breche de confinement -> carnet du stagiaire."""
import sys, os, json, subprocess, math
sys.path.insert(0, '/home/claude/outils')
from assets import *
from scp_son import Bande, leitmotiv, jingle_presque, son_accroche
from scp import scp096
choisir_langue('fr')
V = "/home/claude/demo/voix"; OUT = "/home/claude/demo"
D = {k: v["duree"] for k, v in json.load(open(f"{OUT}/voix_resume.json")).items()}
D.update({k: v["duree"] for k, v in json.load(open(f"{OUT}/voix2_resume.json")).items()})
V2 = "/home/claude/demo/voix2"

T0_L1 = 0.3
PRESQUE = T0_L1 + D["l1"] + 0.15          # la roulette arrive sur la case cafe juste apres la phrase
T_P1 = PRESQUE + 0.35                   # « Ah... presque ! » pendant l'hesitation
ARRET = max(PRESQUE + 1.5, T_P1 + D["p1"] + 0.25)
T_CCTV = ARRET + 1.0; T_M1 = T_CCTV + 0.2
T_SCHEMA = T_M1 + D["m1"] + 0.2; T_M2 = T_SCHEMA + 0.3
T_COUL = T_M2 + D["m2"] + 0.3; T_M3 = T_COUL + 0.2
T_BRECHE = T_M3 + D["m3"] + 0.4
T_FIN = T_BRECHE + 1.6; T_F1 = T_FIN + 0.5
DUREE = T_F1 + D["f1"] + 1.6

roulette = RoulettePresque("SCP-096", "LE TIMIDE", "EUCLIDE", lambda c, x, y: scp096.dessiner(c, x, y, 0.92), 1,
                           t_arret=ARRET, t_presque=PRESQUE)
st = SousTitres(surligner={"SCP…", "PRESQUE", "CAMÉRA", "VISAGE.", "SURVIE", "JAMAIS"})
st.ajouter(f"{V2}/l1.wav", T0_L1, ["JOUR 1.", "LA ROULETTE", "CHOISIT MON SCP…"], 1640)
st.ajouter(f"{V2}/p1.wav", T_P1, ["AH… PRESQUE !"], 1640)
st.ajouter(f"{V2}/f1.wav", T_F1, ["JOUR 1, TERMINÉ.", "DONNE TON SCP", "EN COMMENTAIRE !"], 1640)
st.ajouter(f"{V}/m1.wav", T_M1, ["MA MISSION :", "VÉRIFIER", "SA CELLULE.", "PAS DE CAMÉRA", "À L'INTÉRIEUR."], 1700)
st.ajouter(f"{V}/m2.wav", T_M2, ["UN CUBE", "D'ACIER", "DE CINQ MÈTRES…", "UNE SEULE", "RÈGLE :", "NE JAMAIS", "VOIR SON VISAGE."], 1650)
st.ajouter(f"{V}/m3.wav", T_M3, ["J'AVANCE…", "ET MA CHANCE", "DE SURVIE", "BAISSE", "À CHAQUE PAS."], 1720)
GLITCHS = [(ARRET, ARRET + 0.25, 1.0), (T_CCTV - 0.05, T_CCTV + 0.1, 0.8), (T_SCHEMA - 0.05, T_SCHEMA + 0.1, 0.6),
           (T_BRECHE, T_BRECHE + 0.3, 1.0)]

def scene_cctv(c, t):
    couloir_3d(c, t, avance=(t - T_CCTV)*1.2 + 2.0)
    stagiaire_pied(c, t, 540, 1560, 0.5, 'marche', 'face', 'inquiet', objet='presse')

def dessin(c, t):
    if t < T_CCTV:
        roulette.dessiner(c, t)
    elif t < T_SCHEMA:
        cctv(c, t, scene_cctv, cam="CAM-07", lieu="AILE 096")
    elif t < T_COUL:
        schema(c, t, T_SCHEMA + 0.1, "COMMENT ON LE CONFINE", [
            ('rect', (120, 80, 760, 760), ("Cube d'acier 5 × 5 × 5 m", 120, 80)),
            ('rect', (400, 330, 200, 300), None),
            ('cercle', (500, 260, 46), ("Aucune caméra", 500, 260)),
            ('ligne', (60, 900, 940, 900), ("Contrôle des fissures : 1×/semaine", 940, 900))],
            "SCP-096 · CC BY-SA 3.0")
    elif t < T_BRECHE:
        u = seg(t, T_COUL, T_BRECHE); f = flicker(t, 0.08 + 0.3*u, 0.3)
        couloir_3d(c, t, avance=(t - T_COUL)*1.6, f=f)
        stagiaire_pied(c, t, 430, 1720, 0.85, 'marche', 'profil', 'inquiet', objet='lampe', sueur=u > 0.4, vitesse=0.8)
        jauge_survie(c, t, 64 - 50*eout(u))
    elif t < T_FIN:
        ecran_breche(c, t, T_BRECHE, "SCP-096")
    else:
        ecran_fin(c, t, T_FIN + 0.1, 2)
    if T_COUL <= t < T_BRECHE: hud(c, t, 1, "02:47")
    st.dessiner(c, t)

def son(chemin):
    b = Bande(DUREE)
    b.tics([x for x in roulette.instants_tics() if x < PRESQUE]); jingle_presque(b, PRESQUE, ARRET); b.boum(ARRET)
    b.musique(debut=ARRET, fin=T_BRECHE)
    for nom, at in (("m1", T_M1), ("m2", T_M2), ("m3", T_M3)): b.voix(f"{V}/{nom}.wav", at)
    for nom, at in (("l1", T0_L1), ("p1", T_P1), ("f1", T_F1)): b.voix(f"{V2}/{nom}.wav", at)
    b.tampon(T_SCHEMA + 0.1, 0.5); b.sirene(T_BRECHE, 1.4); b.boum(T_BRECHE, 0.7)
    b.battement(T_COUL + 1.0, n=int((T_BRECHE - T_COUL - 1.0)/0.55), g=0.5)
    leitmotiv(b, T_FIN + 0.2)
    return b.ecrire(chemin)

D0 = 1.5
DESSIN, TOTAL = avec_accroche(dessin, T_BRECHE - 0.12, DUREE, TEXTES_ACCROCHE[LANGUE], D0)
GLITCHS2 = [(0.0, 0.12, 1.0), (D0 - 0.05, D0 + 0.15, 1.0)] + [(a + D0, b + D0, f) for a, b, f in GLITCHS]

if __name__ == "__main__":
    if sys.argv[1] == "controle":
        print(images_controle(DESSIN, [0.3, 1.2, D0 + 3.6, D0 + T_COUL + 1.5, TOTAL - 0.5, TOTAL - 0.1], f"{OUT}/planche.png", GLITCHS2))
    else:
        rendre_video(DESSIN, TOTAL, f"{OUT}/muette.mp4", GLITCHS2); son(f"{OUT}/son_ep.wav"); son_accroche(TOTAL, f"{OUT}/son_acc.wav", D0)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{OUT}/son_acc.wav", '-i', f"{OUT}/son_ep.wav", '-filter_complex',
                        f"[1]adelay={int(D0*1000)}:all=1[e];[0][e]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]", '-map', '[a]', f"{OUT}/son.wav"], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{OUT}/muette.mp4", '-i', f"{OUT}/son.wav", '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', f"{OUT}/demo_assets_fr.mp4"], check=True)
        print(f"{OUT}/demo_assets_fr.mp4", round(TOTAL, 1))

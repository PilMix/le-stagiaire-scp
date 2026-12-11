# Format DUEL : maquettes (pas en production)

Roue bleue PROTECTEUR contre roue rouge CAUCHEMAR, tirées dans un même pool de 30 SCP qui font peur.
Chacun peut protéger ou attaquer. Rien ici n'est branché sur le pipeline quotidien.

- `casting_duel_30_v3.png` : casting validé (SCP-001 remplace SCP-002).
- `planche_pilote_duel1.jpg` : plans de la maquette du pilote DUEL #1 (173 protège contre 096).
- `pilote.py` : maquette muette de 33 s (intro, début du récit, extrait de l'acte 3, outro).
- `cast.py`, `cast2.py`, `cast3.py` : dessins originaux des SCP du casting, d'après les articles écrits (CC BY-SA 3.0).
- `duel.py`, `cine.py`, `p6_cine.py` : roues, cartes, face-à-face et rendu « cinéma ».
- `planche_cast3.py` : planche du casting.

Lancer depuis ce dossier :

    FONTCONFIG_FILE=$PWD/fonts.conf PYTHONDONTWRITEBYTECODE=1 python3 pilote.py sortie.webm
    FONTCONFIG_FILE=$PWD/fonts.conf PYTHONDONTWRITEBYTECODE=1 python3 pilote.py planche.jpg planche

Prochaine étape : écrire le script complet de 1:30 du pilote (actes 1 à 3), puis la voix et le son.

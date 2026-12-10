# Le Stagiaire SCP / The SCP Intern — dépôt de production (privé)

Ce dépôt est la **source de vérité** du projet. La méthode complète (charte, voix, structure d'épisode, légendes,
publication) est dans la skill **stagiaire-scp-charte** : la lire avant toute action.

## Contenu
- `etat/suivi.csv` — `jour;scp;langue;fichier;tiktok;instagram;youtube;duree` (une ligne par langue : fr, en).
- `etat/demandes.csv` — `date;plateforme;scp;nb;exemple` (SCP demandés en commentaire, 6 plateformes).
- `etat/stats.csv` — `date;jour;scp;langue;plateforme;vues;likes;commentaires;partages;duree_moy;pct_complet;pct_garde`
  (un relevé par vidéo et par plateforme, fait par le passage de 21h ; colonnes expliquées dans `LOCAL.md`).
- `etat/lecons.md` — ce qu'on a appris des chiffres (ce qui marche, ce qui ne marche pas, test en cours).
- Branche **`videos`** (pas `main`) — épisodes produits mais pas encore programmés partout : `jourNN-scpXXX-fr.mp4/.txt`,
  `-en.mp4/.txt`, MP4 < 24 Mo (`outils/compresser.sh`). Gérée **uniquement** par `outils/videos_depot.sh`
  (`liste`, `recuperer DOSSIER`, `envoyer FICHIERS`, `retirer NOMS`) : un seul commit réécrit, le dépôt ne grossit pas.
  Retirer une vidéo dès qu'elle est programmée sur les 3 plateformes. Ne jamais mettre de MP4 sur `main`.
- `outils/` — scripts (scp_lib, assets, scp_son, voix, sifflantes, episodes/, scp/, demo.py = modèle d'épisode).
- `modeles/` — Chatterbox découpé en morceaux de 60 Mo + voix de référence. `polices/` — polices des vidéos.
- `installer_cloud.sh` — installe tout depuis ce dépôt (`bash installer_cloud.sh`), sans le PC.

## Publication locale
Sur le PC de l'utilisateur (Claude Code), suivre **`LOCAL.md`** : Playwright MCP, un profil par langue, import direct des vidéos.

## Règles
- Uniquement des outils gratuits. Ne jamais saisir de mot de passe ni résoudre de CAPTCHA.
- **Un seul écrivain à la fois** : toujours `git pull --rebase` juste avant de modifier `etat/*.csv`,
  ne changer que les lignes/colonnes concernées, committer et pousser aussitôt (`git -c push.negotiate=true push`).
  En cas de rejet : pull --rebase et recommencer, jamais `--force` sur `main`.
- Fichiers > 95 Mo interdits (limite GitHub 100 Mo).
- Les calculs longs se font au premier plan, dans le même tour.

## Prononciation (remarques de l'utilisateur, 10/12/2026 — priment sur la skill)
- FR : « Keter » se dit **« kétère »** (jamais « kété »). EN : « SCP » se dit lettre par lettre **« ess-see-pee »** (jamais « SSP »).
- C'est géré par `outils/voix.py` (`prononcer()`) : écrire « Keter » / « Kéter » et `{SCP}` normalement dans les répliques,
  ne pas mettre de graphie phonétique à la main. Les sous-titres à l'écran gardent « KETER » et « SCP ».

## Durée et amélioration continue (décisions de l'utilisateur, 05/12/2026 — priment sur la skill)
- **Toute vidéo dure au moins 61 s, FR comme EN, sans exception** (monétisation TikTok > 1 min). Le « test de durée »
  de la skill (jours pairs 45–50 s) est **arrêté** ; cible 65–75 s. Vérifier avec `ffprobe` avant de déposer.
- **Avant d'écrire un épisode, lire `etat/lecons.md`** puis `etat/stats.csv`, et appliquer les leçons.
- **Chaque lundi, avant de produire** : mettre à jour `etat/lecons.md` à partir de `stats.csv` (vues, et surtout rétention :
  `pct_garde`, `pct_complet`, `duree_moy`) et des scripts `outils/episodes/` (accroche, SCP, décors, structure, durée).
  Comparer les vidéos entre elles, ne garder que des conclusions appuyées par des chiffres (citer les jours), marquer
  « à confirmer » tant qu'il y a moins de 3 vidéos par cas, ne jamais inventer un chiffre absent. Commit + push,
  puis envoyer le bilan de 5 lignes à l'utilisateur.

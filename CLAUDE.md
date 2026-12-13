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
- `modeles/` — Chatterbox découpé en morceaux de 60 Mo (voix de secours) + voix de référence (`refs/qwen_*` = voix actuelles).
  Le modèle Qwen3-TTS est téléchargé depuis Hugging Face par `installer_cloud.sh`. `polices/` — polices des vidéos.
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

## Voix (décision de l'utilisateur, 13/12/2026 — prime sur la skill)
- **Qwen3-TTS** (Alibaba Qwen, Apache 2.0) remplace Chatterbox : FR = voix « E », EN = voix « C », choisies à l'écoute par
  l'utilisateur (références `modeles/refs/qwen_fr.wav` / `qwen_en.wav`, conçues avec Qwen3-TTS VoiceDesign). C'est le moteur
  par défaut de `outils/voix.py` : même usage qu'avant (`SCP_LANGUE=fr|en python3 voix.py repliques.json DOSSIER`), sur CPU.
- « Ah non, presque » (`p1`) : `voix.py` prend tout seul le ton déçu (référence `qwen_xx_decu.wav`) et refait les prises où
  Whisper entend un « ! » (l'utilisateur les trouvait enjouées). `SCP_EMOTION` ne sert plus (Chatterbox seulement).
  Dans `f1`, `voix.py` exige aussi qu'on entende « quel » dans « quel SCP » (la voix FR l'avale parfois).
- Crédit dans les légendes (remplace la phrase « Voix : Chatterbox… » de la skill) :
  FR « Voix : Qwen3-TTS (Alibaba Qwen, Apache 2.0). » — EN « Voice: Qwen3-TTS (Alibaba Qwen, Apache 2.0). »
- **Secours** : si `voix.py` affiche « voix de SECOURS Chatterbox » (Qwen pas installé), l'épisode garde l'ancienne voix :
  mettre alors l'ancien crédit Chatterbox et le signaler à l'utilisateur dans le message de fin.

## Durée et amélioration continue (décisions de l'utilisateur, 05/12/2026 — priment sur la skill)
- **Toute vidéo dure au moins 61 s, FR comme EN, sans exception** (monétisation TikTok > 1 min). Le « test de durée »
  de la skill (jours pairs 45–50 s) est **arrêté** ; cible 65–75 s. Vérifier avec `ffprobe` avant de déposer.
- **Avant d'écrire un épisode, lire `etat/lecons.md`** puis `etat/stats.csv`, et appliquer les leçons.
- **Chaque lundi, avant de produire** : mettre à jour `etat/lecons.md` à partir de `stats.csv` (vues, et surtout rétention :
  `pct_garde`, `pct_complet`, `duree_moy`) et des scripts `outils/episodes/` (accroche, SCP, décors, structure, durée).
  Comparer les vidéos entre elles, ne garder que des conclusions appuyées par des chiffres (citer les jours), marquer
  « à confirmer » tant qu'il y a moins de 3 vidéos par cas, ne jamais inventer un chiffre absent. Commit + push,
  puis envoyer le bilan de 5 lignes à l'utilisateur.

## Style v2 des épisodes (décision de l'utilisateur, 11/12/2026 — prime sur la skill et sur `demo.py`)
À appliquer à **tout nouvel épisode** à partir du 11/12/2026 (les anciens scripts ne changent pas). Les voix sont celles de la
section « Voix » ci-dessous ; la durée reste **≥ 61 s** (cible 65–75 s).
Les épisodes gardent **voix, musique et bruitages** comme avant (les aperçus du 11/12 étaient muets uniquement parce que
le PC n'avait pas les outils son : ce n'est pas une règle).
Tout est dans `outils/style_v2.py` (lire sa docstring), `outils/stagiaire_v2.py` et `outils/scp/v2.py` :
`from style_v2 import *` après `assets` / `commun`, `import stagiaire_v2 as S2`, `from scp import v2 as SV2`.
- **Roulette** : `RouletteV2` à la place de `RoulettePresque` (mêmes paramètres + `ligne=` phrase d'accroche 2 temps sous le titre,
  ex. « UN SCP S'EST ÉCHAPPÉ. » puis « VOYONS LEQUEL… »). Bande d'origine, 3 cellules visibles, vrais SCP dessinés, case sûre =
  petit café sans texte, « PRESQUE… » sous le titre, révélation (numéro + surnom) **en haut**, avant ~4,5 s.
  **Profondeur** (validée par l'utilisateur) : la case visée passe devant (taille normale, ombre portée, coins lumineux jaunes,
  verts sur le café, rouges à la révélation), les voisines reculent (−14 % par case) et s'assombrissent. **Roulette sans fin** :
  la bande continue à droite après le SCP tiré. Les deux sont déjà dans `RouletteV2` : ne pas les retirer.
- **Sous-titres** : `SousTitresV2` à la place de `SousTitres` (même `ajouter` / `sous_titres_auto`) : une ligne de 1 à 3 mots
  à y = 1420, mot-clé en **rouge** (un seul par morceau). `sous_titre(c, "TEXTE", ("MOT",))` pour un texte sans voix.
- **Stagiaire** : uniquement `S2.dessiner(c, x, y_pieds, echelle, pose, expr, regard, t, rim=, sueur=, tremble=, lampe=)`
  (poses : neutre, terreur, recule, court, cache, chut, mains_tete, pointe, fige, regarde, soulage ; expressions : neutre, peur,
  terreur, nerveux, soulage, choc — la peur ajoute la teinte violette et la sueur sur les tempes). Visage jamais sous le
  sous-titre : pieds à y ≤ 1640 à l'échelle 1, ou gros plan (échelle ≥ 1,3, pieds ≥ 2000). Ne plus utiliser `stagiaire()` ni
  `stagiaire_pied()` (ancien style).
- **SCP** : 096, 173, 106 → `SV2.scp096 / scp173 / scp106`. Nouveau SCP : le dessiner dans ce style, avec `SV2._passes(c, f, s,
  rim, mat, fy)` pour le volume (`mat` = 'peau', 'beton' ou 'goudron'). Montrer peu : silhouette, jambes, doigts, ombre.
- **Structure du récit après la révélation** (2ᵉ personne, phrases de 2 à 6 mots, détails concrets, UNE seule règle,
  une image nouvelle toutes les 2–3 s) :
  1. `coupure_noir` franche juste après la révélation (« TU TE RÉVEILLES. » / « YOU WAKE UP. ») ;
  2. faux calme + `hud_jeu("JOUR N")` (indicateurs façon jeu : lieu, étape « 3/5 », minuteur rouge) ;
  3. vue subjective `vue_lampe` (ta main, ta lampe) + un son entendu ;
  4. la règle écrite **dans le décor** : `affiche_regle(c, x, y, [l1, l2_rouge, l3])` ;
  5. `compte_rebours` dit à voix haute (« TROIS… ») ;
  6. le pic : `contre_jour` (SCP en silhouette, alarme) + `jauge_v2` ;
  7. fin en suspens : `porte_suspens` qui s'ouvre sur du noir, puis `choix(c, "A", "B")` « ET TOI ? » ; la même question
     est reprise dans la légende du post et le commentaire épinglé.
- Zones cachées par TikTok : rien d'important à y < 130, y > 1500, ni à x > 950 entre y 700 et 1500.
- Référence d'inspiration : TikTok @sana.animations, **structure et rythme seulement** — ne jamais reprendre ses dessins,
  ses personnages, sa case « dream » ni ses décors.

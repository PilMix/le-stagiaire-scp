# Publication automatique en local (Claude Code sur le PC de Valentin)

À lire par la session Claude Code locale. Objectif : publier les vidéos sur les **6 comptes** (FR, EN × TikTok,
Instagram, YouTube) **sans que l'utilisateur choisisse les fichiers**, avec des outils gratuits uniquement.

## Comptes et profils de navigateur
Un profil de navigateur **par langue**, piloté par Playwright MCP (gratuit, Microsoft). Chaque profil garde ses connexions.

| Langue | Comptes | Profil | Serveur MCP | Heure (Paris) |
|---|---|---|---|---|
| fr | TikTok @le.stagiaire.scp · Instagram @le.stagiaire.scp0 · YouTube « Le Stagiaire SCP » | `~/.scp-profils/fr` | `playwright-fr` | 18h30 |
| en | @the.scp.intern (TikTok, Instagram, YouTube « The SCP Intern ») | `~/.scp-profils/en` | `playwright-en` | 00h30 |

## Installation (une fois, avec l'utilisateur présent)
1. Vérifier `node -v` (≥ 18) et `git`. Cloner ce dépôt dans `~/le-stagiaire-scp` (authentification GitHub faite par l'utilisateur, ex. `gh auth login`).
2. Ajouter les 2 serveurs MCP (vérifier la syntaxe exacte avec `claude mcp add --help` et `npx @playwright/mcp@latest --help`) :
   `claude mcp add playwright-fr -- npx @playwright/mcp@latest --browser chrome --user-data-dir ~/.scp-profils/fr`
   (idem `en`). Fenêtre visible (pas headless) : moins de blocages anti-robot.
3. **Connexion des comptes** : ouvrir chaque profil sur TikTok, Instagram, YouTube ; **l'utilisateur tape lui-même ses identifiants**
   (Claude ne saisit jamais de mot de passe ni ne résout de CAPTCHA). Vérifier ensuite le pseudo affiché sur chaque site.
4. Tester une publication réelle **avec l'utilisateur** (un épisode, une langue, une plateforme) avant d'automatiser.
5. Automatiser (seulement après le test réussi), `crontab -e`, heure de Paris. **Un seul passage par jour, à 21h** :
   le PC n'est allumé que jusqu'à 22h environ (ni 18h45 ni 00h45 possibles).
   ```
   0 21 * * * bash $HOME/le-stagiaire-scp/outils/publier_local.sh soir
   ```
   `soir` enchaîne, sous un verrou et avec arrêt forcé à 21h50 :
   - `publie` : programmer les nouveaux épisodes, statistiques, votes (`demandes.csv`), autres réponses.
   - `commentaires fr` puis `commentaires en` : sur chaque vidéo de la langue **déjà en ligne** depuis moins de 3 jours
     (FR sortie à 18h30 le jour même, EN sortie à 00h30 la nuit précédente), **publier et épingler le commentaire**
     (section « COMMENTAIRE ÉPINGLÉ »), faire les remerciements (`=== MERCI ===`) et répondre aux premiers commentaires
     (règles de la skill §10, 6 bis et 7 bis). **YouTube en premier** (la plateforme qui marche le mieux) : répondre à tous les
     commentaires sans réponse de moins de 7 jours, sur toutes les vidéos de la chaîne (20 max par passage) ; puis TikTok et Instagram
     (3 à 5 par vidéo). Vérifier d'abord sur la page ce qui est déjà fait (jamais deux fois). Ne rien programmer.
   PC éteint à 21h : le passage est sauté et rattrapé le lendemain (fenêtre de 3 jours pour les commentaires).
   Chaque passage peut aussi se lancer à la main : `publier_local.sh publie` ou `publier_local.sh commentaires fr|en`.

## Méthode « publie » (remplace l'import manuel de la skill §10 étape 3)
- Suivre la skill **stagiaire-scp-charte** §10, mais : récupérer les vidéos avec `bash outils/videos_depot.sh recuperer ~/le-stagiaire-scp/a_publier` (dossier ignoré par git ; Playwright n'importe que des fichiers du dépôt ; les `.txt` y restent après leur retrait de la branche `videos` : le passage commentaires les relit ; ne jamais vider ce dossier),
  puis importer le MP4 **directement** avec l'outil d'envoi de fichier de Playwright (`browser_file_upload`) sur le champ d'import.
- Langue ↔ profil **strictement** : `-fr.mp4` seulement via `playwright-fr`, etc. Vérifier le pseudo affiché avant chaque import.
- Comportement humain : une action à la fois, pas de rafale ; **une plateforme à la fois**. CAPTCHA, connexion demandée,
  avertissement d'automatisation ou d'activité suspecte : **s'arrêter**, ne rien contourner, prévenir l'utilisateur.
- Label IA, couverture (1re image), légende, programmation, commentaire épinglé, réponses, remerciements, statistiques,
  `etat/*.csv` : exactement comme la skill.
- Journal : ajouter une ligne par publication dans `~/le-stagiaire-scp-publication.log`.
- **Statistiques** (skill §10 étape 8) : une ligne par vidéo et par relevé dans `etat/stats.csv`, avec en plus la **rétention**,
  lue sur la page d'analyse de chaque vidéo (cellule vide si la plateforme ne l'affiche pas, jamais de chiffre deviné) :
  - `duree_moy` : durée moyenne de visionnage, en secondes (TikTok « Temps de visionnage moyen », YouTube « Durée moyenne
    de visionnage », Instagram « Temps de visionnage moyen »).
  - `pct_complet` : % de vues jusqu'au bout (TikTok « A regardé la vidéo en entier » ; YouTube « Pourcentage moyen
    visionné » ; Instagram si affiché).
  - `pct_garde` : % qui ont choisi de regarder au lieu de passer (YouTube Shorts « Ont regardé » vs « Ont swipé » ;
    vide ailleurs).
  YouTube : relever aussi `likes` dans l'analyse de la vidéo (la liste ne les affiche pas).
- **Instagram = Meta Business Suite** (le site instagram.com ne sait pas programmer, même en compte professionnel).
  Les 2 comptes sont professionnels « Créateur » et connectés à Business Suite dans leur profil (fr : @le.stagiaire.scp0,
  en : @the.scp.intern). Chemin validé le 06/12/2026 : `https://business.facebook.com/latest/home` → vérifier le compte
  Instagram sélectionné en haut à gauche → « Create reel » → « Add Video » + `browser_file_upload` → « Caption reel »
  (section `=== INSTAGRAM ===`) → Thumbnail « Choose suggested », 1re image → « Next » → « Next » → « Schedule » → date,
  puis heures / minutes / AM-PM saisis champ par champ, lentement (fuseau du navigateur = Paris) → « Schedule ».
  Vérifier dans l'onglet « Scheduled ». Publier sur Instagram seulement : ne jamais créer de page Facebook.
- **Label IA Instagram** : Business Suite ne le propose pas. Au passage commentaires qui suit la sortie, ouvrir le reel sur
  instagram.com (profil de la langue) → « … » → Modifier → « Ajouter une mention IA » si l'option existe, puis enregistrer.
  Si elle n'existe pas après publication : le noter dans le compte rendu (l'utilisateur le fera depuis l'app).
- **Légendes TikTok : une publication programmée ne peut plus être modifiée.** Coller la légende en une fois (pas de frappe
  rapide ligne par ligne, qui perd des lignes), puis **relire la légende entière à l'écran** (accroche, phrase d'envoi,
  4 hashtags, crédits) avant de cliquer sur « Programmer ». Si elle est incomplète : corriger avant, jamais après.

## Planning vacances (décision de l'utilisateur du 14/12/2026, prime sur « Programme les vidéos en attente »)
Le jour N sort en EN le (N+1)/12 à 00h30 et en FR le (N+1)/12 à 18h30.
- **Du 14/12 au 17/12** : le passage publie du soir programme **uniquement le jour dont le numéro est la date du jour**
  (14/12 → jour 14, 15/12 → jour 15, 16/12 → jour 16, 17/12 → jour 17), EN d'abord puis FR, sur les 3 plateformes.
  Les autres lignes « a publier » attendent, même si elles sont prêtes.
- **18/12** : le passage publie de 21h ne programme rien. L'utilisateur lance lui-même le gros lot (jours 18 à 23).
- **Du 19/12 au 23/12** : le passage publie ne programme rien. S'il reste une ligne « a publier », il la signale dans le
  journal sans la programmer. Les passages commentaires continuent comme d'habitude.
- **23/12** : le dernier passage (commentaires en) ajoute au journal un compte rendu de la semaine du 19 au 23 :
  ce qui est sorti sur chaque plateforme et ce qui a échoué.
- **À partir du 24/12** : retour au fonctionnement normal. Cette section ne s'applique plus.

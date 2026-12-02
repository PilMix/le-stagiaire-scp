# Publication automatique en local (Claude Code sur le PC de Valentin)

À lire par la session Claude Code locale. Objectif : publier les vidéos sur les **9 comptes** (FR, EN, ES × TikTok,
Instagram, YouTube) **sans que l'utilisateur choisisse les fichiers**, avec des outils gratuits uniquement.

## Comptes et profils de navigateur
Un profil de navigateur **par langue**, piloté par Playwright MCP (gratuit, Microsoft). Chaque profil garde ses connexions.

| Langue | Comptes | Profil | Serveur MCP | Heure (Paris) |
|---|---|---|---|---|
| fr | TikTok @le.stagiaire.scp · Instagram @le.stagiaire.scp0 · YouTube « Le Stagiaire SCP » | `~/.scp-profils/fr` | `playwright-fr` | 18h30 |
| en | @the.scp.intern (TikTok, Instagram, YouTube « The SCP Intern ») | `~/.scp-profils/en` | `playwright-en` | 00h30 |
| es | « El Becario SCP » (pseudos à noter ici une fois créés) | `~/.scp-profils/es` | `playwright-es` | 02h00 |

## Installation (une fois, avec l'utilisateur présent)
1. Vérifier `node -v` (≥ 18) et `git`. Cloner ce dépôt dans `~/le-stagiaire-scp` (authentification GitHub faite par l'utilisateur, ex. `gh auth login`).
2. Ajouter les 3 serveurs MCP (vérifier la syntaxe exacte avec `claude mcp add --help` et `npx @playwright/mcp@latest --help`) :
   `claude mcp add playwright-fr -- npx @playwright/mcp@latest --browser chrome --user-data-dir ~/.scp-profils/fr`
   (idem `en`, `es`). Fenêtre visible (pas headless) : moins de blocages anti-robot.
3. **Connexion des comptes** : ouvrir chaque profil sur TikTok, Instagram, YouTube ; **l'utilisateur tape lui-même ses identifiants**
   (Claude ne saisit jamais de mot de passe ni ne résout de CAPTCHA). Vérifier ensuite le pseudo affiché sur chaque site.
4. Tester une publication réelle **avec l'utilisateur** (un épisode, une langue, une plateforme) avant d'automatiser.
5. Automatiser : script `outils/publier_local.sh` + une ligne `crontab -e` (`0 21 * * *`), seulement après le test réussi.

## Méthode « publie » (remplace l'import manuel de la skill §10 étape 3)
- Suivre la skill **stagiaire-scp-charte** §10, mais : récupérer les vidéos avec `bash outils/videos_depot.sh recuperer ~/le-stagiaire-scp/a_publier`,
  puis importer le MP4 **directement** avec l'outil d'envoi de fichier de Playwright (`browser_file_upload`) sur le champ d'import.
- Langue ↔ profil **strictement** : `-fr.mp4` seulement via `playwright-fr`, etc. Vérifier le pseudo affiché avant chaque import.
- Comportement humain : une action à la fois, pas de rafale ; **une plateforme à la fois**. CAPTCHA, connexion demandée,
  avertissement d'automatisation ou d'activité suspecte : **s'arrêter**, ne rien contourner, prévenir l'utilisateur.
- Label IA, couverture (1re image), légende, programmation, commentaire épinglé, réponses, remerciements, statistiques,
  `etat/*.csv` : exactement comme la skill.
- Journal : ajouter une ligne par publication dans `~/le-stagiaire-scp-publication.log`.

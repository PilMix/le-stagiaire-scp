#!/bin/bash
# Appele chaque jour a 21h par le Planificateur de taches Windows (wsl.exe), voir LOCAL.md. PC sous Windows + WSL2 (WSLg).
# Usage : publier_local.sh soir                 -> publie, puis commentaires fr, puis commentaires en
#         publier_local.sh publie | commentaires fr|en   (un seul passage, a la main)
# Lance hors session interactive : on fournit le PATH (claude, node et npx sont dans ~/.local/bin) et l'ecran WSLg.
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
export DISPLAY="${DISPLAY:-:0}" WAYLAND_DISPLAY="${WAYLAND_DISPLAY:-wayland-0}" XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
export DISABLE_AUTOUPDATER=1                        # une mise a jour en plein passage casse claude
export SCP_DEPOT="git@github.com:PilMix/le-stagiaire-scp.git" SCP_VIDEOS_TMP="$HOME/.cache/scp-videos_depot"
FIN="${SCP_FIN:-22:30}"                             # heure limite du passage du soir
cd "$HOME/le-stagiaire-scp" || exit 1
J="$HOME/le-stagiaire-scp-publication.log"
mkdir -p "$HOME/.cache"; exec 9>"$HOME/.cache/scp-publication.lock"
flock -n 9 || { echo "=== $(date '+%F %T') $* : passage precedent encore en cours, abandon ===" >> "$J"; exit 0; }

passage() {   # passage publie | passage commentaires fr|en
  local reste=$(( $(date -d "$FIN" +%s) - $(date +%s) ))
  [ "$reste" -gt 300 ] || { echo "=== $(date '+%F %T') $* : plus le temps avant $FIN, saute ===" >> "$J"; return; }
  git pull -q --rebase >> "$J" 2>&1
  echo "=== $(date '+%F %T') $* (limite $FIN) ===" >> "$J"
  local P
  if [ "$1" = "commentaires" ]; then
    P="Passage commentaires ($2) : lis LOCAL.md et la skill stagiaire-scp-charte. Profil playwright-$2 uniquement. Pour chaque vidéo $2 déjà en ligne depuis moins de 3 jours (heure de programmation passée dans etat/suivi.csv) : publie et épingle le commentaire de la section COMMENTAIRE ÉPINGLÉ du fichier .txt de la vidéo (dans ~/le-stagiaire-scp/a_publier/), ajoute la mention IA aux reels Instagram sortis sans elle (méthode dans LOCAL.md), fais les remerciements s'il y en a, réponds aux premiers commentaires (3 à 5 par vidéo sur TikTok et Instagram). YouTube est la plateforme qui marche le mieux : commence par YouTube Studio > Commentaires et réponds à TOUS les commentaires sans réponse de moins de 7 jours, sur toutes les vidéos de la chaîne $2 (jusqu'à 20 par passage, priorité aux débats sur la règle et aux SCP proposés), avec le ton et les interdits de la skill (§10 6 bis). Ensuite TikTok, puis Instagram. Vérifie d'abord sur la page ce qui est déjà fait : ne publie jamais deux fois le même commentaire et ne réponds jamais deux fois à la même personne. En lisant les commentaires, note chaque SCP demandé dans etat/demandes.csv (méthode de la skill, §10 étape 7 : ignore les SCP interdits et déjà faits), puis git pull --rebase, commit et push (jamais --force). Ne programme rien."
  else
    local S="Ne relève aucune statistique aujourd'hui (seulement le lundi)."
    [ "$(date +%u)" = 1 ] && S="On est lundi : relève aussi les statistiques (avec la rétention décrite dans LOCAL.md) dans etat/stats.csv."
    P="publie : lis LOCAL.md et suis la skill stagiaire-scp-charte. Programme les vidéos en attente, c'est tout. $S Le commentaire épinglé, les réponses et le relevé des SCP demandés sont faits par les passages commentaires qui suivent : ne les fais pas ici."
  fi
  timeout "$reste" claude -p "$P Personne ne surveille : en cas de CAPTCHA, de connexion demandée ou de doute, arrête-toi et dis-le dans ton compte rendu final (il est enregistré automatiquement dans le journal : n'écris pas toi-même dans le journal). Tu dois avoir fini avant $FIN." \
    --allowedTools "mcp__playwright-fr__*" "mcp__playwright-en__*" "Skill" "Read" "Edit" "Write" "Glob" "Grep" \
    "Bash(git *)" "Bash(bash outils/videos_depot.sh *)" "Bash(ls *)" "Bash(cat *)" "Bash(date *)" "Bash(echo *)" \
    < /dev/null >> "$J" 2>&1
  [ $? -eq 124 ] && echo "=== $(date '+%F %T') $* : arrete a $FIN (temps ecoule) ===" >> "$J"; return 0
}

case "$1" in
  soir) passage publie; passage commentaires fr; passage commentaires en ;;
  publie) passage publie ;;
  commentaires) passage commentaires "$2" ;;
  *) echo "usage : soir | publie | commentaires fr|en"; exit 1 ;;
esac

#!/bin/bash
# Appele par cron sur le PC (voir LOCAL.md), une seule fois par jour a 21h (le PC s'eteint vers 22h).
# Usage : publier_local.sh soir                 -> publie, puis commentaires fr, puis commentaires en
#         publier_local.sh publie | commentaires fr|en   (un seul passage, a la main)
# cron n'a ni PATH complet ni acces a l'ecran : on les fournit ici.
export PATH="$HOME/.npm-global/bin:/usr/local/bin:/usr/bin:/bin"
export DISPLAY="${DISPLAY:-:0}" XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
# autorisation d'acces a l'ecran (son nom change a chaque ouverture de session GNOME)
[ -n "$XAUTHORITY" ] || XAUTHORITY="$(ls -t "$XDG_RUNTIME_DIR"/.mutter-Xwaylandauth.* 2>/dev/null | head -1)"
export XAUTHORITY="${XAUTHORITY:-$HOME/.Xauthority}"
export DBUS_SESSION_BUS_ADDRESS="${DBUS_SESSION_BUS_ADDRESS:-unix:path=$XDG_RUNTIME_DIR/bus}"
export DISABLE_AUTOUPDATER=1                        # une mise a jour en plein passage casse claude
export SCP_DEPOT="git@github.com:PilMix/le-stagiaire-scp.git" SCP_VIDEOS_TMP="$HOME/.cache/scp-videos_depot"
FIN="${SCP_FIN:-21:50}"                             # tout doit etre fini avant l'extinction du PC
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
    P="Passage commentaires ($2) : lis LOCAL.md et la skill stagiaire-scp-charte. Profil playwright-$2 uniquement. Pour chaque vidéo $2 déjà en ligne depuis moins de 3 jours (heure de programmation passée dans etat/suivi.csv) : publie et épingle le commentaire de la section COMMENTAIRE ÉPINGLÉ du fichier .txt de la vidéo (dans ~/le-stagiaire-scp/a_publier/), ajoute la mention IA aux reels Instagram sortis sans elle (méthode dans LOCAL.md), fais les remerciements s'il y en a, réponds aux premiers commentaires (3 à 5 par vidéo sur TikTok et Instagram). YouTube est la plateforme qui marche le mieux : commence par YouTube Studio > Commentaires et réponds à TOUS les commentaires sans réponse de moins de 7 jours, sur toutes les vidéos de la chaîne $2 (jusqu'à 20 par passage, priorité aux débats sur la règle et aux SCP proposés), avec le ton et les interdits de la skill (§10 6 bis). Ensuite TikTok, puis Instagram. Vérifie d'abord sur la page ce qui est déjà fait : ne publie jamais deux fois le même commentaire et ne réponds jamais deux fois à la même personne. Ne programme rien."
  else
    P="publie : lis LOCAL.md et suis la skill stagiaire-scp-charte (programmation, statistiques avec la rétention décrite dans LOCAL.md, demandes). Le commentaire épinglé et les premières réponses sont faits par le passage commentaires qui suit : ne les fais pas ici."
  fi
  timeout "$reste" claude -p "$P Personne ne surveille : en cas de CAPTCHA, de connexion demandée ou de doute, arrête-toi et note-le dans le journal. Tu dois avoir fini avant $FIN." \
    --allowedTools "mcp__playwright-fr__*" "mcp__playwright-en__*" "Skill" "Read" "Edit" "Write" "Glob" "Grep" \
    "Bash(git *)" "Bash(bash outils/videos_depot.sh *)" "Bash(ls *)" "Bash(cat *)" "Bash(date *)" "Bash(echo *)" \
    >> "$J" 2>&1
  [ $? -eq 124 ] && echo "=== $(date '+%F %T') $* : arrete a $FIN (temps ecoule) ===" >> "$J"; return 0
}

case "$1" in
  soir) passage publie; passage commentaires fr; passage commentaires en ;;
  publie) passage publie ;;
  commentaires) passage commentaires "$2" ;;
  *) echo "usage : soir | publie | commentaires fr|en"; exit 1 ;;
esac

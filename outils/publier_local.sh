#!/bin/bash
# Appele par cron sur le PC (voir LOCAL.md). Usage : publier_local.sh publie | commentaires fr|en
# cron n'a ni PATH complet ni acces a l'ecran : on les fournit ici.
export PATH="$HOME/.npm-global/bin:/usr/local/bin:/usr/bin:/bin"
export DISPLAY="${DISPLAY:-:0}" XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
export DBUS_SESSION_BUS_ADDRESS="${DBUS_SESSION_BUS_ADDRESS:-unix:path=$XDG_RUNTIME_DIR/bus}"
export DISABLE_AUTOUPDATER=1                        # une mise a jour en plein passage casse claude
export SCP_DEPOT="git@github.com:PilMix/le-stagiaire-scp.git" SCP_VIDEOS_TMP="$HOME/.cache/scp-videos_depot"
cd "$HOME/le-stagiaire-scp" || exit 1
J="$HOME/le-stagiaire-scp-publication.log"
exec 9>"$HOME/.cache/scp-publication.lock"
flock -n 9 || { echo "=== $(date '+%F %T') $* : passage precedent encore en cours, abandon ===" >> "$J"; exit 0; }
git pull -q --rebase >> "$J" 2>&1
echo "=== $(date '+%F %T') $* ===" >> "$J"
if [ "$1" = "commentaires" ]; then
  P="Passage commentaires ($2) : lis LOCAL.md et la skill stagiaire-scp-charte. Sur la vidéo $2 sortie aujourd'hui (profil playwright-$2) : publie et épingle le commentaire, fais les remerciements s'il y en a, réponds aux premiers commentaires. Ne programme rien."
else
  P="publie : lis LOCAL.md et suis la skill stagiaire-scp-charte."
fi
claude -p "$P Personne ne surveille : en cas de CAPTCHA, de connexion demandée ou de doute, arrête-toi et note-le dans le journal." \
  --allowedTools "mcp__playwright-fr__*" "mcp__playwright-en__*" "Skill" "Read" "Edit" "Write" "Glob" "Grep" \
  "Bash(git *)" "Bash(bash outils/videos_depot.sh *)" "Bash(ls *)" "Bash(cat *)" "Bash(date *)" "Bash(echo *)" \
  >> "$J" 2>&1

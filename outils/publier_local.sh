#!/bin/bash
# Appele par cron sur le PC (voir LOCAL.md). Usage : publier_local.sh publie | commentaires fr|en
cd "$HOME/le-stagiaire-scp" || exit 1
git pull -q --rebase
J="$HOME/le-stagiaire-scp-publication.log"
echo "=== $(date '+%F %T') $* ===" >> "$J"
if [ "$1" = "commentaires" ]; then
  P="Passage commentaires ($2) : lis LOCAL.md et la skill stagiaire-scp-charte. Sur la vidéo $2 sortie aujourd'hui (profil playwright-$2) : publie et épingle le commentaire, fais les remerciements s'il y en a, réponds aux premiers commentaires. Ne programme rien."
else
  P="publie : lis LOCAL.md et suis la skill stagiaire-scp-charte."
fi
claude -p "$P Personne ne surveille : en cas de CAPTCHA, de connexion demandée ou de doute, arrête-toi et note-le dans le journal." >> "$J" 2>&1

#!/bin/bash
# Lance la publication du soir avec Claude Code sur le PC (appele par cron, voir LOCAL.md).
# A n'activer qu'apres un test reussi avec l'utilisateur. Options de permission a ajuster apres `claude --help`.
cd "$HOME/le-stagiaire-scp" || exit 1
git pull -q --rebase
echo "=== $(date '+%F %T') publication ===" >> "$HOME/le-stagiaire-scp-publication.log"
claude -p "publie (lis LOCAL.md et suis la skill stagiaire-scp-charte ; personne ne surveille : en cas de CAPTCHA, de connexion demandée ou de doute, arrête-toi et note-le dans le journal)" \
  >> "$HOME/le-stagiaire-scp-publication.log" 2>&1

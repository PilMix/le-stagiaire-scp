#!/bin/bash
# Videos en attente de programmation, sur la branche `videos` du depot (un seul commit, reecrit a chaque fois :
# le depot ne grossit pas). La branche `main` ne contient jamais de MP4.
#   bash videos_depot.sh liste                 -> fichiers presents
#   bash videos_depot.sh recuperer DOSSIER     -> copie tous les fichiers dans DOSSIER
#   bash videos_depot.sh envoyer FICHIER...    -> ajoute/remplace des fichiers (MP4 < 24 Mo, TXT)
#   bash videos_depot.sh retirer NOM...        -> supprime des fichiers (ex. jour01-scp096-fr.mp4)
set -e
URL="${SCP_DEPOT:-https://github.com/PilMix/le-stagiaire-scp}"; D="${SCP_VIDEOS_TMP:-/home/claude/videos_depot}"
prep() {
  rm -rf "$D"; mkdir -p "$D"; cd "$D"; git init -q; git remote add origin "$URL"
  git config user.name "PilMix"; git config user.email "PilMix@users.noreply.github.com"
  if git fetch -q --depth 1 origin videos 2>/dev/null; then git checkout -q FETCH_HEAD -- . 2>/dev/null || true; fi
}
publier() {
  cd "$D"; git checkout -q --orphan snap 2>/dev/null || git checkout -q -B snap
  git add -A; git commit -qm "Videos en attente ($(ls | grep -c . || true) fichiers)" --allow-empty
  git push -q -f origin snap:videos 2>&1 | grep -v -e negotiation -e acknowledgments -e "^remote:" || true
}
cmd="$1"; shift || true
case "$cmd" in
  liste) prep; ls -la "$D" | grep -v '^d' ;;
  recuperer) prep; mkdir -p "$1"; find "$D" -maxdepth 1 -type f \( -name '*.mp4' -o -name '*.txt' \) -exec cp {} "$1"/ \; ; ls "$1" ;;
  envoyer) for f in "$@"; do [ "$(stat -c %s "$f")" -lt 25000000 ] || { echo "Trop gros (>25 Mo) : $f"; exit 1; }; done
           prep; for f in "$@"; do cp "$f" "$D"/; done; publier; ls "$D" ;;
  retirer) prep; for n in "$@"; do rm -f "$D/$n"; done; publier; ls "$D" ;;
  *) echo "usage : liste | recuperer DOSSIER | envoyer FICHIER... | retirer NOM..."; exit 1 ;;
esac

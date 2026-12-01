#!/bin/bash
# Compresse un episode termine pour le depot et le transfert vers le PC (< 24 Mo), sans perte visible
# (les plateformes recompressent de toute facon). Usage : bash compresser.sh entree.mp4 sortie.mp4
set -e
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
vb=$(python3 -c "print(max(900, min(2500, int(23.0e6*8/float('$d')/1000) - 160)))")   # debit video (kb/s) visant ~23 Mo
ffmpeg -y -v error -i "$1" -c:v libx264 -preset veryfast -b:v ${vb}k -maxrate $((vb*12/10))k -bufsize $((vb*2))k \
       -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$2"
s=$(stat -c %s "$2"); echo "$2 : $((s/1000000)) Mo (video ${vb} kb/s, ${d%.*} s)"
[ "$s" -lt 24500000 ] || { echo "ENCORE TROP GROS"; exit 1; }

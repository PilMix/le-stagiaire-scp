#!/bin/bash
# Compresse un episode termine pour le depot et le transfert vers le PC (< 24 Mo), sans perte visible
# (les plateformes recompressent de toute facon). Avec une miniature, elle devient la 1re image (0,1 s) de la video :
# c'est la couverture par defaut, a choisir comme couverture lors de la publication.
# Usage : bash compresser.sh entree.mp4 sortie.mp4 [miniature.png]
set -e
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
vb=$(python3 -c "print(max(900, min(2500, int(23.0e6*8/(float('$d')+0.1)/1000) - 160)))")   # debit video (kb/s) visant ~23 Mo
enc="-c:v libx264 -preset veryfast -b:v ${vb}k -maxrate $((vb*12/10))k -bufsize $((vb*2))k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart"
if [ -n "$3" ]; then
  ffmpeg -y -v error -loop 1 -framerate 30 -t 0.1 -i "$3" -f lavfi -t 0.1 -i anullsrc=r=44100:cl=stereo -i "$1" -filter_complex \
    "[0:v]scale=1080:1920,setsar=1,format=yuv420p[m];[2:v]setsar=1,format=yuv420p[v];[2:a]aresample=44100,aformat=channel_layouts=stereo[a2];[m][1:a][v][a2]concat=n=2:v=1:a=1[vo][ao]" \
    -map "[vo]" -map "[ao]" -r 30 $enc "$2"
else
  ffmpeg -y -v error -i "$1" $enc "$2"
fi
s=$(stat -c %s "$2"); echo "$2 : $((s/1000000)) Mo (video ${vb} kb/s, ${d%.*} s)"
[ "$s" -lt 24500000 ] || { echo "ENCORE TROP GROS"; exit 1; }

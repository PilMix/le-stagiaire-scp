#!/bin/bash
# Installe tout ce qu'il faut pour PRODUIRE un episode, a partir de ce depot seul (aucun besoin du PC).
# Usage (depuis la racine du depot clone) : bash installer_cloud.sh
# Resultat : modeles dans /home/claude/modeles, outils copies dans /home/claude/outils.
set -e
R="$(cd "$(dirname "$0")" && pwd)"; M="${SCP_MODELES:-/home/claude/modeles}"
if [ -f "$M/chatterbox/t3_mtl23ls_v2.safetensors" ] && [ "$(stat -c %s "$M/chatterbox/t3_mtl23ls_v2.safetensors")" = "2143989752" ]; then
  echo "Modeles deja installes."
else
  mkdir -p "$M/chatterbox" "$M/refs"
  C="$R/modeles/chatterbox"
  cp "$C/ve.pt" "$C/conds.pt" "$C/grapheme_mtl_merged_expanded_v1.json" "$C/Cangjie5_TC.json" "$M/chatterbox/"
  cat "$C"/t3.part_?? > "$M/chatterbox/t3_mtl23ls_v2.safetensors"
  cat "$C"/s3gen.part_?? > "$M/chatterbox/s3gen.pt"
  [ "$(stat -c %s "$M/chatterbox/t3_mtl23ls_v2.safetensors")" = "2143989752" ] || { echo "t3 incomplet"; exit 1; }
  [ "$(stat -c %s "$M/chatterbox/s3gen.pt")" = "1057165844" ] || { echo "s3gen incomplet"; exit 1; }
fi
cp "$R/modeles/refs/voix_stagiaire.wav" "$R/modeles/refs/voix_intern.wav" "$M/refs/"
pip install --break-system-packages -q chatterbox-tts pycairo onnxruntime sentencepiece pyworld scipy soundfile sherpa-onnx \
    safetensors pillow numpy librosa 2>&1 | grep -v WARNING || true
if [ ! -d "$M/whisper-small" ]; then   # Whisper small (verification des voix), depuis les releases GitHub de sherpa-onnx
  curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C "$M"
  mv "$M/sherpa-onnx-whisper-small" "$M/whisper-small"
fi
mkdir -p /home/claude/outils && cp -r "$R/outils/." /home/claude/outils/
fc-list | grep -qi "Archivo Black" || { mkdir -p ~/.fonts && cp "$R"/polices/*.ttf ~/.fonts/ && fc-cache -f >/dev/null; }
echo "OK : modeles dans $M, outils dans /home/claude/outils"

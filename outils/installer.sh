#!/bin/bash
# Prepare l'espace de travail d'une discussion Production (une fois par discussion).
# Prerequis : avoir rapatrie avec device_stage_files (UN fichier > 30 Mo par appel) :
#   - SCP Video Claude/chatterbox/ : ve.pt conds.pt grapheme_mtl_merged_expanded_v1.json Cangjie5_TC.json
#       t3.part_aa ... t3.part_bi (35 morceaux) et s3gen.part_aa ... s3gen.part_aq (17 morceaux)
#       (jamais t3_mtl23ls_v2.safetensors ni s3gen.pt entiers : trop gros, le transfert echoue)
#   - SCP Video Claude/modele-voix/1770_1028_000036-0002_enhanced.wav   (voix francaise)
#   - SCP Video Claude/modele-voix-en/30c5_enhanced.wav                  (voix anglaise)
#   - (secours Pocket, facultatif) le reste de modele-voix/ et modele-voix-en/
# Usage : bash installer.sh "/mnt/user-data/uploads/SCP Video Claude"
set -e
D="$1"; M="${SCP_MODELES:-/home/claude/modeles}"
pip install --break-system-packages -q chatterbox-tts pycairo onnxruntime sentencepiece pyworld scipy soundfile sherpa-onnx \
    safetensors pillow numpy librosa 2>&1 | grep -v WARNING || true
mkdir -p "$M/chatterbox" "$M/refs"
C="$D/chatterbox"
cp "$C/ve.pt" "$C/conds.pt" "$C/grapheme_mtl_merged_expanded_v1.json" "$C/Cangjie5_TC.json" "$M/chatterbox/"
cat "$C"/t3.part_a? "$C"/t3.part_b? > "$M/chatterbox/t3_mtl23ls_v2.safetensors"
cat "$C"/s3gen.part_a? > "$M/chatterbox/s3gen.pt"
[ "$(stat -c %s "$M/chatterbox/t3_mtl23ls_v2.safetensors")" = "2143989752" ] || { echo "t3 incomplet : un morceau manque"; exit 1; }
[ "$(stat -c %s "$M/chatterbox/s3gen.pt")" = "1057165844" ] || { echo "s3gen incomplet : un morceau manque"; exit 1; }
cp "$D/modele-voix/1770_1028_000036-0002_enhanced.wav" "$M/refs/voix_stagiaire.wav"
cp "$D/modele-voix-en/30c5_enhanced.wav" "$M/refs/voix_intern.wav"
# secours Pocket (si les fichiers ont ete rapatries)
if [ -f "$D/modele-voix/flow_lm_main_int8.part_aa" ]; then
  mkdir -p "$M/pocket/french_24l"
  for f in bundle.json bos_before_voice.npy tokenizer.model text_conditioner.onnx flow_lm_flow.onnx mimi_decoder.onnx mimi_encoder.onnx; do
    cp "$D/modele-voix/$f" "$M/pocket/french_24l/"; done
  cat "$D"/modele-voix/flow_lm_main_int8.part_a? > "$M/pocket/french_24l/flow_lm_main_int8.onnx"
fi
if [ -f "$D/modele-voix-en/flow_lm_main_int8.onnx" ]; then
  mkdir -p "$M/pocket/english_2026-04"
  for f in bundle.json bos_before_voice.npy tokenizer.model text_conditioner.onnx flow_lm_flow.onnx flow_lm_main_int8.onnx mimi_decoder.onnx mimi_encoder.onnx; do
    cp "$D/modele-voix-en/$f" "$M/pocket/english_2026-04/"; done
fi
if [ ! -d "$M/whisper-small" ]; then   # Whisper small (oreille de verification), depuis GitHub
  curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C "$M"
  mv "$M/sherpa-onnx-whisper-small" "$M/whisper-small"
fi
echo "OK : modeles prets dans $M"

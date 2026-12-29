#!/bin/bash
# Prepares the tools for making a Short. Safe to run again: it skips what is already there.
set -e
cd "$(dirname "$0")"; C=.cache; mkdir -p $C/models $C/fonts $C/music work
if [ ! -x $C/venv/bin/python ]; then python3 -m venv $C/venv; fi
$C/venv/bin/python -c 'import cv2, PIL, numpy, kokoro_onnx, fontTools, brotli' 2>/dev/null ||
  $C/venv/bin/pip install -q opencv-python-headless pillow numpy kokoro-onnx fonttools brotli
get() { # url, file, start of the expected sha256
  if [ ! -s "$2" ]; then curl -sfL --retry 3 -o "$2.part" "$1"; mv "$2.part" "$2"; fi
  if ! sha256sum "$2" | grep -q "^$3"; then echo "wrong checksum: $2"; rm -f "$2"; exit 1; fi
}
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.int8.onnx $C/models/kokoro.onnx 6e742170d309016e5891
get $R/voices-v1.0.bin $C/models/voices.bin bca610b8308e8d99f32e
if [ ! -s $C/fonts/BarlowCondensed-800.ttf ]; then   # OFL font from the npm registry
  T=$(mktemp -d); curl -sfL https://registry.npmjs.org/@fontsource/barlow-condensed/-/barlow-condensed-6.0.1.tgz | tar xz -C "$T"
  for w in 600 800; do $C/venv/bin/python - "$T/package/files/barlow-condensed-latin-$w-normal.woff2" $C/fonts/BarlowCondensed-$w.ttf <<'P'
import sys
from fontTools.ttLib import TTFont
f = TTFont(sys.argv[1]); f.flavor = None; f.save(sys.argv[2])
P
  done; rm -rf "$T"
fi
$C/venv/bin/python - <<'P'
import json, os, subprocess
for k, t in json.load(open('music.json'))['tracks'].items():
    f = f'.cache/music/{k}.mp3'
    if not os.path.exists(f):
        subprocess.run(['curl', '-sfL', '--retry', '3', '-o', f + '.part', t['url']], check=True); os.rename(f + '.part', f)
P
which ffmpeg ffprobe >/dev/null || { echo 'ffmpeg is missing: apt-get install -y ffmpeg'; exit 1; }
echo "ready: $(ls $C/music | wc -l) tracks, voice and fonts in place"

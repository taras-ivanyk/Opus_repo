#!/usr/bin/env python3
"""Narration with Kokoro (open model, runs on the CPU).

  tts.py PROJECT [voice] [speed]   PROJECT/script.txt -> voice.wav + seg.json

script.txt: one sentence or phrase per line, "text|pause after it in seconds" (pause is optional, 0.16 by default).
Write numbers as words, the way they should be spoken.
"""
import sys, os, json, wave
import numpy as np
from kokoro_onnx import Kokoro

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.cache', 'models')
P = sys.argv[1].rstrip('/'); voice = sys.argv[2] if len(sys.argv) > 2 else 'am_michael'; speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.08
k = Kokoro(os.path.join(CACHE, 'kokoro.onnx'), os.path.join(CACHE, 'voices.bin')); sr = 24000
t = .12; out = [np.zeros(int(sr * t), 'f4')]; seg = []
for line in open(os.path.join(P, 'script.txt')):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    text, _, gap = line.partition('|'); gap = float(gap or .16)
    a, sr = k.create(text, voice=voice, speed=speed, lang='en-us'); a = np.asarray(a, 'f4').squeeze()
    loud = np.where(abs(a) > .01)[0]; a = a[max(0, loud[0] - 400):loud[-1] + 1200]
    seg.append({'text': text, 'start': round(t, 3), 'end': round(t + len(a) / sr, 3)})
    out += [a, np.zeros(int(sr * gap), 'f4')]; t += len(a) / sr + int(sr * gap) / sr
x = np.concatenate(out); x = x / abs(x).max() * .89
w = wave.open(os.path.join(P, 'voice.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype('i2').tobytes()); w.close()
json.dump(seg, open(os.path.join(P, 'seg.json'), 'w'), indent=1)
for s in seg:
    print(f"{s['start']:6.2f} {s['end']:6.2f}  {s['text']}")
print('total', round(len(x) / sr, 2), 's')

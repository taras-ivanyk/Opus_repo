"""Checks the sound of a finished video before it is published. Nobody here can hear, and models that watch videos invent sounds from the picture, so this one never sees the picture.
.cache/ai/bin/python tools/hear.py PROJECT [FILE.mp4]        PROJECT has edit.json, seg.json, voice.wav; FILE is final.mp4 if not given. Half a minute. Needs .cache/ai (tools/photo_setup.sh) and, once, 350 MB from Hugging Face.
1 Voice and music are known files: they are taken out of the film, what remains are the effects, with second and level, and whether a cut lies there. 2 A network that only gets sound (AST, trained on AudioSet) says what each of them
sounds like, and what kind of music it hears. 3 Holes in the music, its distance to the voice (all, and through a phone), and how the film ends."""
import sys, os, json, subprocess, re, warnings
warnings.filterwarnings('ignore'); os.environ.setdefault('HF_HUB_DISABLE_PROGRESS_BARS', '1'); os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
import numpy as np
SR = 48000; P = os.path.abspath(sys.argv[1]); F = sys.argv[2] if len(sys.argv) > 2 else os.path.join(P, 'final.mp4')
E = json.load(open(os.path.join(P, 'edit.json'))); S = json.load(open(os.path.join(P, 'seg.json'))); cuts = [s['from'] for s in E['shots']][1:]; last = S[-1]['end']
rms = lambda x: float(np.sqrt(np.mean(np.square(x), dtype='f8') + 1e-14)); db = lambda x: 20 * np.log10(rms(x))


def dec(f, ss=0, t=None, ch=1):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', f, '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'], capture_output=True).stdout; return np.frombuffer(r, 'f4').astype('f8')


def lufs(x, hp=0):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', f'highpass=f={hp}:poles=2,' * 2 * bool(hp) + 'ebur128=framelog=quiet', '-f', 'null', '-'], input=x.astype('f4').tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


y = dec(F); n = len(y); v = np.zeros(n); w = dec(os.path.join(P, 'voice.wav'))[:n]; v[:len(w)] = w
c = np.concatenate([[0], np.cumsum(np.abs(v))]); i = np.arange(n); env = (c[np.minimum(n, i + 4320)] - c[np.maximum(0, i - 4320)]) / 8640; duck = 1 - .45 * np.clip(env / .05, 0, 1); talk = env > .02
M = E.get('music') or []; M = M if isinstance(M, list) else [M]; m = np.zeros(n); m2 = np.zeros((n, 2))
for k, t in enumerate(M):                                       # the music as compose.py lays it
    a = int(t.get('at', 0) * SR); b = min(n, int((M[k + 1]['at'] + t.get('ring', 0)) * SR)) if k + 1 < len(M) else n; x = dec(os.path.join(P, t['file']), t.get('start', 0), (b - a) / SR, 2).reshape(-1, 2)[:b - a]; x = x / rms(x) * rms(w[np.abs(w) > .02]) * 10 ** (t.get('db', -14) / 20) * duck[a:a + len(x), None]; j = int(.03 * SR); x[:j] *= np.linspace(0, 1, j)[:, None]; j = int(.9 * SR); x[-j:] *= np.linspace(1, 0, j)[:, None]; m2[a:a + len(x)] += x; m[a:a + len(x)] += x.mean(1)
q = np.fft.irfft(np.fft.rfft(y[:20 * SR], 2 ** 21) * np.conj(np.fft.rfft((v + m)[:20 * SR], 2 ** 21))); q = np.concatenate([q[-4800:], q[:4801]]); off = int(np.argmax(q)) - 4800; v, m = np.roll(v, off), np.roll(m, off)      # the coder may shift the sound by some samples
gv = float(y @ v / (v @ v)); H = SR // 4; A2 = []                 # a quarter of a second at a time: how loud are voice and music in the film (the loudness filter moves both)
for i in range(0, n, H):
    a, b = max(0, i - H), min(n, i + 2 * H); Y, V, U = y[a:b], v[a:b], m[a:b]; vv, mm, vm = V @ V, U @ U, V @ U; yv, ym = Y @ V, Y @ U; d = vv * mm - vm * vm
    if vv > 1 and d > 1e-3 * vv * mm: A2.append(((yv * mm - ym * vm) / d, (ym * vv - yv * vm) / d))
    else: A2.append((np.nan if vv <= 1 else yv / vv, ym / mm if mm > 1e-6 else np.nan))
A2 = np.array(A2, 'f8'); gm = A2[:, 1]; G = float(np.nanmedian(gm)) if M else 0
X = v + m; W = 720; num, den = np.concatenate([[0], np.cumsum(y * X)]), np.concatenate([[0], np.cumsum(X * X)]); t5 = np.arange(0, n, 240); lo, hi = np.maximum(0, t5 - W), np.minimum(n, t5 + W); lam = 1e-7 * 2 * W      # the loudness filter and its limiter move voice and music together, within milliseconds
g5 = (num[hi] - num[lo] + lam * gv) / (den[hi] - den[lo] + lam); g = np.interp(np.arange(n), t5, g5.clip(.25 * gv, 3 * gv)); mu = g * m; R = y - g * X; ref = db(gv * v[talk]); print(f'{F}: {n / SR:.2f} s, last word ends at {last:.2f}')
if M and not .4 < G / gv < 2.5: print('ATTENTION: the music in the film is not the one in edit.json, the list below contains it')
e = np.array([db(R[i:i + H // 2]) - ref for i in range(0, n - H // 2, H // 2)]); base = np.median(e); on = [k for k in range(len(e)) if e[k] > max(base + 8, -22)]; ev = []         # below -22 dB lies what the coder leaves over
for k in on:
    if ev and k - ev[-1][1] <= 3: ev[-1][1] = k
    else: ev.append([k, k])
ev = [(a / 8, (b + 1) / 8, max(e[a:b + 1])) for a, b in ev]

import torch, transformers
transformers.logging.set_verbosity_error()
from transformers import AutoFeatureExtractor, ASTForAudioClassification
torch.set_num_threads(int(os.environ.get('T', '4'))); N = 'MIT/ast-finetuned-audioset-10-10-0.4593'
try: fe, md = AutoFeatureExtractor.from_pretrained(N, local_files_only=True), ASTForAudioClassification.from_pretrained(N, local_files_only=True).eval()
except Exception: fe, md = AutoFeatureExtractor.from_pretrained(N), ASTForAudioClassification.from_pretrained(N).eval()


def names(x, a, b, k=4):                                        # what a stretch sounds like
    z = x[int(max(0, a) * SR):int(b * SR)][::3]; z = np.pad(z, (0, max(0, 16000 - len(z)))); z = (z * .1 / rms(z)).clip(-1, 1).astype('f4')
    with torch.no_grad(): p = torch.sigmoid(md(**fe([z], sampling_rate=16000, return_tensors='pt')).logits)[0].numpy()
    return ', '.join(f'{md.config.id2label[int(i)]} {p[i]:.2f}' for i in np.argsort(-p) if md.config.id2label[int(i)] not in ('Music', 'Musical instrument'))[:0 or 400].split(', ')[:k]


ev = [(a, b, l, names(R, a - .1, max(b, a + 1), 9)) for a, b, l in ev]; own = [x for x in ev if x[1] - x[0] <= .4 and re.match(r'Speech 0\.[3-9]', x[3][0])]; ev = [x for x in ev if x not in own and (x[1] - x[0] > .2 or x[2] > -12)]
print(f"\nEFFECTS HEARD: {len(ev) or 'none'}   (planned in edit.json: " + (', '.join(f"{f['name']} {f.get('src', '')} {f['at']}" for f in E.get('sfx', [])) or 'none') + (f'; {len(own)} loud syllables squeezed by the limiter left out' if own else '') + ')')
for a, b, l, q in ev: print(f"  {a:6.2f}-{b:6.2f} s, loudest {l:4.0f} dB against the voice, " + (f"AT THE CUT {', '.join(f'{c:.2f}' for c in cuts if a - .15 <= c <= min(b, a + .6))}" if any(a - .15 <= c <= min(b, a + .6) for c in cuts) else 'no cut there') + ', sounds like: ' + ', '.join([w for w in q if not re.match('Speech|Male speech|man speaking|Narration|monologue|Television|Inside|small room', w)][:4]))
if M:                                                           # around a hole the subtraction leaves some music over: that is the hole, not an effect
    ho = [k for k, x in enumerate(gm) if (np.isnan(x) or x < .35 * G) and (k + 1) * H / SR < last]; ru = []
    for k in ho:
        if ru and k - ru[-1][1] == 1: ru[-1][1] = k
        else: ru.append([k, k])
    print('HOLES IN THE MUSIC: ' + (', '.join(f'{a / 4:.2f}-{(b + 1) / 4:.2f} s' for a, b in ru) or 'none'))
    print('THE MUSIC SOUNDS LIKE: ' + ' | '.join(', '.join(names(mu, a, a + 10, 5)) for a in (0, max(0, last / 2 - 5), max(0, n / SR - 10.2))))
    v2 = np.stack([gv * v, gv * v], 1)[talk]; A, B = lufs(v2) - lufs(G * m2[talk]), lufs(v2, 300) - lufs(G * m2[talk], 300); print(f'MUSIC BELOW THE VOICE: {A:.1f} LU, on a phone {B:.1f}   (wanted 12 to 16, phone 15 to 19)' + ('' if 11.5 <= A <= 17 and 14 <= B <= 21 else '   CHECK'))
t = np.arange(last, n / SR - .1, .25); z = db(y[-int(.05 * SR):]) - ref
print('THE END, dB against the voice, every 0.25 s after the last word: ' + ' '.join(f'{db(y[int(s * SR):int((s + .25) * SR)]) - ref:.0f}' for s in t) + f'; last frame {z:.0f}: ' + ('CUT OFF' if z > -30 else 'dies away') + (', but the film stops at once' if n / SR - last < .8 else ''))

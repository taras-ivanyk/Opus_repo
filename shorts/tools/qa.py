#!/usr/bin/env python3
"""Technical check of a finished Short, and frames for the reviewer.

  qa.py PROJECT        -> PROJECT/qa/report.json
                          PROJECT/qa/cold_1.jpg ...   frames without any words, for the cold look
                          PROJECT/qa/full_1.jpg ...   the same moments exactly as published, for the second look
                          PROJECT/qa/first_frame.jpg  the frame people see before the video starts to move
Exit code 1 when there is at least one error. Run it after compose.py has written final.mp4.
"""
import sys, os, re, json, glob, subprocess
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from importlib import import_module

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); compose = import_module('compose')
P = sys.argv[1].rstrip('/'); Q = os.path.join(P, 'qa'); os.makedirs(Q, exist_ok=True)
for f in glob.glob(Q + '/*.jpg') + glob.glob(P + '/clean_*.jpg'):
    os.remove(f)
load = lambda n, d=None: json.load(open(os.path.join(P, n))) if os.path.exists(os.path.join(P, n)) else d
E, seg, meta, sources = load('edit.json'), load('seg.json'), load('meta.json', {}), load('sources.json', {})
video = os.path.join(P, 'final.mp4'); out = {'errors': [], 'warnings': [], 'facts': {}}
err = lambda t: out['errors'].append(t); warn = lambda t: out['warnings'].append(t); shots = E['shots']


def run(*a):
    r = subprocess.run(a, capture_output=True, text=True); return r.stdout + r.stderr


# ---------- file ----------
j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', video], capture_output=True, text=True).stdout)
v = next(s for s in j['streams'] if s['codec_type'] == 'video'); a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None); dur = float(j['format']['duration'])
out['facts'].update(size=f"{v['width']}x{v['height']}", seconds=round(dur, 2), megabytes=round(int(j['format']['size']) / 1e6, 1), shots=len(shots))
if (v['width'], v['height']) != (1080, 1920): err(f"frame is {v['width']}x{v['height']}, must be 1080x1920")
if v['codec_name'] != 'h264' or v['pix_fmt'] != 'yuv420p': err(f"video is {v['codec_name']} {v['pix_fmt']}, must be h264 yuv420p")
if not a: err('no sound track')
lo, hi = (65, 100) if E.get('format') == 'chain' else (15, 59.5)        # "format": "chain" in edit.json: the long form of format_chain.md
if not lo <= dur <= hi: err(f'{dur:.1f} s long, must be {lo}-{hi} s')
elif dur > 50: warn(f'{dur:.1f} s is long, 30-45 s holds attention better')
if int(j['format']['size']) > 95e6: err('file is over 95 MB, Buffer takes 100 MB at most')

# ---------- sound ----------
r = run('ffmpeg', '-hide_banner', '-i', video, '-af', 'ebur128=peak=true', '-f', 'null', '-'); loud = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); peak = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
out['facts'].update(loudness=loud, true_peak=peak)
if not -15.5 <= loud <= -13: err(f'loudness {loud} LUFS, must be about -14')
if peak > -.8: warn(f'true peak {peak} dB, better below -1')
if seg[0]['start'] > .4: err('the voice starts late')
if dur - seg[-1]['end'] > 1.6: warn(f"{dur - seg[-1]['end']:.1f} s of silence after the last word")
if not E.get('music'): err('no music')
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vn', '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout, 'f4')
gaps = [pcm[int((x['end'] + .05) * 16000):int((y['start'] - .04) * 16000)] for x, y in zip(seg, seg[1:])]; gaps = [20 * np.log10(np.sqrt((g ** 2).mean()) + 1e-9) for g in gaps if len(g) > 1200]
out['facts']['music_in_pauses_db'] = round(float(np.median(gaps)), 1) if gaps else None
if gaps and np.median(gaps) < -48: err(f'the pauses between sentences are silent ({np.median(gaps):.0f} dB): the music is not in the mix')

# ---------- picture ----------
r = run('ffmpeg', '-hide_banner', '-i', video, '-vf', 'blackdetect=d=0.12:pix_th=0.08,freezedetect=n=-55dB:d=0.9', '-an', '-f', 'null', '-')
for s, e in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r): err(f'black picture {s}-{e} s')
for s in re.findall(r'freeze_start: ([\d.]+)', r): err(f'frozen picture from {float(s):.1f} s')
long = [(s['from'], s['to']) for s in shots if s['to'] - s['from'] > 3.6]; short = [s['from'] for s in shots if s['to'] - s['from'] < .7]
if dur / len(shots) > 2.6: warn(f'{dur / len(shots):.1f} s per shot on average, the rule is 2-2.5')
if long: warn('shots longer than 3.5 s: ' + ', '.join(f'{x:.1f}-{y:.1f}' for x, y in long))
if short: warn('shots shorter than 0.7 s at ' + ', '.join(f'{x:.1f}' for x in short))
if shots[0]['to'] > 3.6: warn('the first shot is longer than 3.6 s')
used, again = [], 0.
for s in shots:
    L = (s['to'] - s['from']) * s.get('speed', 1); iv = (s['src'], s['in'], s['in'] + L); over = sum(max(0, min(iv[2], u[2]) - max(iv[1], u[1])) for u in used if u[0] == iv[0]); again += min(1, over / max(L, .01)) * (s['to'] - s['from']); used.append(iv)
out['facts']['reused_footage_percent'] = round(100 * again / dur)
if again / dur > .5: err('more than half of the picture is footage shown twice')
elif again / dur > .3: warn(f'{100 * again / dur:.0f}% of the picture is footage shown twice')
for s in {s['src'] for s in shots}:
    f = os.path.join(P, s); im = cv2.imread(f) if f.lower().endswith(('jpg', 'jpeg', 'png', 'webp')) else None
    h, w = im.shape[:2] if im is not None else (lambda c: (c.get(4), c.get(3)))(cv2.VideoCapture(f)); k = max(1080 / w, 1920 / h)
    if k > 1.75: warn(f'{s} is {int(w)}x{int(h)}, enlarged {k:.1f} times: it will look soft')
c = cv2.VideoCapture(video); ok, f0 = c.read(); cv2.imwrite(os.path.join(Q, 'first_frame.jpg'), f0)
if f0.mean() < 28: err('the first frame is almost black')

# ---------- words on screen ----------
cy = E.get('caption_y', compose.CAP_Y); caps = compose.captions(seg, E.get('highlight', []), shots, E.get('cap_at'))
for s, e, parts in caps:
    t = ''.join(p[0] for p in parts)
    if e - s < .3: warn(f'caption "{t}" stays only {e - s:.2f} s')
if not 1100 <= cy <= 1400: err(f'captions at y={cy}: keep them between 1100 and 1400')
for t, v in E.get('cap_y', {}).items():
    if not 560 <= v <= 1440: err(f'caption "{t}" at y={v}: keep it between 560 and 1440, below lies the YouTube interface')
if not any(h['type'] == 'hook' and h['from'] <= .05 for h in E.get('hud', [])): err('no hook text on the first frame')
for h in E.get('hud', []):
    y = h.get('at') if h['type'] in ('tag', 'line', 'gauge') else h.get('y', compose.HUD_Y); half = 48 if h['type'] in ('tag', 'gauge') else 10 if h['type'] == 'line' else 185
    if y - half < 140 or (h['type'] != 'line' and y + half > 1520): err(f"text \"{h.get('l1', '')} {h.get('l2', '')}\" is under the YouTube interface (y={y})")
    cys = [E.get('cap_y', {}).get(''.join(p[0] for p in parts), cy) for s, e, parts in caps if s < h['to'] - .05 and e > h['from'] + .05]                # a caption may have been moved away from its usual height
    if h['type'] != 'line' and any(abs(y - v) < half + 58 for v in cys): err(f"text \"{h.get('l1', '')}\" overlaps the captions")
    if h['type'] == 'tag' and not 110 <= h['x'] <= 900: err(f"label \"{h['l1']}\" is too close to the edge or under the buttons (x={h['x']})")
    if h['to'] - h['from'] < .8: warn(f"text \"{h.get('l1', '')} {h.get('l2', '')}\" stays only {h['to'] - h['from']:.1f} s")
    if h['to'] > dur + .1: err(f"text \"{h.get('l1', '')}\" runs past the end")

# ---------- rights and publishing data ----------
OKLIC = ('public domain', 'cc0', 'cc by 4', 'cc by 3', 'cc by 2', 'pexels', 'pixabay', 'ai:', 'own', 'adobe stock (free')
for s in sorted({s['src'] for s in shots}):
    q = sources.get(s)
    if not q: err(f'sources.json says nothing about {s}: where is it from and may we use it?'); continue
    lic = q.get('licence', '').lower()
    if not lic.startswith(OKLIC) or re.search(r'\b(sa|nc|nd)\b', lic): err(f"{s}: licence \"{q.get('licence')}\" is not allowed")
    if lic.startswith('cc by') and q.get('credit', '?') not in meta.get('description', ''): err(f'{s}: its credit line is missing from the description')
ai = any(q.get('licence', '').lower().startswith('ai:') for q in sources.values())
if ai and not meta.get('ai'): err('AI footage, but meta.json does not set "ai": true')
d = meta.get('description', ''); m = load(os.path.join('..', '..', 'music.json')) or json.load(open(os.path.join(HERE, '..', 'music.json')))
t = m['tracks'].get(os.path.splitext(os.path.basename(E['music']['file']))[0]) if E.get('music') else None
if not t: err('the music is not from music.json')
elif t['credit'] not in d: err('the music credit is missing from the description, the video would get a copyright claim')
if not meta.get('title'): err('meta.json has no title')
elif len(meta['title']) > 70: warn('the title is longer than 70 characters')
if len(d) > 4500: err('the description is too long')
if len(','.join(meta.get('tags', []))) > 450: err('too many tags')
if not meta.get('facts'): err('meta.json has no "facts": every number in the script needs a source')

# ---------- frames for the reviewer ----------
times = []
for s in shots:
    L = s['to'] - s['from']; times += [(s['from'] + L * k) for k in ((.5,) if L < 1.2 else (.2, .85) if L < 4 else (.12, .5, .9))]
times = [round(x * compose.FPS) / compose.FPS for x in times]
subprocess.run([sys.executable, os.path.join(HERE, 'compose.py'), P, '--clean', '--stills', ','.join(f'{x:.4f}' for x in times)], check=True)
ft = ImageFont.truetype(os.path.join(compose.FONTS, 'BarlowCondensed-600.ttf'), 34)


def sheets(name, frames):
    for k in range(0, len(frames), 10):
        part = frames[k:k + 10]; im = Image.new('RGB', (5 * 432, 2 * 812 if len(part) > 5 else 812), (18, 18, 20)); dr = ImageDraw.Draw(im)
        for i, (t, f) in enumerate(part):
            x, y = i % 5 * 432, i // 5 * 812; im.paste(f.resize((424, 754), Image.LANCZOS), (x + 4, y + 4)); n = next(q for q, s in enumerate(shots, 1) if s['from'] - .001 <= t < s['to'])
            dr.text((x + 12, y + 766), f'{t:.1f} s   shot {n}', (255, 255, 255), font=ft)
        im.save(os.path.join(Q, f'{name}_{k // 10 + 1}.jpg'), quality=88)


cold = []
for t in times:
    f = os.path.join(P, f'clean_{t:04.1f}.jpg')
    if os.path.exists(f): cold.append((t, Image.open(f).convert('RGB')))
sheets('cold', cold); full = []
c = cv2.VideoCapture(video); fps = c.get(cv2.CAP_PROP_FPS); want = {round(t * fps): t for t in times}; i = 0
while True:
    ok, f = c.read()
    if not ok: break
    if i in want: full.append((want[i], Image.fromarray(f[..., ::-1])))
    i += 1
sheets('full', full)
for f in glob.glob(P + '/clean_*.jpg'):
    os.remove(f)
out['narration'] = [f"{s['start']:.1f}-{s['end']:.1f}  {s['text']}" for s in seg]; out['shot_list'] = [f"{n}: {s['from']:.1f}-{s['to']:.1f} s" for n, s in enumerate(shots, 1)]
json.dump(out, open(os.path.join(Q, 'report.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: out[k] for k in ('facts', 'errors', 'warnings')}, indent=1, ensure_ascii=False)); print('frames:', ', '.join(sorted(os.path.basename(f) for f in glob.glob(Q + '/*.jpg'))))
sys.exit(1 if out['errors'] else 0)

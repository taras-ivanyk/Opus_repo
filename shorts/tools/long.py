#!/usr/bin/env python3
"""A horizontal video of 8-10 minutes. Everything is tied to the lines of the script, so a new voice never moves the pictures out of place.

  long.py PROJECT build [--stills]  plan.json + seg.json -> edit.json, chapters.txt, final.mp4; --stills: only one picture per shot (stills_1.jpg ...)
  long.py PROJECT check             technical check of final.mp4 -> qa/report.json, qa/full_1.jpg ... (exit code 1 = errors)

script.txt   one sentence per line, "text|pause" (see tts.py). Lines are counted from 1, without empty lines and # comments.
plan.json    {"music": [{"file": "../../.cache/music/05.mp3", "at": "1", "db": -17}, {"file": "...", "at": "24", "db": -17}],
              "chapters": [{"at": "1", "title": "The idea"}, {"at": "14", "title": "Steel"}, ...],
              "shots":  [{"at": "1", "src": "sea.mp4", "in": 2}, {"at": "3+1.5", "src": "photo.png", "in": 0, "zoom": [1, 1.1]}, ...],
              "hud":    [{"type": "stat", "at": "5+0.8", "for": 2.5, "l1": "SMALL", "l2": "BIG"}, {"type": "tag", "when": "9+1", "for": 2, "l1": "LABEL", "x": 1200, "at": 500}],
              "sfx":    [{"name": "boom", "when": "7", "len": 1, "db": -12}]}
"tail": seconds after the last word, default 2.5 (an end card of YouTube needs 5 to 20).
"ring" of a piece of music: so many seconds it plays on into the next one, default 0 (without it every piece fades out before the next begins: a hole).
"at"/"when" = number of the line, optionally plus seconds. A shot lasts until the next one. In "tag" and "line" at is the height, so the moment is called "when" (allowed everywhere).
All other fields are those of edit.json (README). Frame 1920x1080, no captions: YouTube makes its own subtitles.
"""
import sys, os, re, json, glob, subprocess
os.environ['WIDE'] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
P, cmd = sys.argv[1].rstrip('/'), sys.argv[2]; load = lambda n, d=None: json.load(open(os.path.join(P, n))) if os.path.exists(os.path.join(P, n)) else d
seg = load('seg.json'); FPS = 24


def when(o):
    a = str(o['when'] if 'when' in o else o['at']); m = re.fullmatch(r'(\d+)\s*(?:([+-])\s*([\d.]+))?', a)
    if not m or not 1 <= int(m[1]) <= len(seg):
        raise SystemExit(f'cannot read the moment "{a}", the script has {len(seg)} lines')
    n = int(m[1]); t = 0 if n == 1 and not m[2] else seg[n - 1]['start'] - (.12 if not m[2] else 0); return round(max(0, t + (float(m[3]) * (1 if m[2] == '+' else -1) if m[2] else 0)) * FPS) / FPS


def build():
    G = load('plan.json'); end = round((seg[-1]['end'] + G.get('tail', 2.5)) * FPS) / FPS; S = []
    for s in G['shots']:
        q = {k: v for k, v in s.items() if k not in ('at', 'when')}; q.setdefault('in', 0); q.setdefault('sound_db', None); S.append(dict(q, **{'from': when(s)}))
    if S[0]['from'] != 0: raise SystemExit('the first shot must start at line 1')
    for a, b in zip(S, S[1:] + [{'from': end, 'src': 'the end'}]):
        a['to'] = b['from']
        if a['to'] - a['from'] < .3: raise SystemExit(f"{a['src']} at {a['from']:.1f} s lasts only {a['to'] - a['from']:.2f} s before {b['src']}: wrong order?")
        if not a['src'].lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):      # a clip that is too short would stand still at its end
            d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(P, a['src'])], capture_output=True, text=True).stdout or 0); need = a['in'] + (a['to'] - a['from']) * a.get('speed', 1)
            if d < need - .05: raise SystemExit(f"{a['src']} at {a['from']:.1f} s: has {d:.1f} s, needs {need:.1f} s")
    hud = []
    for h in G.get('hud', []):
        t = when(h); q = {k: v for k, v in h.items() if k not in ('when', 'for')}
        if 'when' not in h: q.pop('at')
        hud.append(dict(q, **{'from': t, 'to': min(end, t + h.get('for', 2.5))}))
    sfx = [dict({k: v for k, v in f.items() if k != 'when'}, at=when(f)) for f in G.get('sfx', [])]; mus = [dict({k: v for k, v in m.items() if k != 'when'}, at=when(m)) for m in G['music']]
    json.dump(dict(shots=S, hud=hud, sfx=sfx, music=mus, cap_off=[[0, 1e6]]), open(os.path.join(P, 'edit.json'), 'w'), indent=1)
    C = [(when(c), c['title']) for c in G.get('chapters', [])]
    if C and (C[0][0] != 0 or len(C) < 3 or any(b[0] - a[0] < 10 for a, b in zip(C, C[1:]))): raise SystemExit('chapters: the first one at line 1, at least three, each 10 s or longer (YouTube rule)')
    open(os.path.join(P, 'chapters.txt'), 'w').write('\n'.join(f'{int(t) // 60}:{int(t) % 60:02d} {n}' for t, n in C) + '\n')
    a = [sys.executable, os.path.join(HERE, 'compose.py'), P]
    if '--stills' in sys.argv:
        T = [round((s['from'] + (s['to'] - s['from']) * .6) * FPS) / FPS for s in S]
        for f in glob.glob(P + '/still*.jpg'): os.remove(f)
        subprocess.run(a + ['--stills', ','.join(f'{t:.4f}' for t in T)], check=True); sheets([(t, f'{t:.1f} s  {s["src"]}', os.path.join(P, f'still_{t:04.1f}.jpg')) for t, s in zip(T, S)], os.path.join(P, 'stills'))
        for f in glob.glob(P + '/still_*.jpg'): os.remove(f)
    else: subprocess.run(a, check=True)
    print(f'{len(S)} shots, {end / 60:.1f} min, {end / len(S):.1f} s per shot')


def sheets(F, name):
    from PIL import Image, ImageDraw, ImageFont
    ft = ImageFont.truetype(os.path.join(HERE, '..', '.cache', 'fonts', 'BarlowCondensed-600.ttf'), 26)
    for k in range(0, len(F), 20):
        im = Image.new('RGB', (4 * 484, 5 * 306), (18, 18, 20)); d = ImageDraw.Draw(im)
        for i, (t, lab, f) in enumerate(F[k:k + 20]):
            if os.path.exists(f): im.paste(Image.open(f).convert('RGB').resize((480, 270)), (i % 4 * 484, i // 4 * 306)); d.text((i % 4 * 484 + 6, i // 4 * 306 + 272), lab, (255, 255, 255), font=ft)
        im.save(f'{name}_{k // 20 + 1}.jpg', quality=85)


def check():
    E, meta, src = load('edit.json'), load('meta.json', {}), load('sources.json', {}); err, warn = [], []; v = os.path.join(P, 'final.mp4'); Q = os.path.join(P, 'qa'); os.makedirs(Q, exist_ok=True)
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', v], capture_output=True, text=True).stdout); s = next(x for x in j['streams'] if x['codec_type'] == 'video'); dur = float(j['format']['duration']); mb = int(j['format']['size']) / 1e6
    if (s['width'], s['height']) != (1920, 1080): err.append(f"frame {s['width']}x{s['height']}")
    if not 420 <= dur <= 870: err.append(f'{dur / 60:.1f} min: must be 7-14.5 (YouTube takes 15 at most from a channel without a confirmed phone)')
    if mb > 480: err.append(f'{mb:.0f} MB: Metricool takes 500 at most')
    r = lambda *f: subprocess.run(['ffmpeg', '-hide_banner', '-i', v, *f, '-f', 'null', '-'], capture_output=True, text=True).stderr
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as p: a, b = p.map(lambda f: r(*f), (('-vn', '-af', 'ebur128=peak=true'), ('-an', '-vf', 'scale=480:-2,blackdetect=d=0.12:pix_th=0.08,freezedetect=n=-55dB:d=1.5')))
    loud = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', a)[-1])
    if not -15.5 <= loud <= -13: err.append(f'loudness {loud}')
    err += [f'black {x}-{y} s' for x, y in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', b)] + [f'frozen from {x} s' for x in re.findall(r'freeze_start: ([\d.]+)', b)]
    S = E['shots']; warn += [f"{x['src']} at {x['from']:.0f} s lasts {x['to'] - x['from']:.0f} s" for x in S if x['to'] - x['from'] > 9]
    used = {}
    for x in S: used[(x['src'], round(x['in']))] = used.get((x['src'], round(x['in'])), 0) + 1
    twice = sum(n - 1 for n in used.values())
    if twice > len(S) * .1: err.append(f'{twice} of {len(S)} shots are repeated')
    d = meta.get('description', ''); M = json.load(open(os.path.join(HERE, '..', 'music.json')))['tracks']
    for m in E['music']:
        t = M.get(os.path.splitext(os.path.basename(m['file']))[0])
        if not t or t['credit'] not in d: err.append(f"music credit missing for {m['file']}")
    for n in sorted({x['src'] for x in S}):
        L = src.get(n, {}).get('licence', '').lower()
        if not L.startswith(('public domain', 'cc0', 'cc by 4', 'cc by 3', 'cc by 2', 'pexels', 'pixabay', 'ai:', 'own')) or re.search(r'\b(sa|nc|nd)\b', L): err.append(f'{n}: licence "{L}"')
        if L.startswith('cc by') and src[n].get('credit', '?') not in d: err.append(f'{n}: credit missing')
        if L.startswith('ai:') and not meta.get('ai'): err.append('AI pictures, but "ai" is not true')
    ch = open(os.path.join(P, 'chapters.txt')).read().strip()
    if ch and ch not in d: err.append('the chapters (chapters.txt) are not in the description')
    if not meta.get('title') or len(meta['title']) > 70: err.append('title missing or longer than 70 characters')
    if len(d) > 4500 or not meta.get('facts'): err.append('description too long, or no facts with sources')
    for f in glob.glob(Q + '/*.jpg'): os.remove(f)
    T = [x['from'] + (x['to'] - x['from']) * .7 for x in S]

    def grab(k):
        f = os.path.join(Q, f'g{k:03d}.jpg'); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{T[k]:.2f}', '-i', v, '-frames:v', '1', '-vf', 'scale=480:270', f]); return T[k], f"{int(T[k]) // 60}:{int(T[k]) % 60:02d}  shot {k + 1}", f
    with ThreadPoolExecutor(4) as p: F = list(p.map(grab, range(len(T))))
    sheets(F, os.path.join(Q, 'full'))
    for f in glob.glob(Q + '/g*.jpg'): os.remove(f)
    R = dict(minutes=round(dur / 60, 2), megabytes=round(mb), loudness=loud, shots=len(S), errors=err, warnings=warn, narration=[f"{int(x['start']) // 60}:{int(x['start']) % 60:02d} {x['text']}" for x in seg]); json.dump(R, open(os.path.join(Q, 'report.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in R.items() if k != 'narration'}, indent=1, ensure_ascii=False)); sys.exit(1 if err else 0)


{'build': build, 'check': check}[cmd]()

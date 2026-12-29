#!/usr/bin/env python3
"""Real 4K stock footage from Pexels (Pexels licence: free, also for commercial use, no credit needed). No API key: ids come from a web search.

  1. web search "pexels video SUBJECT" limited to pexels.com -> the number at the end of a video address is its id
  2. pexels.py sheet OUT.jpg ID ID ...        three frames of each clip, its biggest file and length ("nothing": uploads after about 2024 have other file names)
  3. pexels.py cut ID START SECONDS OUT.mp4   cut a piece out of the biggest file without downloading it (at most 4K)
     pexels.py times ID OUT.jpg [step]        contact sheet with exact seconds
     pexels.py sound ID START SECONDS OUT.wav  only the sound of a clip (surf, engine, falling rock), when it has any
Not allowed: recognisable people in a bad light, brand names, selling the clip unchanged.
"""
import sys, os, re, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor

SIZES = [(3840, 2160), (2160, 3840), (4096, 2160), (2160, 4096), (2560, 1440), (1440, 2560), (2732, 1440), (1440, 2732), (1920, 1080), (1080, 1920), (2048, 1080), (1080, 2048), (1280, 720), (720, 1280), (3840, 1920), (3840, 1634), (2880, 2160), (2720, 1530)]
RATES = (24, 25, 30, 50, 60); UA = {'User-Agent': 'Mozilla/5.0 shorts-footage'}; FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.cache', 'fonts', 'BarlowCondensed-600.ttf')


def head(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={**UA, 'Range': 'bytes=0-1'}), timeout=20) as r:
            return u, int(r.headers.get('Content-Range', '/0').split('/')[-1])
    except Exception:
        return None


def find(i):
    U = [f"https://videos.pexels.com/video-files/{i}/{i}-{q}_{w}_{h}_{f}fps.mp4" for w, h in SIZES for q in (('uhd', 'hd') if max(w, h) in (2560, 2732) else ('uhd',) if max(w, h) > 2100 else ('hd',)) for f in RATES]
    with ThreadPoolExecutor(16) as p:
        return [x for x in p.map(head, U) if x]


def size(u):
    w, h, f = re.search(r'_(\d+)_(\d+)_(\d+)fps', u).groups(); return int(w), int(h), int(f)


def env():
    ca = os.environ.get('SSL_CERT_FILE', '/root/.ccr/ca-bundle.crt')
    return dict(os.environ, http_proxy=os.environ.get('HTTPS_PROXY', '')), (['-tls_verify', '1', '-ca_file', ca] if os.path.exists(ca) else []) + ['-user_agent', UA['User-Agent']]


def ff(before, url, after):
    e, tls = env(); return subprocess.run(['ffmpeg', '-y', '-v', 'error', *tls, *before, '-i', url, *after], env=e, capture_output=True, text=True)


def seconds(u):
    e, tls = env(); r = subprocess.run(['ffprobe', '-v', 'error', *tls, '-show_entries', 'format=duration', '-of', 'csv=p=0', u], env=e, capture_output=True, text=True).stdout.strip(); return float(r or 0)


def label(text):
    return f"drawtext=fontfile={FONT}:text='{text}':x=8:y=6:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.65"


def row(job):
    i, k = job; r = find(i)
    if not r:
        return f'{i} nothing', None
    big = r[0][0]; small = min(r, key=lambda x: x[1])[0]; d = seconds(small); w, h, f = size(big); o = []
    for n, q in enumerate((.08, .5, .9)):
        p = f'/tmp/px_{os.getpid()}_{k}_{n}.jpg'; ff(['-ss', f'{d * q:.2f}'], small, ['-frames:v', '1', '-vf', 'scale=400:400:force_original_aspect_ratio=decrease,pad=400:400:(ow-iw)/2:(oh-ih)/2' + (',' + label(f'{i}  {w}x{h}  {f}fps  {d:.0f}s') if n == 0 else ''), p]); o.append(p)
    return f'{i} {w}x{h} {f}fps {d:.1f}s {r[0][1] / 1e6:.0f}MB', o


if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]
    if c == 'sheet':
        with ThreadPoolExecutor(4) as p:
            R = list(p.map(row, [(i, k) for k, i in enumerate(a[1:])]))
        for t, _ in R:
            print(t)
        P = [x for _, o in R if o for x in o if os.path.exists(x)]
        if P:
            for n, x in enumerate(P):
                os.replace(x, f'/tmp/pxs_{os.getpid()}_{n:03d}.jpg')
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'/tmp/pxs_{os.getpid()}_%03d.jpg', '-vf', f'tile=6x{(len(P) + 5) // 6}', '-frames:v', '1', '-q:v', '4', a[0]])
            for n in range(len(P)):
                os.remove(f'/tmp/pxs_{os.getpid()}_{n:03d}.jpg')
    elif c == 'times':
        u = min(find(a[0]), key=lambda x: x[1])[0]; st = float(a[2]) if len(a) > 2 else 2.0; d = seconds(u); n = int(d / st) + 1
        ff([], u, ['-vf', f"fps={1 / st}:start_time=0:round=near,scale=300:-2,drawtext=fontfile={FONT}:text='%{{pts\\:flt}}':x=6:y=4:fontsize=24:fontcolor=yellow:box=1:boxcolor=black@0.65,tile=6x{(n + 5) // 6}", '-frames:v', '1', '-q:v', '4', a[1]]); print(u, f'{d:.1f} s')
    elif c == 'sound':
        u = min(find(a[0]), key=lambda x: x[1])[0]; r = ff(['-ss', a[1]], u, ['-t', a[2], '-vn', '-ac', '2', '-ar', '48000', a[3]]); print(r.stderr.strip()[:200] or a[3])
        v = subprocess.run(['ffmpeg', '-hide_banner', '-i', a[3], '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
        if 'max_volume: -91' in v or 'max_volume' not in v:                               # most clips carry an empty sound track
            os.remove(a[3]); raise SystemExit('this clip has no sound: use surf, rocks or wind of compose.py')
    elif c == 'cut':
        u = find(a[0])[0][0]; w, h, f = size(u); r = ff(['-ss', a[1]], u, ['-t', a[2], '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', a[3]]); print(r.stderr.strip() or a[3], f'{w}x{h} {f}fps from {u}')
    else:
        raise SystemExit(__doc__)

#!/usr/bin/env python3
"""One contact sheet from anything, so that one look replaces many: pictures, folders, videos on disk or on the web, all mixed.

  look.py OUT.jpg [--w 320] [--cols 6] ITEM ITEM ...
     picture.png   'folder/*.jpg'   one tile each
     film.mp4                       eight moments spread over the whole length
     film.mp4@1.5,3,7               exactly these seconds
     film.mp4@/2                    every two seconds
     https://.../clip.mov@/4        works without downloading the file
Every tile carries the name and the second. At most 60 tiles; prints size, frame rate and length of every video.
"""
import sys, os, re, glob, subprocess
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np

CA = os.environ.get('SSL_CERT_FILE', '/root/.ccr/ca-bundle.crt')
TLS = ['-tls_verify', '1', '-ca_file', CA] if os.path.exists(CA) else []
ENV = dict(os.environ, http_proxy=os.environ.get('HTTPS_PROXY', ''))
VIDEO = re.compile(r'\.(mp4|mov|webm|mkv|ogv|m4v)(\?|$)', re.I)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, env=ENV)


def tls(src):
    return TLS if src.startswith('https') else []


def probe(src):
    r = run(['ffprobe', '-v', 'error', *tls(src), '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate:format=duration', '-of', 'default=nw=1:nk=1', src])
    v = r.stdout.decode().split()
    if len(v) < 4:
        raise SystemExit(f'cannot read {src[:90]}: {r.stderr.decode().strip()[:160]}')
    a, b = v[2].split('/')
    return int(v[0]), int(v[1]), float(a) / float(b or 1), float(v[3])


def frame(job):
    src, t = job
    if t is None:
        return cv2.imread(src)
    r = run(['ffmpeg', '-v', 'error', *tls(src), '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', "scale='min(960,iw)':-2", '-c:v', 'mjpeg', '-q:v', '3', '-f', 'image2pipe', '-'])
    return cv2.imdecode(np.frombuffer(r.stdout, 'u1'), 1) if r.stdout else None


def name(src):
    n = os.path.basename(src.split('?')[0]); m = re.search(r'_F_(\d+)_', n)
    return m.group(1) if m else n[-26:]


def main():
    a = sys.argv[1:]; opt = {'--w': 320, '--cols': 6}
    for k in opt:
        if k in a:
            i = a.index(k); opt[k] = int(a[i + 1]); del a[i:i + 2]
    if len(a) < 2:
        raise SystemExit(__doc__)
    out, jobs, names = a[0], [], []
    for it in a[1:]:
        src, _, when = it.rpartition('@') if re.search(r'@(/?[\d.]+)(,[\d.]+)*$', it) else (it, '', '')
        if VIDEO.search(src):
            w, h, f, d = probe(src); print(f'{name(src)}  {w}x{h}  {f:.0f} fps  {d:.1f} s')
            ts = np.arange(0, d, float(when[1:])) if when.startswith('/') else [float(x) for x in when.split(',')] if when else [d * (k + .5) / 8 for k in range(8)]
            jobs += [(src, min(float(t), max(0, d - .1))) for t in ts]; names += [f'{name(src)}  {t:.1f}' for t in ts]
        else:
            fs = sorted(glob.glob(src)) or [src]; jobs += [(f, None) for f in fs]; names += [name(f) for f in fs]
    if len(jobs) > 60:
        print(f'{len(jobs)} tiles, only the first 60 are shown'); jobs, names = jobs[:60], names[:60]
    with ThreadPoolExecutor(4) as p:
        ims = list(p.map(frame, jobs))
    W, C = opt['--w'], min(opt['--cols'], len(jobs)); T = []
    for im, n in zip(ims, names):
        if im is None:
            im = np.zeros((90, 160, 3), 'u1'); n += ' ?'
        s = min(W / im.shape[1], 1.35 * W / im.shape[0]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        k = W / 560; (tw, th), _ = cv2.getTextSize(n, 0, k, 1); cv2.rectangle(im, (0, 0), (tw + 8, th + 9), (0, 0, 0), -1)
        cv2.putText(im, n, (4, th + 4), 0, k, (60, 235, 255), 1, cv2.LINE_AA); T.append(im)
    rows = [T[i:i + C] for i in range(0, len(T), C)]; R = []
    for r in rows:
        H = max(x.shape[0] for x in r); R.append(np.hstack([cv2.copyMakeBorder(x, 0, H - x.shape[0], 0, W - x.shape[1], cv2.BORDER_CONSTANT) for x in r] + [np.zeros((H, W, 3), 'u1')] * (C - len(r))))
    s = np.vstack(R); cv2.imwrite(out, s, [cv2.IMWRITE_JPEG_QUALITY, 82]); print(f'{out}  {s.shape[1]}x{s.shape[0]}  {len(T)} tiles')


if __name__ == '__main__':
    main()

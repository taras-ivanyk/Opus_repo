#!/usr/bin/env python3
"""Cuts pieces out of any video, on disk or on the web, several in one call, without downloading the whole file (at most 4K, no sound).

  cut.py 'SOURCE@START+SECONDS=OUT.mp4' ['SOURCE@START+SECONDS=OUT.mp4' ...]

SOURCE: a file, or an https link from Wikimedia Commons, NASA or Adobe Stock (licensed with the connector, the link lives one hour).
Prints size, frame rate and length of every piece. Pexels clips: pexels.py cut (it finds the biggest file by the id).
"""
import sys, os, re
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look import run, tls, probe


def cut(job):
    m = re.fullmatch(r'(.+)@([\d.]+)\+([\d.]+)=([^=@]+\.mp4)', job, re.S)
    if not m:
        return f'not understood: {job[:80]}'
    src, a, n, out = m.groups(); w, h, f, d = probe(src)
    if float(a) + float(n) > d + .05:
        return f'{out}: the clip is only {d:.1f} s long'
    sc = ['-vf', 'scale=3840:-2' if w >= h else 'scale=-2:3840'] if max(w, h) > 3840 else []
    r = run(['ffmpeg', '-y', '-v', 'error', *tls(src), '-ss', a, '-i', src, '-t', n, '-an', *sc, '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out])
    if r.returncode or not os.path.exists(out):
        return f'{out}: {r.stderr.decode().strip()[:200]}'
    w, h, f, d = probe(out); return f'{out}  {w}x{h}  {f:.0f} fps  {d:.1f} s'


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        raise SystemExit(__doc__)
    with ThreadPoolExecutor(2) as p:
        for t in p.map(cut, sys.argv[1:]):
            print(t)

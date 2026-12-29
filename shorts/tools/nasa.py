#!/usr/bin/env python3
"""NASA image and video library: real footage, public domain (no NASA logo as a brand, no recognisable faces).

  nasa.py search "helicopter mountain" [video|image] [page]   what exists
  nasa.py sheet NASA_ID OUT.jpg [step] [start] [end]           contact sheet with exact seconds (step 3 by default)
  nasa.py cut NASA_ID START SECONDS OUT.mp4                    cut a piece out of the 4K original without downloading it
  nasa.py get NASA_ID FOLDER                                   download a photo
Cut boundaries inside a clip: nasa.py scenes NASA_ID
"""
import sys, os, json, re, subprocess, urllib.request, urllib.parse

UA = {'User-Agent': 'shorts-footage/1.0'}; HERE = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(HERE, '..', '.cache', 'fonts', 'BarlowCondensed-600.ttf')
js = lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
quote = lambda u: urllib.parse.quote(urllib.parse.unquote(u.replace('http://', 'https://')), safe=':/~')


def files(nid):
    return [quote(i['href']) for i in js('https://images-api.nasa.gov/asset/' + urllib.parse.quote(nid))['collection']['items']]


def pick(nid, sizes):
    f = [x for x in files(nid) if x.lower().endswith(('.mp4', '.mov'))]
    return next(x for s in sizes for x in f if f'~{s}.' in x)


def ff(url, before, after):
    env = dict(os.environ, http_proxy=os.environ.get('HTTPS_PROXY', '')); ca = os.environ.get('SSL_CERT_FILE', '/root/.ccr/ca-bundle.crt')
    tls = ['-tls_verify', '1', '-ca_file', ca] if os.path.exists(ca) else []
    return subprocess.run(['ffmpeg', '-y', '-hide_banner', '-v', 'info' if '-f' in after and 'null' in after else 'error', *tls, *before, '-i', url, *after], env=env, capture_output=True, text=True)


c, a = sys.argv[1], sys.argv[2:]
if c == 'search':
    d = js('https://images-api.nasa.gov/search?' + urllib.parse.urlencode({'q': a[0], 'media_type': a[1] if len(a) > 1 else 'video', 'page': a[2] if len(a) > 2 else 1, 'page_size': 40}))['collection']
    print(d['metadata'].get('total_hits'), 'found')
    for i in d['items']:
        x = i['data'][0]; print(f"{x['nasa_id']} | {x['title'][:80]} | {x['date_created'][:10]} | {re.sub(r'\s+', ' ', x.get('description', ''))[:110]}")
elif c == 'sheet':
    step = float(a[2]) if len(a) > 2 else 3; t0 = float(a[3]) if len(a) > 3 else 0; t1 = float(a[4]) if len(a) > 4 else t0 + step * 48; u = pick(a[0], ('small', 'medium', 'mobile', 'large', 'orig'))
    vf = f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{step})',drawtext=fontfile={FONT}:text='%{{pts}}':x=8:y=6:fontsize=h/8:fontcolor=yellow:box=1:boxcolor=black@0.6,scale=320:-2,tile=6x8"
    r = ff(u, ['-copyts', '-ss', str(t0), '-to', str(t1)], ['-vf', vf, '-frames:v', '1', '-vsync', '0', '-q:v', '4', a[1]]); print(r.stderr[-400:] or a[1])
elif c == 'scenes':
    r = ff(pick(a[0], ('mobile', 'small', 'medium', 'orig')), [], ['-vf', "select='gt(scene,0.22)',showinfo", '-an', '-f', 'null', '-']); print(' '.join(re.findall(r'pts_time:([\d.]+)', r.stderr)))
elif c == 'cut':
    r = ff(pick(a[0], ('orig', 'large', 'medium')), ['-ss', a[1]], ['-t', a[2], '-an', '-vf', 'scale=-2:1920', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', a[3]]); print(r.stderr[-400:] or a[3])
elif c == 'get':
    f = [x for x in files(a[0]) if x.lower().endswith(('.jpg', '.jpeg', '.png'))]; u = next((x for s in ('orig', 'large', 'medium') for x in f if f'~{s}.' in x), f[0]); os.makedirs(a[1], exist_ok=True); o = os.path.join(a[1], re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.unquote(u.split('/')[-1])))
    open(o, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()); print(o, round(os.path.getsize(o) / 1e6, 1), 'MB')
else:
    sys.exit(__doc__)

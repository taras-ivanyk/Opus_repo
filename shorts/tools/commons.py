#!/usr/bin/env python3
"""Real footage and photos from Wikimedia Commons, several searches in one call, one sheet. Only licences we may use: public domain, CC0, CC BY.

  commons.py OUT.jpg video|photo 'floating bridge storm' ['hood canal bridge' ...]

Every tile has a number; the printed line with the same number has title, licence, length and link. Then: look.py for more moments of one clip, cut.py for a piece.
CC BY needs the credit (author, title, licence) in the description. The server answers only a few searches a minute and says itself how long to wait; a search made once is kept in .cache/commons and costs nothing the second time.
"""
import sys, os, io, json, time, hashlib, urllib.request, urllib.parse, urllib.error
from PIL import Image, ImageDraw

UA = {'User-Agent': 'shorts-footage/1.0 (generic client)'}


KEEP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.cache', 'commons')


def get(u):
    f = os.path.join(KEEP, hashlib.sha1(u.encode()).hexdigest())
    if os.path.exists(f):
        return open(f, 'rb').read()
    for k in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read(); os.makedirs(KEEP, exist_ok=True); open(f, 'wb').write(b); return b
        except urllib.error.HTTPError as e:
            err = e; time.sleep(min(60, int(e.headers.get('retry-after') or 5) + 2) if e.code == 429 else 3)
            if e.code not in (429, 500, 502, 503, 504):
                break
        except Exception as e:
            err = e; time.sleep(5)
    print('no answer:', err, u[:90], flush=True); return b''


def search(u):                                                 # the answer can also be a polite "too busy": then the same question again a little later
    for k in range(4):
        d = json.loads(get(u) or b'{}')
        if 'error' not in d:
            return d.get('query', {}).get('pages', {}).values()
        os.remove(os.path.join(KEEP, hashlib.sha1(u.encode()).hexdigest())); print('server:', d['error'].get('info', '')[:80], flush=True); time.sleep(12)
    return []


def main():
    if len(sys.argv) < 4 or sys.argv[2] not in ('video', 'photo'):
        raise SystemExit(__doc__)
    out, kind, *Q = sys.argv[1:]; seen = {}
    for n, q in enumerate(Q):
        time.sleep(3 if n else 0); s = q + (' filetype:video' if kind == 'video' else ' filetype:bitmap fileres:>1500')
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', format='json', generator='search', gsrsearch=s, gsrnamespace=6, gsrlimit=20, prop='imageinfo', iiprop='url|size|extmetadata|dimensions', iiurlwidth=330))
        for p in sorted(search(u), key=lambda p: p['index']):
            i = p['imageinfo'][0]; m = i.get('extmetadata', {}); l = m.get('LicenseShortName', {}).get('value', '?')
            if any(x in l for x in ('SA', 'GFDL', 'NC', 'ND', '?')) or p['title'] in seen:
                continue
            seen[p['title']] = (i, l, m.get('Artist', {}).get('value', ''))
    L = list(seen.items())[:48]; T = []
    for n, (t, (i, l, who)) in enumerate(L):
        try:
            im = Image.open(io.BytesIO(get(i['thumburl'].replace('//thumb.wikimedia.org/', '//upload.wikimedia.org/')))).convert('RGB')
        except Exception:
            im = Image.new('RGB', (300, 200))
        im.thumbnail((300, 280)); c = Image.new('RGB', (300, 304)); c.paste(im, (0, 22)); d = i.get('duration') or 0
        ImageDraw.Draw(c).text((4, 3), f"#{n}  {i['width']}x{i['height']}  {d:.0f} s" if d else f"#{n}  {i['width']}x{i['height']}", fill='yellow', font_size=15); T.append(c)
        a = ' '.join(''.join(x if x not in '<>' else ' ' for x in __import__('re').sub(r'<[^>]+>', ' ', who)).split())[:60]
        print(f"#{n} {t[5:]} | {l} | {a} | {d:.0f} s | {i['url']}")
    if not T:
        raise SystemExit('nothing with a usable licence')
    s = Image.new('RGB', (6 * 300, (len(T) + 5) // 6 * 304))
    for n, c in enumerate(T):
        s.paste(c, (n % 6 * 300, n // 6 * 304))
    s.save(out, quality=82); print(out, f'{len(T)} results')


if __name__ == '__main__':
    main()

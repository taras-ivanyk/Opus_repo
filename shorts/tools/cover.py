#!/usr/bin/env python3
"""Cover (thumbnail) of a film from one clean picture, at most one cut-out figure and two to four big words.

  cover.py SPEC.json [SPEC.json ...]      each spec writes its "out"; paths count from the folder of the spec
  spec: {"out": "cover.jpg", "size": [1080, 1920],
         "bg": [{"src": "opener.mp4", "t": 0.3, "box": [0, 0, 1080, 1920], "zoom": 1.1, "px": .5, "py": .5, "light": 1.05, "contrast": 1.1, "color": 1.2, "clean": [[600, 890, 120, 120]]}],
         "cut": [{"src": "man.png", "x": 540, "y": 1050, "h": 700, "angle": 0, "white": true}],
         "text": [{"t": "NO BOTTOM", "y": 420, "w": 940, "color": "y"}], "badge": {"t": "VS", "x": 540, "y": 960, "r": 110}}
  text: w = width of the line in pixels (the size follows), y = its upper edge, x = middle (default: middle of the picture)
Rules: the idea must be readable at 150 pixels width; words say what the title does not; nothing important in the lowest quarter (YouTube writes there) or above 15 percent.
"""
import sys, os, json, math
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); FONTS = os.environ.get('SHORTS_FONTS', os.path.join(HERE, '..', '.cache', 'fonts'))
COL = {'w': (255, 255, 255), 'y': (255, 211, 50), 'r': (255, 70, 50)}


def picture(f, t=0):
    if f.lower().endswith(('.mp4', '.mov', '.webm', '.ogv', '.mkv')):
        c = cv2.VideoCapture(f); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, a = c.read()
        if not ok: raise SystemExit(f'no frame at {t} in {f}')
        return Image.fromarray(a[..., ::-1])
    return Image.open(f).convert('RGB')


def fill(im, w, h, zoom=1, px=.5, py=.5):
    k = max(w / im.width, h / im.height) * zoom; im = im.resize((math.ceil(im.width * k), math.ceil(im.height * k)), Image.LANCZOS)
    x = int((im.width - w) * px); y = int((im.height - h) * py); return im.crop((x, y, x + w, y + h))


def words(c, t, y, w=None, size=None, color='w', x=None):
    f = lambda s: ImageFont.truetype(os.path.join(FONTS, 'BarlowCondensed-800.ttf'), int(s))
    if not size: size = 200 * w / f(200).getlength(t)
    g = f(size); l, a, r, b = g.getbbox(t); x = (c.width / 2 if x is None else x) - (l + r) / 2; y = y - a; s = max(4, int(size * .055))
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).text((x, y + size * .03), t, font=g, fill=255, stroke_width=s * 2, stroke_fill=255)
    c.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(size * .07)).point(lambda v: int(v * .75)))
    ImageDraw.Draw(c).text((x, y), t, font=g, fill=COL[color], stroke_width=s, stroke_fill=(12, 12, 16)); return y + b


def make(spec):
    s = json.load(open(spec)); d = os.path.dirname(os.path.abspath(spec)); W, H = s.get('size', (1080, 1920)); c = Image.new('RGB', (W, H)); at = lambda f: f if os.path.isabs(f) else os.path.join(d, f)
    for b in s['bg']:
        x0, y0, x1, y1 = b.get('box', (0, 0, W, H)); im = fill(picture(at(b['src']), b.get('t', 0)), x1 - x0, y1 - y0, b.get('zoom', 1), b.get('px', .5), b.get('py', .5))
        for E, k in ((ImageEnhance.Brightness, 'light'), (ImageEnhance.Contrast, 'contrast'), (ImageEnhance.Color, 'color')):
            im = E(im).enhance(b.get(k, 1))
        if b.get('clean'):                                      # [x, y, rx, ry] in the box: a thing that must go, filled from its surroundings
            a = np.asarray(im)[..., ::-1].copy(); m = np.zeros(a.shape[:2], 'u1')
            for q in b['clean']: cv2.ellipse(m, (q[0], q[1]), (q[2], q[3]), 0, 0, 360, 255, -1)
            im = Image.fromarray(cv2.inpaint(a, m, 12, cv2.INPAINT_TELEA)[..., ::-1])
        c.paste(im, (x0, y0))
    for q in s.get('cut', []):
        im = Image.open(at(q['src'])).convert('RGBA'); im = im.crop(im.getchannel('A').getbbox()); im = im.resize((int(im.width * q['h'] / im.height), q['h']), Image.LANCZOS).rotate(q.get('angle', 0), Image.BICUBIC, expand=True)
        if q.get('white'):                                      # a red suit becomes a white one: take the brightest channel
            a = np.asarray(im).astype('f4'); v = a[..., :3].max(-1); sat = (v - a[..., :3].min(-1)) / (v + 1); k = np.clip(sat * 2.2, 0, 1)[..., None]; a[..., :3] = a[..., :3] * (1 - k) + np.clip(v * 1.25, 0, 255)[..., None] * k; im = Image.fromarray(a.clip(0, 255).astype('u1'), 'RGBA')
        X = int(q['x'] - im.width / 2); Y = int(q['y'] - im.height / 2); sh = Image.new('L', (W, H), 0); sh.paste(im.getchannel('A'), (X + 14, Y + 24))
        c.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .55))); c.paste(im, (X, Y), im)
    yy, xx = np.mgrid[0:H, 0:W]; g = 1 - s.get('dark', .35) * np.clip(np.hypot((xx - W / 2) / W, (yy - H / 2) / H) - .35, 0, 1) * 2; c = Image.fromarray((np.asarray(c) * g[..., None]).clip(0, 255).astype('u1'))
    for t in s.get('text', []):
        words(c, t['t'], t['y'], t.get('w'), t.get('size'), t.get('color', 'w'), t.get('x'))
    if 'badge' in s:
        b = s['badge']; D = ImageDraw.Draw(c); r = b['r']; D.ellipse((b['x'] - r, b['y'] - r, b['x'] + r, b['y'] + r), fill=(12, 12, 16), outline=(255, 255, 255), width=10)
        f = ImageFont.truetype(os.path.join(FONTS, 'BarlowCondensed-800.ttf'), int(r * 1.15)); l, a, q, e = f.getbbox(b['t']); D.text((b['x'] - (l + q) / 2, b['y'] - (a + e) / 2), b['t'], font=f, fill=(255, 255, 255))
    c.save(at(s['out']), quality=93); print(at(s['out']), c.size)


if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    for p in sys.argv[1:]: make(p)

#!/usr/bin/env python3
"""Assemble a vertical Short from footage, narration, licensed music and captions.

  compose.py PROJECT                 -> PROJECT/final.mp4 + PROJECT/sheet.jpg
  compose.py PROJECT --stills 1,5.5  -> PROJECT/still_01.0.jpg ... (fast preview)
  compose.py PROJECT --stills 1,5.5 --clean -> PROJECT/clean_01.0.jpg ... (no words, for the cold look)

PROJECT/edit.json    shots, on-screen text, music (format: shorts/README.md)
PROJECT/voice.wav    narration, PROJECT/seg.json its timed sentences (made by tts.py)
"""
import sys, os, json, hashlib, subprocess
from concurrent.futures import ProcessPoolExecutor
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WIDE = os.environ.get('WIDE') == '1'                       # set by long.py: a horizontal video of several minutes
W, H, FPS = (1920, 1080, 24) if WIDE else (1080, 1920, 24)
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get('SHORTS_FONTS', os.path.join(HERE, '..', '.cache', 'fonts'))
ACC = {'yellow': (255, 214, 64), 'red': (255, 86, 64), 'blue': (110, 205, 255), 'green': (140, 230, 130),
       'orange': (255, 160, 70), 'white': (255, 255, 255)}
CAP_Y, CAP_W, HUD_Y = (960, 1300, 240) if WIDE else (1330, 820, 330)          # inside the area the YouTube buttons never cover


def font(weight, size):
    return ImageFont.truetype(os.path.join(FONTS, f'BarlowCondensed-{weight}.ttf'), int(size))


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def back(x):
    x = min(1, max(0, x)); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2


# ---------- text ----------
_cache = {}


def text_layer(parts, size, weight=800, maxw=960, stroke=0, shadow=16):
    """parts: [(text, rgb), ...] on one line -> RGBA array (premultiplied float) and its size"""
    key = (tuple(parts), size, weight, maxw, stroke, shadow)
    if key in _cache:
        return _cache[key]
    f = font(weight, size); total = sum(f.getlength(t) for t, _ in parts)
    if total > maxw:
        size = size * maxw / total; f = font(weight, size); total = sum(f.getlength(t) for t, _ in parts)
    pad = 60; w, h = int(total) + 2 * pad, int(size * 1.25) + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if shadow:
        s = Image.new('L', (w, h), 0); ImageDraw.Draw(s).text((pad, pad), ''.join(t for t, _ in parts), 235, font=f, stroke_width=6, stroke_fill=235)
        s = s.filter(ImageFilter.GaussianBlur(shadow)); im.paste((0, 0, 0, 255), (0, 6), s)
    d = ImageDraw.Draw(im); x = pad
    if stroke:
        d.text((pad, pad), ''.join(t for t, _ in parts), (12, 14, 18, 255), font=f, stroke_width=stroke, stroke_fill=(12, 14, 18, 255))
    for t, c in parts:
        d.text((x, pad), t, c + (255,), font=f); x += f.getlength(t)
    a = np.asarray(im).astype('f4') / 255; a[..., :3] *= a[..., 3:]
    _cache[key] = a[..., [2, 1, 0, 3]]
    return _cache[key]


def paste(img, layer, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0:
        return
    if abs(scale - 1) > 1e-3:
        layer = cv2.resize(layer, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = layer.shape[:2]; x, y = int(round(cx - w / 2)), int(round(cy - h / 2))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    l = layer[y0 - y:y1 - y, x0 - x:x1 - x]; r = img[y0:y1, x0:x1]
    r *= 1 - l[..., 3:] * alpha; r += l[..., :3] * 255 * alpha


def captions(seg, hl, shots=(), at=None):
    """Split narration into short groups with approximate timing inside every sentence."""
    out = []; hl = {w.lower() for w in hl}
    for s in seg:
        groups, cur = [], []
        for w in s['text'].split():
            if cur and len(' '.join(cur + [w])) > 21:
                groups.append(cur); cur = []
            cur.append(w)
            if w[-1] in '.,:?!':
                groups.append(cur); cur = []
        if cur:
            groups.append(cur)
        # no orphan words: join a very short last group back when it fits
        i = 1
        while i < len(groups):
            a, b = groups[i - 1], groups[i]
            if len(b) == 1 and len(' '.join(a + b)) <= 24 and a[-1][-1] not in '.?!':
                groups[i - 1] = a + b; del groups[i]
            else:
                i += 1
        n = sum(len(' '.join(g)) + 2 for g in groups); t = s['start']
        for g in groups:
            d = (s['end'] - s['start']) * (len(' '.join(g)) + 2) / n
            parts = [(w + (' ' if k < len(g) - 1 else ''), ACC['yellow'] if w.strip('.,:?!').lower() in hl else ACC['white']) for k, w in enumerate(g)]
            out.append([t, t + d, tuple(parts)]); t += d
    for i, c in enumerate(out):                             # "cap_at": {"water snap.": 28.1} in edit.json moves one caption to the exact moment of its word
        for text, when in (at or {}).items():
            if ''.join(p[0] for p in c[2]) == text:
                c[0] = when
                if i:
                    out[i - 1][1] = min(out[i - 1][1], when)
    cuts = [s['from'] for s in shots][1:]
    for a, b in zip(out, out[1:]):
        e = a[1]; a[1] = b[0] if b[0] - a[1] < .6 else a[1] + .25
        if ''.join(p[0] for p in a[2])[-1] in '.?!':        # the end of a sentence does not hang over the next shot
            a[1] = min([a[1]] + [x for x in cuts if e - .04 <= x < a[1]])
    out[-1][1] += .45
    return out


# ---------- picture ----------
def color(img, m):
    return np.clip(img @ np.asarray(m, 'f4').T, 0, 255)


def grade(img, name, k, box=None):
    """img float BGR 0..255, k strength 0..1, box = [x0,y0,x1,y1] in 0..1 limits the effect"""
    if name == 'none' or k <= 0:
        return img
    g = img @ np.array([.114, .587, .299], 'f4')
    if name == 'dead':
        o = g[..., None] * np.array([.92, .90, .88], 'f4') * .82
    elif name == 'storm':
        o = (img * .45 + g[..., None] * .55) * np.array([.86, .74, .66], 'f4'); o = 255 * (o / 255) ** 1.12
    elif name == 'cold':
        o = img * np.array([1.08, .96, .86], 'f4')
    elif name == 'deep':                                    # darker, more contrast: for bright space pictures
        o = 255 * (img / 255) ** 1.75
    elif name == 'warm':
        o = img * np.array([.88, .99, 1.08], 'f4')
    elif name == 'brown':                                   # living green turns into dry rust
        green = np.clip((img[..., 1] - np.maximum(img[..., 0], img[..., 2])) / 14, 0, 1); dark = np.clip((96 - g) / 34, 0, 1)
        m = cv2.GaussianBlur(np.clip(green + dark, 0, 1), (0, 0), 2.5)[..., None]
        rust = np.stack([g * .55, g * 1.05, g * 1.95], -1) + np.array([10, 26, 58], 'f4'); o = img * (1 - m) + rust * m
    else:
        raise SystemExit(f'unknown grade {name}')
    if box:
        q = np.zeros((H, W), 'f4'); q[int(box[1] * H):int(box[3] * H), int(box[0] * W):int(box[2] * W)] = 1
        k = k * cv2.blur(cv2.blur(q, (121, 121)), (121, 121))[..., None]
    return img * (1 - k) + np.clip(o, 0, 255) * k


_rain = None


def rain(img, t, k):
    global _rain
    if _rain is None:
        rng = np.random.default_rng(7); _rain = []
        for n, ln, th, v in ((2600, 26, 1, 1500), (900, 54, 1, 2300), (90, 150, 2, 3300)):
            L = np.zeros((H, W + 200), 'f4')
            for _ in range(n):
                x, y = int(rng.integers(0, W + 200)), int(rng.integers(0, H)); q = float(rng.uniform(.35, 1))
                for off in (0, -H):
                    cv2.line(L, (x, y + off), (x - int(ln * .16), y + off + ln), q, th, cv2.LINE_AA)
            _rain.append((cv2.GaussianBlur(L, (0, 0), (.6, .8, 2.2)[len(_rain)]), v))
    s = np.zeros((H, W), 'f4')
    for i, (L, v) in enumerate(_rain):
        s += np.roll(L, int(t * v) % H, 0)[:, 40 * i:40 * i + W] * (.13, .17, .10)[i]
    haze = np.linspace(.26, .10, H, dtype='f4')[:, None, None] * k
    img = img * (1 - haze) + np.array([150, 142, 134], 'f4') * haze
    return img + s[..., None] * np.array([235, 228, 220], 'f4') * k


def flowmix(a, b, f):
    """Optical-flow in-between frame, used only for slow motion."""
    if f < .02:
        return a
    if f > .98:
        return b
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); ga, gb = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, b))
    fa, fb = d.calc(ga, gb, None), d.calc(gb, ga, None); h, w = ga.shape; gx, gy = np.meshgrid(np.arange(w, dtype='f4'), np.arange(h, dtype='f4'))
    wa = cv2.remap(a, gx - fa[..., 0] * f, gy - fa[..., 1] * f, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    wb = cv2.remap(b, gx - fb[..., 0] * (1 - f), gy - fb[..., 1] * (1 - f), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(wa, 1 - f, wb, f, 0)


def calm(d):
    """Depth without sharp steps: neighbours move together, so thin branches, ropes and edges are never bent or smeared"""
    w = d.shape[1]; k = max(3, w // 45) | 1
    return cv2.GaussianBlur(cv2.dilate(d.astype('f4') / 255, np.ones((k, k))), (0, 0), w * .05)


class Source:
    """Keeps only the frames that will be shown, already reduced to the size that is needed: 4K at 60 frames a second would not fit into memory"""

    def __init__(s, path, times, smooth, zoom=1.0):
        s.img = path.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')); s.smooth = smooth
        if s.img:
            s.f = {0: cv2.imread(path)}; d = os.path.splitext(path)[0] + '.depth.png'; s.dep = calm(cv2.imread(d, 0)) if os.path.exists(d) else None
            if s.f[0] is None:
                raise SystemExit(f'cannot read {path}')
            return
        c = cv2.VideoCapture(path); s.fps = c.get(cv2.CAP_PROP_FPS) or 24; n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); w, h = c.get(3), c.get(4); s.f = {}; need = set()
        for t in times:
            i = max(0, int(t * s.fps + 1e-4)); need.add(i)
            if smooth:
                need.add(i + 1)
        q = max(W / max(w, 1), H / max(h, 1)) * zoom; i = 0
        while i <= max(need):
            if not c.grab():
                break
            if i in need:
                im = c.retrieve()[1]; s.f[i] = cv2.resize(im, None, fx=q, fy=q, interpolation=cv2.INTER_AREA) if q < .95 else im
            i += 1
        if not s.f:
            raise SystemExit(f'no frames in {path} between {min(times)} and {max(times)}')
        s.last = max(s.f)

    def at(s, t):
        if s.img:
            return s.f[0]
        x = t * s.fps + 1e-4; i = min(int(x), s.last)
        while i not in s.f:
            i -= 1
        j = min(s.last, i + 1); return flowmix(s.f[i], s.f[j], x - i) if s.smooth and j > i and j in s.f else s.f[i]


def _grain(n):
    return np.random.default_rng(3).normal(0, 1.6, (n, W, 1)).astype('f4')


_cl = {}


def _cloud(n):
    if n not in _cl:
        r = np.random.default_rng(21); c = sum(cv2.resize(r.random((2 * 2 ** o, 3 * 2 ** o)).astype('f4'), (W, n), interpolation=cv2.INTER_CUBIC) * .5 ** o for o in range(4)); _cl[n] = ((c - c.mean()) * 11)[..., None]
    return _cl[n]


_wind = {}


def wind(w, h, t, k):
    """Leaves, branches or water moving in a still photo: a slow sway that neighbours share plus a small quick flutter. k = pixels in the output frame"""
    if not _wind:
        r = np.random.default_rng(11); up = lambda a, b: cv2.resize(r.random((a, b)).astype('f4'), (W, H), interpolation=cv2.INTER_CUBIC); _wind.update(p=up(4, 3) * 3.2, q=up(18, 11) * 11, a=.55 + .45 * up(5, 4))
    g = .7 + .3 * np.sin(t * .9) + .25 * np.sin(t * 2.3 + 1); p, q, a = _wind['p'], _wind['q'], _wind['a']; f = min(1.6, .16 * k)
    return k * g * a * (.35 + .65 * np.sin(t * 2.1 + p)) + f * np.sin(t * 8.3 + q), .22 * k * g * a * np.sin(t * 2.9 + p) + .6 * f * np.sin(t * 9.7 + 1.7 * q)


def fit(img, z, px, py, flip, shift):
    """cover the frame, zoom z around (px,py); shift>0 moves the picture down and extends the sky"""
    if flip:
        img = img[:, ::-1]
    h, w = img.shape[:2]; s = max(W / w, H / h) * z; cw, ch = W / s, H / s
    x = (w - cw) * px; y = (h - ch) * py
    M = np.array([[s, 0, -x * s], [0, s, -y * s + shift]], 'f4')
    out = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    for n, edge in ((int(-x * s), 0), (int(-(w - cw - x) * s), 1)):       # px outside 0..1 adds plain sky or darkness at that side; smoothed, so that no stripes show
        if n > 2:
            q = out[:, :n + 40] if edge == 0 else out[:, W - n - 40:]; k = np.clip((n + 38 - np.arange(q.shape[1])) / 36, 0, 1).astype('f4'); k = (k if edge == 0 else k[::-1])[None, :, None]
            q[:] = np.clip(cv2.GaussianBlur(q, (0, 0), sigmaX=8, sigmaY=30).astype('f4') * k + q * (1 - k) + np.random.default_rng(n).normal(0, 1.5, q.shape[:2] + (1,)).astype('f4') * k, 0, 255).astype('u1')
    if shift > 0:                                            # new sky above the picture: its own top edge, stretched, blurred until no stripe is left, with faint clouds
        n = int(shift); up = cv2.resize(out[n + 2:n + 50][::-1], (W, n), interpolation=cv2.INTER_LINEAR); j = np.vstack([up, out[n:n + 260]]).astype('f4')
        q = cv2.resize(cv2.GaussianBlur(cv2.resize(j, (W // 8, len(j) // 8), interpolation=cv2.INTER_AREA), (0, 0), 16, borderType=cv2.BORDER_REPLICATE), (W, len(j)), interpolation=cv2.INTER_CUBIC) + _cloud(len(j))
        k = np.clip((n + 230 - np.arange(len(j))) / 220, 0, 1).astype('f4')[:, None, None]; k = k * k * (3 - 2 * k); out[:len(j)] = np.clip(q * k + out[:len(j)].astype('f4') * (1 - k) + _grain(len(j)) * k, 0, 255).astype('u1')
    return out


def moves(mx, my, w, h, M, u, t):
    """Things that really move inside a photo. mx, my = photo coordinates that the output looks up; everything is given in 0..1 of the photo, k and deg may be [a, b]
    spin   {"type": "spin", "c": [x, y], "r": .3, "ratio": 1, "deg": [0, 200]}: a wheel or a disc turns; r in photo widths, ratio = height / width of the ellipse
    squash {"type": "squash", "x": .5, "peak": .2, "base": .75, "k": [0, .4], "wide": .5}: the thing between peak and base sinks and spreads
    close  {"type": "close", "c": [x, y], "r": .2, "ratio": 1, "k": [0, .9]}: a hole gets narrower (k = 1 is shut); r = its radius now
    drop   {"type": "drop", "box": [x0, y0, x1, y1], "dx": 0, "dy": [0, .1], "soft": .03}: a part of the photo slides"""
    for m in M:
        T = min(1, max(0, (t - m['from']) / max(.01, m['to'] - m['from']))) if 'from' in m else u; T = {'in': T * T, 'out': 1 - (1 - T) ** 2, 'line': T}.get(m.get('ease'), ease(T)); q = m['type']
        if q in ('spin', 'close'):
            cx, cy = m['c'][0] * w, m['c'][1] * h; r = m['r'] * w; dx, dy = (mx - cx) / r, (my - cy) / (r * m.get('ratio', 1)); d = np.sqrt(dx * dx + dy * dy)
            if q == 'spin':
                a = -np.deg2rad(lerp(m['deg'], T, 0)); g = d < 1; c, n = np.cos(a), np.sin(a)
                mx = np.where(g, cx + (dx * c - dy * n) * r, mx).astype('f4'); my = np.where(g, cy + (dx * n + dy * c) * r * m.get('ratio', 1), my).astype('f4')
            else:
                k = lerp(m['k'], T, 0); far = m.get('far', 2.6); r1 = max(.02, 1 - k); L = far - r1; j = np.clip((d - r1) / L, 0, 1)            # what was at distance 1 is now at r1, nothing moves beyond far
                avg = (far - 1) / L; b0 = min(1, avg * .8); src = 1 + L * (b0 * j + (3 * avg - 2 * b0 - 1) * j ** 2 + (b0 + 1 - 2 * avg) * j ** 3)                       # a smooth curve, it never runs backwards
                f = np.where(d < r1, 1 / r1, np.where(d < far, src / np.maximum(d, 1e-3), 1)); mx = (cx + (mx - cx) * f).astype('f4'); my = (cy + (my - cy) * f).astype('f4')
        elif q == 'squash':
            k = lerp(m['k'], T, 0); p, b, cx = m['peak'] * h, m['base'] * h, m['x'] * w; y = (b - my) / (b - p); g = np.clip(y, 0, None); up = np.clip(1.6 - g * .6, 0, 1)
            s1 = np.where(g <= 1 - k, g / (1 - k), 1 + (g - (1 - k)) * 1.0); wide = 1 + m.get('wide', .4) * k / .4 * np.clip(1 - g / (1 - k), 0, 1) ** 1.5 * (y > -.6) * np.clip(1 + y / .6, 0, 1)
            my = np.where(y > 0, b - s1 * (b - p), my).astype('f4'); mx = (cx + (mx - cx) / wide).astype('f4')
        elif q == 'drop':
            x0, y0, x1, y1 = m['box']; so = m.get('soft', .03); X, Y = mx / w, my / h; g = np.clip(np.minimum(X - x0, x1 - X) / so + .5, 0, 1) * np.clip(np.minimum(Y - y0, y1 - Y) / so + .5, 0, 1)
            mx = (mx - g * lerp(m.get('dx'), T, 0) * w).astype('f4'); my = (my - g * lerp(m.get('dy'), T, 0) * h).astype('f4')
        else:
            raise SystemExit(f'unknown move {q}')
    return mx, my


def dolly(img, dep, z, pan, zoom, px, py, sway=None, mv=None):
    """Moves the camera into a photo: near parts grow faster than far ones. z = strength, pan = (x, y) in output pixels for the nearest part"""
    h, w = img.shape[:2]; s = max(W / w, H / h) * zoom; x0, y0 = (w - W / s) * px, (h - H / s) * py
    gx, gy = np.meshgrid(np.arange(W, dtype='f4') / s + x0, np.arange(H, dtype='f4') / s + y0); d = cv2.remap(dep, gx, gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    k = 1 + z * (.22 + .78 * d); cx, cy = x0 + W / s / 2, y0 + H / s * .52; ox, oy = sway if sway else (0, 0)
    mx, my = (cx + (gx - cx) / k - (pan[0] * (d - .35) + ox) / s).astype('f4'), (cy + (gy - cy) / k - (pan[1] * (d - .35) + oy) / s).astype('f4')
    if not mv:
        return cv2.remap(img, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    M, us = mv; o = [cv2.remap(img, *moves(mx, my, w, h, M, u, t), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101) for u, t in us]                      # several moments in one frame = motion blur
    return o[0] if len(o) == 1 else np.mean(np.stack(o).astype('f4'), 0).clip(0, 255).astype('u1')


_spk = {}


def specks(img, t, k, name):
    """snow, dust or embers floating at several distances"""
    if name not in _spk:
        r = np.random.default_rng(5); n = dict(snow=420, dust=150, embers=130)[name]; _spk[name] = (r.random((n, 2)), r.random(n), r.random((n, 2)))
    pos, dist, ph = _spk[name]; L = np.zeros((H // 2, W // 2), 'f4')
    vy, vx, r0, r1 = dict(snow=(.10, .03, .8, 5.0), dust=(-.012, .015, .7, 3.0), embers=(-.16, .02, .7, 2.6))[name]
    for (x, y), q, (a, b) in zip(pos, dist, ph):
        sp = .35 + q; X = (x + vx * sp * t + .012 * np.sin(t * (1 + a) + 6 * b)) % 1; Y = (y + vy * sp * t) % 1; rad = r0 + (r1 - r0) * q ** 3; lum = (.75 - .5 * q) * (.6 + .4 * np.sin(t * (2 + 5 * a) + 9 * b) if name == 'embers' else 1)
        cv2.circle(L, (int(X * W / 2 * 16), int(Y * H / 2 * 16)), int(rad * 16), float(lum), -1, cv2.LINE_AA, 4)
    L = cv2.resize(cv2.GaussianBlur(L, (0, 0), 1.0), (W, H))[..., None] * k; c = np.array(dict(snow=(255, 250, 245), dust=(190, 215, 235), embers=(40, 140, 255))[name], 'f4')
    return img + L * c * (1.0 if name == 'embers' else .8)


_fog = None


def fog(img, t, k):
    global _fog
    if _fog is None:
        r = np.random.default_rng(9); f = sum(cv2.resize(r.random((6 * 2 ** o, 8 * 2 ** o)).astype('f4'), (W * 2, H // 2), interpolation=cv2.INTER_CUBIC) * .5 ** o for o in range(5)); f = (f - f.min()) / (f.max() - f.min()); _fog = np.clip((f - .42) * 2.6, 0, 1)
    x = int(t * 42) % W; m = cv2.resize(_fog[:, x:x + W], (W, H)) * np.linspace(.15, 1, H, dtype='f4')[:, None]
    return img + (np.array([214, 206, 198], 'f4') - img) * (m * .34 * k)[..., None]


def lerp(v, k, d):
    v = v if v is not None else d
    return v[0] + (v[1] - v[0]) * k if isinstance(v, list) else v


def hud(img, t, items):
    top = 0
    for h in items:
        a, b = h['from'], h['to']
        if a - .001 <= t < b:
            top = max(top, min(1, (t - a) / .25, (b - t) / .18) * h.get('scrim', 0 if h['type'] in ('tag', 'line') else .42))
    if top > 0:
        n = 760; k = (1 - top * (1 - np.linspace(0, 1, n, dtype='f4')) ** .8)[:, None, None]; img[:n] *= k
    for h in items:
        a, b = h['from'], h['to']
        if not a <= t < b:
            continue
        b = 1e9 if h.get('hold') else b                     # hold: stays to the last frame without fading
        p = min(1, (t - a) / .24); s = .82 + .18 * back(p); al = min(1, (t - a) / .1, (b - t) / .14) if a > 0 else min(1, (b - t) / .14)
        if a <= 0:
            s = 1
        c = ACC[h.get('color', 'yellow')]; y = h.get('y', HUD_Y)
        if h['type'] == 'hook':
            paste(img, text_layer(((h['l1'], ACC['white']),), h.get('s1', 178), 800, 940), W / 2, y - 78, s, al)
            paste(img, text_layer(((h['l2'], c),), h.get('s2', 178), 800, 940), W / 2, y + 92, s, al)
        elif h['type'] == 'stat':
            paste(img, text_layer(((h['l1'], ACC['white']),), 74, 600, 900), W / 2, y - 62, s, al)
            paste(img, text_layer(((h['l2'], c),), h.get('s2', 190), 800, 940), W / 2, y + 70, s, al)
        elif h['type'] == 'tag':                             # small label at a given place in the picture
            L = text_layer(((h['l1'], c),), h.get('s1', 72), 800, int(min(900, max(460, 2 * min(h['x'], W - h['x']) - 120))))      # a label in the middle may be wide, one at the side stays small
            if h.get('point'):                                   # "point": [x, y] in output pixels: a thin arrow from the label to a thing that is easy to miss
                p0, p1 = np.array([h['x'], h['at']], 'f4'), np.array(h['point'], 'f4'); d = p1 - p0; p0 = p0 + d * min(1, min((L.shape[1] / 2 - 26) / max(1, abs(d[0])), (L.shape[0] / 2 - 26) / max(1, abs(d[1])))); q = p0 + (p1 - p0) * ease((t - a) / .35); e = d / np.linalg.norm(d); n = np.array([-e[1], e[0]])
                for col, w in (((0., 0., 0.), 13), (tuple(float(v) for v in c[::-1]), 7)):
                    for r in (p0, q - e * 26 + n * 18, q - e * 26 - n * 18):
                        cv2.line(img, tuple(int(v) for v in r), tuple(int(v) for v in q), col, w, cv2.LINE_AA)
            paste(img, L, h['x'], h['at'], s, al)
        elif h['type'] == 'gauge':                           # a running figure in one place: "keys": [[second, number, number], ...], "l1": "{0:,.0f} km DOWN   {1:,.0f} °C", "step": [1, 5]; counts between the keys, fades only at its two ends
            K = h['keys']; v = [float(np.interp(t, [k[0] for k in K], [k[1 + j] for k in K])) for j in range(len(K[0]) - 1)]; st = h.get('step', [1] * len(v))
            paste(img, text_layer(((h['l1'].format(*[round(x / q) * q + 0. for x, q in zip(v, st)]), c),), h.get('s1', 58), 800, 900), h.get('x', W / 2), h['at'], 1, min(1, (t - a) / .2, (b - t) / .2))
        elif h['type'] == 'line':
            q = ease((t - a) / .5); yy = int(h['at']); x1 = int(90 + (W - 180) * q); n = 0
            for x in range(90, x1, 46):
                cv2.line(img, (x, yy), (min(x + 26, x1), yy), tuple(float(v) for v in c[::-1]), 7, cv2.LINE_AA); n += 1
            if h.get('l1'):
                paste(img, text_layer(((h['l1'], c),), 92, 800, 500), W - 190, yy - 60, 1, al * q)
    return img


_wm = {}


def wmask(sh, src, i, t):
    """wind: 4  or  {"k": 4, "area": [[x0,y0,x1,y1], ...], "root": y}: only inside the areas (0..1 of the frame), weaker towards the root (the place that holds still)"""
    w = sh.get('wind')
    if not w:
        return None
    w = w if isinstance(w, dict) else dict(k=w); ox, oy = wind(W, H, t, w['k'])
    if i not in _wm:
        m = np.ones((H, W), 'f4')
        if 'area' in w:
            m[:] = 0
            for x0, y0, x1, y1 in w['area'] if isinstance(w['area'][0], list) else [w['area']]:
                m[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = 1
            m = cv2.blur(cv2.blur(m, (101, 101), borderType=cv2.BORDER_REPLICATE), (101, 101), borderType=cv2.BORDER_REPLICATE)
        if 'root' in w:
            m = m * np.clip(abs(np.arange(H, dtype='f4') / H - w['root']) / .45, 0, 1)[:, None]
        _wm.clear(); _wm[i] = m
    return ox * _wm[i], oy * _wm[i]


PIC = 13                                                    # raise this number when the drawing code changes: finished shots are then made again


def shot_key(P, E, i, caps):
    sh = E['shots'][i]; a, b = sh['from'], sh['to']; near = lambda x, y: x < b and y > a; f = os.path.join(P, sh['src'])
    return hashlib.sha1(json.dumps([sh, [h for h in E.get('hud', []) if near(h['from'], h['to'])], [c for c in caps if near(c[0], c[1])], E.get('caption_y', CAP_Y), E.get('cap_y'), E.get('cap_off'), [q for q in E.get('shake', []) if near(q['at'], q['at'] + q.get('len', .8))],
                                    os.path.getsize(f), int(os.path.getmtime(f)), PIC] + (['wide', 5500] if WIDE else []), sort_keys=True).encode()).hexdigest()[:16]


def render_shot(job):
    P, E, i, caps, stills, clean = job
    cv2.setNumThreads(1); sh = E['shots'][i]; a, b = sh['from'], sh['to']; sp = sh.get('speed', 1); L = (b - a) * sp
    f0, f1 = round(a * FPS), round(b * FPS); ff = None; out = os.path.join(P, '.shots', shot_key(P, E, i, caps) + '.mp4')
    if stills is None and os.path.exists(out):                # unchanged since the last render
        return out
    if stills is None:
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '19' if WIDE else '16', *(['-maxrate', '5500k', '-bufsize', '11000k'] if WIDE else []), '-preset', 'faster' if WIDE else 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '2', '-f', 'mp4', out + '.part'], stdin=subprocess.PIPE)
    show = [n for n in range(f0, f1) if stills is None or any(abs(n / FPS - s) < .5 / FPS for s in stills)]; when = lambda t: max(0, sh['in'] + (L - (t - a) * sp - 1 / FPS if sh.get('reverse') else (t - a) * sp)); z = sh.get('zoom', 1.0)
    src = Source(os.path.join(P, sh['src']), [when(n / FPS) for n in show] or [sh['in']], sh.get('smooth', sp < .97), max(z) if isinstance(z, list) else z or 1.0)
    for n in show:
        t = n / FPS
        if stills is not None and not any(abs(t - s) < .5 / FPS for s in stills):
            continue
        u = (t - a) / max(.001, b - a); im = src.at(when(t)); e = ease(u) * .4 + u * .6
        if src.img and 'dolly' in sh and src.dep is None:
            raise SystemExit(f"{sh['src']} has no depth map: run tools/depth.py {sh['src']} first")
        if src.img and 'dolly' in sh:
            nb = sh.get('blur', 1); pan = sh.get('pan', [[0, 0], [0, 0]]); sway = (7 * np.sin(t * 1.9 + i), 6 * np.sin(t * 2.6 + 2 * i))      # a hand-held camera is never quite still
            im = dolly(im, src.dep, lerp(sh['dolly'], e, 0), [pan[0][c] + (pan[1][c] - pan[0][c]) * e + sway[c] for c in (0, 1)], lerp(sh.get('zoom'), e, 1.0), lerp(sh.get('px'), e, .5), lerp(sh.get('py'), e, .5), wmask(sh, src, i, t),
                       (sh['move'], [(min(1, u + j / FPS / (b - a) / 2 / nb), t + j / FPS / 2 / nb) for j in range(nb)]) if 'move' in sh else None)
        else:
            im = fit(im, lerp(sh.get('zoom'), e, 1.0), lerp(sh.get('px'), e, .5), lerp(sh.get('py'), e, .5), sh.get('flip'), lerp(sh.get('shift'), e, 0))
        for q in E.get('shake', []):                          # the camera is hit: {"at": 5.4, "k": 14, "len": 0.9}
            p = (t - q['at']) / q.get('len', .8)
            if 0 <= p < 1:
                v = q.get('k', 12) * (1 - p) ** 2; im = cv2.warpAffine(im, np.array([[1, 0, v * np.sin(p * 41)], [0, 1, v * np.cos(p * 33 + 1)]], 'f4'), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
        im = cv2.addWeighted(im, 1.45, cv2.GaussianBlur(im, (0, 0), 1.6), -.45, 0).astype('f4')      # gives back crispness lost in upscaling
        for g in sh.get('grade', []):
            im = grade(im, g['name'], lerp(g.get('k'), min(1, max(0, (t - g.get('from', a)) / max(.01, g.get('to', b) - g.get('from', a)))), 1.0), g.get('box'))
        for fx in sh.get('fx', []):
            k = min(1, max(0, (t - fx.get('from', a)) / fx.get('fade', .5)))
            im = rain(im, t, k * fx.get('k', 1)) if fx['name'] == 'rain' else fog(im, t, k * fx.get('k', 1)) if fx['name'] == 'fog' else specks(im, t, k * fx.get('k', 1), fx['name'])
        if not clean:
            im = hud(im, t, E.get('hud', []))
        for x, y, parts in caps:
            if x <= t < y and not clean:
                cy_ = E.get('cap_y', {}).get(''.join(q[0] for q in parts), E.get('caption_y', CAP_Y))                 # "cap_y": {"So just make the lens": 1000} moves one caption away from the thing it would hide
                if not any(u <= t < v for u, v in E.get('cap_off', [])):                                    # "cap_off": [[0, 2.45]] = no captions while the title says the same words
                    paste(im, text_layer(parts, 98, 800, CAP_W, stroke=9, shadow=10), W / 2, cy_, .9 + .1 * back((t - x) / .12), 1)
        im = np.clip(im, 0, 255).astype('u1')
        if ff:
            ff.stdin.write(im.tobytes())
        else:
            cv2.imwrite(os.path.join(P, f"{'clean' if clean else 'still'}_{t:04.1f}.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 92])
    if ff:
        ff.stdin.close()
        if ff.wait():
            raise SystemExit(f'ffmpeg failed on shot {i + 1}')
        os.replace(out + '.part', out)
    return out


# ---------- sound ----------
SR = 48000


def dec(f, extra=()):
    r = subprocess.run(['ffmpeg', '-v', 'error', *extra, '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(r, 'f4').reshape(-1, 2).copy()


def rms(x):
    return float(np.sqrt((x ** 2).mean() + 1e-12))


def smooth(x, sec):
    n = int(sec * SR)
    if len(x) > 120 * SR and n > 200:                       # a video of several minutes: running sum, a hundred times faster
        c = np.cumsum(np.concatenate([np.zeros(n // 2 + 1), x, np.zeros(n - n // 2)]), dtype='f8'); return ((c[n:] - c[:-n]) / n)[:len(x)]
    return np.convolve(x, np.ones(n) / n, 'same')


def sound(P, E, dur):
    n = int(dur * SR); v = np.zeros((n, 2), 'f4'); raw = dec(os.path.join(P, 'voice.wav'))[:n]; v[:len(raw)] = raw
    env = smooth(np.abs(v).max(1), .18); talk = v[np.abs(v).max(1) > .02]; ref = rms(talk); duck = 1 - .45 * np.clip(env / .05, 0, 1); y = v.copy()
    M = E.get('music'); M = M if isinstance(M, list) else [M] if M else []
    for mi, m in enumerate(M):                              # one track, or a list: every track has "at" and plays until the next one starts, with "ring" so many seconds longer
        A = int(m.get('at', 0) * SR); n1 = min(n, int((M[mi + 1]['at'] + m.get('ring', 0)) * SR)) if mi + 1 < len(M) else n; full, n, D = n, n1 - A, duck[A:n1]; dur_ = n / SR
        f = os.path.normpath(os.path.join(os.path.abspath(P), m['file']))                     # normpath, because work/NAME may be a link to another disk
        if not os.path.exists(f):
            raise SystemExit(f'music file {f} is missing: run setup.sh')
        x = dec(f, ['-ss', str(m.get('start', 0)), '-t', str(dur_ + 1)])[:n]
        if len(M) > 1 and len(x) < n:
            raise SystemExit(f'{f} is too short for {dur_:.0f} s')
        if len(x) < min(5, dur_ * .9) * SR:
            raise SystemExit(f'{f} gives no sound')
        if len(x) < n:
            x = np.vstack([x, np.zeros((n - len(x), 2), 'f4')])
        x *= ref / rms(x) * 10 ** (m.get('db', -14) / 20); x *= D[:, None]
        k = int(.03 * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; k = int(.9 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]; y[A:A + n] += x; n = full
    for s in E['shots']:                                    # natural sound of the footage, very quiet
        db = s.get('sound_db', -24)
        if db is None or s.get('reverse') or s['src'].lower().endswith(('.jpg', '.png', '.jpeg', '.webp')):
            continue
        L = s['to'] - s['from']; x = dec(os.path.join(P, s['src']), ['-ss', str(s['in']), '-t', str(L)])
        if len(x) < 2400 or rms(x) < 1e-5:
            continue
        a = int(s['from'] * SR); x = x[:max(0, n - a)]; k = min(2400, len(x) // 2); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
        y[a:a + len(x)] += x * min(6, ref / rms(x)) * 10 ** (db / 20) * duck[a:a + len(x), None] ** .5
    rng = np.random.default_rng(3)
    for f in E.get('sfx', []):
        a = int(f['at'] * SR); L = int(f.get('len', 1.0) * SR); L = min(L, n - a); T = np.arange(L) / SR
        if L <= 0:
            continue
        if f['name'] == 'file':                             # a recorded sound: {"name": "file", "src": "surf.wav", "in": 0, "at": 12.9, "len": 3.1, "db": -20}
            x = dec(os.path.join(P, f['src']), ['-ss', str(f.get('in', 0)), '-t', str(L / SR)])[:L]
            if len(x) < 2400:
                raise SystemExit(f"{f['src']} gives no sound")
            if rms(x) < 1e-3:
                raise SystemExit(f"{f['src']} is silent: many stock clips have an empty sound track, use surf, rocks or wind instead")
            L = len(x); x = x / rms(x); q = min(int(.15 * SR), L // 3); x[:q] *= np.linspace(0, 1, q)[:, None]
        elif f['name'] == 'rain':
            z = rng.standard_normal((L, 2)); lo = np.stack([smooth(z[:, c], .00025) for c in (0, 1)], 1); x = lo * .9 + z * .10; dr = (rng.random((L, 2)) > .9994) * rng.random((L, 2)); x += np.stack([np.convolve(dr[:, c], np.exp(-np.arange(400) / 60), 'same') for c in (0, 1)], 1) * 1.6; x = x / rms(x) * np.minimum(1, T / .5)[:, None]
        elif f['name'] in ('surf', 'wind'):                 # waves that come and go; wind over a ridge
            hi, lo = (.00012, .0011) if f['name'] == 'surf' else (.0007, .006); x = np.zeros((L, 2))
            for c in (0, 1):
                z = rng.standard_normal(L); w = .5 + .5 * np.sin(2 * np.pi * T / (3.4 if f['name'] == 'surf' else 5.2) + 1.1 + .5 * c); x[:, c] = smooth(z, lo) * 5 * (.45 + .55 * w) + (smooth(z, hi) - smooth(z, hi * 4)) * w ** 3 * 1.5
            x /= rms(x); q = min(int(.2 * SR), L // 3); x[:q] *= np.linspace(0, 1, q)[:, None]
        elif f['name'] == 'rocks':                          # falling stones: a low rumble and many short knocks of different size
            z = rng.standard_normal((L, 2)); env = np.minimum(1, T / .12) * np.exp(-T / (T[-1] * .75)); x = np.stack([smooth(z[:, c], .0035) for c in (0, 1)], 1) * 3.2 * env[:, None]
            for _ in range(int(46 * T[-1])):
                i = int(rng.random() ** 1.2 * (L - 4000)); m = int(SR * rng.uniform(.012, .07)); m = min(m, L - i); g = rng.pareto(2.2) + .25; k = np.exp(-np.arange(m) / (m * .22)); h = smooth(rng.standard_normal(m), rng.uniform(.0001, .0009)); h = h / (np.abs(h).max() + 1e-6) * k * min(g, 3.2) * env[i]; pan = rng.uniform(.25, .75)
                x[i:i + m, 0] += h * (1 - pan) * 2; x[i:i + m, 1] += h * pan * 2
            x /= rms(x)
        elif f['name'] == 'whoosh':
            z = rng.standard_normal(L); x = smooth(z, .0009) * np.sin(np.pi * T / T[-1]) ** 2; x = np.stack([x, x], 1); x /= rms(x)
        elif f['name'] == 'snap':
            z = rng.standard_normal(L) * np.exp(-T / .012) + np.sin(2 * np.pi * 150 * T) * np.exp(-T / .05) * .8; x = np.stack([z, z], 1); x /= np.abs(x).max() * .33
        elif f['name'] == 'boom':
            z = np.sin(2 * np.pi * (46 * T + 1.6 * (1 - np.exp(-T * 16)))) * np.exp(-T / .35); x = np.stack([z, z], 1); x /= np.abs(x).max() * .33
        else:
            raise SystemExit('unknown sfx ' + f['name'])
        k = min(int(.25 * SR), L // 3); x[-k:] *= np.linspace(1, 0, k)[:, None]; y[a:a + L] += x.astype('f4') * ref * 10 ** (f.get('db', -14) / 20)
    y = y / np.abs(y).max() * .9; f = os.path.join(P, '.mix.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', f], input=y.astype('f4').tobytes(), check=True)
    return f


def main():
    P = sys.argv[1].rstrip('/'); E = json.load(open(os.path.join(P, 'edit.json'))); seg = json.load(open(os.path.join(P, 'seg.json')))
    shots = E['shots']; dur = shots[-1]['to']; stills = None
    for a, b in zip(shots, shots[1:]):
        if abs(a['to'] - b['from']) > 1e-6:
            raise SystemExit(f"gap or overlap between shots at {a['to']} / {b['from']}")
    if dur < seg[-1]['end'] + .3:
        raise SystemExit(f"picture ends at {dur}, narration at {seg[-1]['end']}")
    if '--stills' in sys.argv:
        stills = [round(float(x) * FPS) / FPS for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]
    caps = captions(seg, E.get('highlight', []), shots, E.get('cap_at'))
    clean = '--clean' in sys.argv; os.makedirs(os.path.join(P, '.shots'), exist_ok=True)
    if clean and stills is None:
        raise SystemExit('--clean is a preview option, use it with --stills')
    jobs = [(P, E, i, caps, stills, clean) for i, s in enumerate(shots) if stills is None or any(s['from'] <= x < s['to'] for x in stills)]
    with ProcessPoolExecutor(int(os.environ.get('JOBS', os.cpu_count() or 4))) as pool:            # unlike mp.Pool it stops with an error when a worker is killed for memory
        parts = list(pool.map(render_shot, jobs))
    if stills is not None:
        return
    lst = os.path.join(P, '.parts.txt'); open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts)); mix = sound(P, E, dur); out = os.path.join(P, 'final.mp4')
    ln = 'loudnorm=I=-14:TP=-1.5:LRA=9'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', mix, '-af', ln + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    ln += f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', ln, '-ar', '48000', '-c:a', 'aac', '-aac_pns', '0', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-vf', 'fps=1/6,scale=320:-2,tile=8x13' if WIDE else 'fps=1,scale=216:-2,tile=10x6', '-frames:v', '1', '-q:v', '3', os.path.join(P, 'sheet.jpg')], check=True)
    for p in [lst, mix] + [os.path.join(P, '.shots', f) for f in os.listdir(os.path.join(P, '.shots')) if os.path.join(P, '.shots', f) not in parts]:
        os.remove(p)
    print('done', out, round(dur, 2), 's', round(os.path.getsize(out) / 1e6, 1), 'MB')


if __name__ == '__main__':
    main()

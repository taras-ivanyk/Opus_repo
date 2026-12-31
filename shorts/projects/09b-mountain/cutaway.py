"""Cross-section of Mauna Loa (heights 4 + 5 + 8 km to scale, width not): one mountain body, the sea floor bends under it.
whole.mp4: everything, a line grows from the base to the top. water.mp4: the part under water. sink.mp4: the straight sea floor gives way. globes.mp4: Earth and Mars at their true relative size."""
import cv2, numpy as np, subprocess, sys
W, H, FPS = 1080, 1920, 24; SEA, FLOOR, BASE, TOP = 516, 798, 1250, 290; HW = 500
X = np.arange(W)[None, :].astype(np.float32) - W / 2; Y = np.arange(H)[:, None].astype(np.float32); rng = np.random.default_rng(3)
def detail(g, s, lo=.4, hi=2.1): return np.clip(g / np.maximum(cv2.GaussianBlur(g, (0, 0), s), 8), lo, hi)
E = detail(cv2.resize(cv2.cvtColor(cv2.imread('src/PIA20171_orig.jpg'), cv2.COLOR_BGR2GRAY).astype(np.float32), (2580, 1920))[:, 700:700 + W], 40, .8, 1.25)
def fbm(sx, sy):
    o = 0
    for k in (1, 2, 4, 8): n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=sx / k, sigmaY=sy / k); o = o + n / n.std() / k
    return o / o.std()
N, M = fbm(26, 13), fbm(5, 4); n1 = cv2.GaussianBlur(rng.normal(0, 1, (1, W)).astype(np.float32), (0, 0), 16); n1 /= n1.std()
u = np.clip(np.abs(X) / HW, 0, 1); top = FLOOR - (FLOOR - TOP) * (1 - u ** 2.05) ** 1.12 + n1 * 2.0 * (u < .97); top = top + 13 * np.exp(-(X / 40) ** 2)
lay = np.sin((Y - top + N * 5) / 7.5); up = np.clip(Y - top + .5, 0, 1) * (Y < FLOOR) * (np.abs(X) < HW); side = 1.12 - .34 * (X / HW + 1) / 2 * 1.3
D = 1 + .075 * lay + .07 * N + .05 * M
f = np.clip(1 - (np.abs(X[0]) / HW) ** 2, 0, 1) ** 1.35
def scene(s, hide=0):
    d = np.clip((Y - SEA) / (FLOOR - SEA), 0, 1)[..., None]; k = np.clip(Y / SEA, 0, 1)[..., None]
    im = np.repeat(np.array([196, 142, 78], np.float32) * (1 - k) + np.array([236, 214, 182], np.float32) * k, W, 1)
    wl = SEA + 3 * np.sin(X / 23) + 2 * np.sin(X / 9 + 1); wat = np.clip(Y - wl + .5, 0, 1)[..., None]
    b2 = np.array([158, 108, 28], np.float32) * (1 - d) + np.array([62, 34, 10], np.float32) * d; im = im * (1 - wat) + b2 * wat
    yb = FLOOR + s * (BASE - FLOOR) * f[None, :]
    crust = np.array([52, 66, 88], np.float32) * E[..., None] * (1 - .6 * np.clip((Y - FLOOR) / 900, 0, 1))[..., None]
    a = np.clip(Y - FLOOR + .5, 0, 1)[..., None]; im = im * (1 - a) + crust * a
    band = (np.clip(Y - yb + .5, 0, 1) * np.clip(yb + 22 - Y + .5, 0, 1))[..., None]; im = im * (1 - band) + np.array([128, 188, 226], np.float32) * band
    root = (np.clip(yb - Y + .5, 0, 1) * (Y >= FLOOR - 1) * (np.abs(X) < HW))[..., None]
    rock = np.array([74, 80, 92], np.float32) * (D * side)[..., None]
    snow = np.clip((TOP + 44 + 9 * n1 - Y) / 5, 0, 1)[..., None]; dry = rock * 1.12 * (1 - snow) + np.array([252, 248, 242], np.float32) * np.clip(side, .8, 1)[..., None] * snow
    wet = rock * np.array([1.45, 1.05, .66], np.float32) * (1.0 - .3 * d) * .85 + b2 * .2
    m = dry * (1 - wat) + wet * wat; im = im * (1 - up[..., None]) + m * up[..., None]; im = im * (1 - root) + rock * root
    foam = np.exp(-((Y - wl) / 2.6) ** 2)[..., None] * .8; im = im * (1 - foam) + np.array([255, 248, 236], np.float32) * foam
    v = 1 - .2 * ((X / 760) ** 2 + ((Y - 960) / 1500) ** 2); return np.clip(im * v[..., None], 0, 255)
def dim(im, x, y0, y1, c):
    for w, col in ((16, (10, 10, 10)), (8, c)):
        cv2.line(im, (x, int(y0)), (x, int(y1)), col, w, cv2.LINE_AA)
        for y in (y0, y1): cv2.line(im, (x - 30, int(y)), (x + 30, int(y)), col, w, cv2.LINE_AA)
def ease(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def zoom(im, k, cy=960, cx=540): return cv2.warpAffine(im, np.float32([[k, 0, 540 - k * cx], [0, k, 960 - k * cy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def write(name, n, fr):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', name], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(np.clip(fr(i, i / FPS) + rng.normal(0, 2.2, (H, W, 1)), 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
def ghost(im):
    xs = np.arange(-HW, HW + 1, 4); p = np.stack([xs + 540, FLOOR + (BASE - FLOOR) * np.clip(1 - (np.abs(xs) / HW) ** 2, 0, 1) ** 1.35], 1).astype(np.int32)
    o = im.copy(); cv2.fillPoly(o, [p], (92, 100, 116)); im = cv2.addWeighted(o, .22, im, .78, 0)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    for i in range(len(p) - 1):
        if L[i] % 44 < 27: cv2.line(im, tuple(int(v) for v in p[i]), tuple(int(v) for v in p[i + 1]), (225, 232, 240), 5, cv2.LINE_AA)
    return im
plain = scene(0.0); sys.path.insert(0, '../../tools'); import compose as C
def top45(i, t):
    im = plain.copy(); e = ease((t - .1) / .8); k = ease((t - 1.95) / .7)
    if e > .01: dim(im, 290, SEA, SEA - (SEA - TOP) * e, (0, 214, 255))
    if k > .01: dim(im, 290, SEA, SEA + (FLOOR - SEA) * k, (255, 190, 90))
    return zoom(im, 1.5 + .05 * t / 3.4, 430 + 260 * ease((t - 1.3) / .7))
def sink(i, t):
    s = ease((t - .1) / 2.95); im = scene(s); im = ghost(im) if s < .985 else im; n = int(round(8 * s))
    if s > .01: dim(im, 96, FLOOR, FLOOR + (BASE - FLOOR) * s, (60, 70, 245))
    if n: im = im.astype('f4'); C.paste(im, C.text_layer([(f'DOWN {n} km', C.ACC['red'])], 140), 540, 640)
    return im
def grab(f):
    c = cv2.VideoCapture(f); o = []
    while True:
        k, a = c.read()
        if not k: return o
        o.append(a[920 - 410:920 + 410, 540 - 410:540 + 410])
A, B = grab('earth.mp4'), grab('mars.mp4')
stars = np.zeros((H, W, 3), np.float32)
for _ in range(230): cv2.circle(stars, (int(rng.integers(0, W)), int(rng.integers(0, H))), int(rng.integers(1, 3)), (float(rng.uniform(60, 170)),) * 3, -1, cv2.LINE_AA)
stars = cv2.GaussianBlur(stars, (0, 0), .8)
def disc(src, dia):
    a = cv2.resize(src, None, fx=dia / 768, fy=dia / 768, interpolation=cv2.INTER_AREA if dia < 768 else cv2.INTER_CUBIC).astype(np.float32); return a
def put(im, a, cx, cy):
    h, w = a.shape[:2]; y, x = int(round(cy - h / 2)), int(round(cx - w / 2)); y0, y1, x0, x1 = max(y, 0), min(y + h, H), max(x, 0), min(x + w, W)
    if y1 > y0 and x1 > x0: im[y0:y1, x0:x1] = np.maximum(im[y0:y1, x0:x1], a[y0 - y:y1 - y, x0 - x:x1 - x])
def globes(i, t):
    im = stars.copy(); e = ease((t - .95) / .85); put(im, disc(A[min(i, len(A) - 1)], 768 - 228 * e), 540, 920 - 295 * e)
    if e > 0: put(im, disc(B[min(i, len(B) - 1)], 287), 1300 - 760 * e, 1140)
    return im
V = cv2.imread('vesta_whole.jpg'); vm = cv2.morphologyEx((V.max(2) > 40).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15))); ys, xs = np.where(vm > 0); V = V[ys.min():ys.max(), xs.min():xs.max()].astype(np.float32); VW = V.shape[1]
G = cv2.imread('nasa/GSFC_20171208_Archive_e002012_orig.jpg').astype(np.float32); q = G.shape[0] // 2; gm = np.where(cv2.blur(G[q - 40:q + 40].max(2).mean(0)[None], (9, 1))[0] > 22)[0]; gy = np.where(cv2.blur(G[:, q - 40:q + 40].max(2).mean(1)[None], (9, 1))[0] > 22)[0]; GD = gm.max() - gm.min(); GX, GY = (gm.max() + gm.min()) / 2, (gy.max() + gy.min()) / 2
print('Vesta px', VW, 'Earth px', GD, G.shape)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); KM = 9779
def small(i, t):
    e = ease((t - .4) / .95); z = 1.399 * (.1084 / 1.399) ** e; vy = 900 - 260 * e; im = stars.copy(); D = 12742 * z; ey = vy + KM * z
    if ey - D / 2 < H:
        k = GD / D; m = cv2.remap(G, ((xx - 540) * k + GX).astype(np.float32), ((yy - ey) * k + GY).astype(np.float32), cv2.INTER_AREA if k > 1 else cv2.INTER_LINEAR, borderValue=0)
        al = np.clip(D / 2 - np.hypot(xx - 540, yy - ey), 0, 1.5)[..., None] / 1.5; im = im * (1 - al) + m * al
        glow = np.exp(-np.clip(np.hypot(xx - 540, yy - ey) - D / 2, 0, None) / 14)[..., None] * (1 - al) * .5; im = im + np.array([210, 150, 80], np.float32) * glow
    w = 572 * z; put(im, cv2.resize(V, None, fx=w / VW, fy=w / VW, interpolation=cv2.INTER_AREA), 540, vy); return im
if len(sys.argv) > 1:
    write('small.mp4', 86, small); sys.exit()
write('top45.mp4', 83, top45); write('sink.mp4', 84, sink); write('globes.mp4', 90, globes); write('small.mp4', 86, small)
c = cv2.imread('crab.jpg'); h, w = c.shape[:2]; q = (int(.5186 * w), int(.54 * h)); o = c.copy(); r = max(int(h * .011), 8)
cv2.circle(o, q, r, (255, 255, 255), max(r // 7, 2), cv2.LINE_AA); cv2.circle(o, q, max(r // 4, 3), (255, 250, 240), -1, cv2.LINE_AA); cv2.imwrite('crab2.jpg', cv2.addWeighted(o, .85, c, .15, 0), [1, 95])

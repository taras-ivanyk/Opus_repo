"""Last two pictures: real data of NASA's Dawn mission. vesta_mountain.jpg: the central mountain of the Rheasilvia basin, one colour channel (= one eye) of the 3D picture PIA15322,
sky continued upwards with pieces of its own sky. vesta_whole.jpg: the mosaic PIA15678, turned upside down (there is no up in space), so that the same mountain points up."""
import cv2, numpy as np
W, H = 1080, 1920; rng = np.random.default_rng(4)
a = cv2.imread('vesta/PIA15322_orig.jpg')[:, :, 2]; x0, w = 470, 860; k = 1240 / w                                   # a little wider than the frame, the shot zooms
m = cv2.resize(a[:, x0:x0 + w], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).astype('f4'); h = m.shape[0]
CW, CH = 1240, 2205; c = np.zeros((CH, CW), 'f4'); y = CH - h; q = int(170 * k)
sky = cv2.resize(a[0:170, :], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).astype('f4'); yy = y
while yy > 0:
    x = int(rng.integers(0, sky.shape[1] - CW)); s = sky[:, x:x + CW]; s = s[::-1] if rng.random() < .5 else s; s = s[:, ::-1] if rng.random() < .5 else s; n = min(q, yy); c[yy - n:yy] = s[:n]; yy -= n
c[y:] = m; land = np.clip((c - 24) / 40, 0, 1); c = np.where(np.arange(CH)[:, None] > y + 100, 255 * (c / 255) ** .88 * 1.22, c)
cv2.imwrite('vesta_mountain.jpg', np.clip(np.stack([c * .98, c, c * 1.03], -1), 0, 255).astype('u1'), [1, 95])
v = cv2.imread('vesta/PIA15678_orig.jpg'); v = v[::-1, ::-1]; g = v.max(2) > 14; ys, xs = np.where(cv2.morphologyEx(g.astype('u1'), cv2.MORPH_OPEN, np.ones((9, 9))) > 0); v = v[max(0, ys.min() - 20):ys.max() + 20, max(0, xs.min() - 20):xs.max() + 20]
CW, CH = 1620, 2880; s = 1160 / (v.shape[1] - 40); v = cv2.resize(v, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4).astype('f4'); o = np.zeros((CH, CW, 3), 'f4')
for _ in range(260): cv2.circle(o, (int(rng.integers(0, CW)), int(rng.integers(0, CH))), int(rng.integers(1, 3)), (float(rng.uniform(50, 160)),) * 3, -1, cv2.LINE_AA)
o = cv2.GaussianBlur(o, (0, 0), 1.0); hh, ww = v.shape[:2]; y, x = 1395 - hh // 2, (CW - ww) // 2
mask = cv2.GaussianBlur(cv2.morphologyEx((v.max(2) > 12).astype('f4'), cv2.MORPH_CLOSE, np.ones((61, 61))), (0, 0), 1.5)[..., None]; r = o[y:y + hh, x:x + ww]; r[:] = r * (1 - mask) + v * mask
cv2.imwrite('vesta_whole.jpg', np.clip(o * np.array([.98, 1, 1.03]), 0, 255).astype('u1'), [1, 95]); print('Vesta', ww, hh)

# the same mountain with a clean sky: below the horizon the NASA picture, above it black with new stars (the 3D picture had a second outline and noise there)
a = cv2.imread('vesta_mountain.jpg').astype('f4'); b = cv2.GaussianBlur(a[..., 1], (0, 0), 3); hz = np.array([next((y for y in range(300, a.shape[0] - 60) if (b[y:y + 60, x] > 30).mean() > .93), 1100) for x in range(a.shape[1])], 'f4')
hz = cv2.GaussianBlur(cv2.medianBlur(hz[None].astype('f4'), 5), (0, 0), 6)[0]; Y = np.arange(a.shape[0])[:, None]; m = np.clip((Y - hz[None]) / 2.5, 0, 1)[..., None]; sky = np.zeros_like(a)
for _ in range(240): cv2.circle(sky, (int(rng.integers(0, a.shape[1])), int(rng.integers(0, 1250))), int(rng.integers(1, 3)), (float(rng.uniform(60, 190)),) * 3, -1, cv2.LINE_AA)
sky = cv2.GaussianBlur(sky, (0, 0), .8); sh = np.clip(a + .9 * (a - cv2.GaussianBlur(a, (0, 0), 3)), 0, 255); cv2.imwrite('vesta_mountain2.jpg', np.clip(sky * (1 - m) + sh * m, 0, 255).astype('u1'), [1, 95])

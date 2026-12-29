#!/usr/bin/env python3
"""Makes a generated photo sharper and twice (or more) as large with Real-ESRGAN, on the CPU, without an account.

  upscale.py IN.png OUT.png [--scale 2] [--model general|plus] [--denoise 0.5]

general: 5 MB, some seconds for a photo, keeps the grain; --denoise 0 keeps all of it, 1 smooths it away. plus: 64 MB, some minutes, draws more texture.
Never use it on a real photo that is shown as evidence: it invents fine texture. Needs torch (the same environment as img.py and matte.py).
Weights: github.com/xinntao/Real-ESRGAN (BSD-3-Clause), copies from huggingface.co/leonelhs/realesrgan."""
import os, sys, argparse, urllib.request, cv2, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
HERE = os.path.dirname(os.path.abspath(__file__)); DIR = os.path.join(HERE, '..', '.cache', 'models'); URL = 'https://huggingface.co/leonelhs/realesrgan/resolve/main/'


def weights(name):
    f = os.path.join(DIR, name)
    if not os.path.exists(f):
        os.makedirs(DIR, exist_ok=True); urllib.request.urlretrieve(URL + name, f + '.part'); os.replace(f + '.part', f)
    d = torch.load(f, map_location='cpu', weights_only=True); return d.get('params_ema', d.get('params', d))


class Compact(nn.Module):
    def __init__(s, nf=64, n=32, up=4):
        super().__init__(); L = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(nf)]
        for _ in range(n): L += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(nf)]
        s.body = nn.ModuleList(L + [nn.Conv2d(nf, 3 * up * up, 3, 1, 1)]); s.up = up

    def forward(s, x):
        o = x
        for l in s.body: o = l(o)
        return F.pixel_shuffle(o, s.up) + F.interpolate(x, scale_factor=s.up, mode='nearest')


class Dense(nn.Module):
    def __init__(s, nf=64, g=32):
        super().__init__(); s.conv1, s.conv2, s.conv3, s.conv4, s.conv5 = [nn.Conv2d(nf + i * g, g if i < 4 else nf, 3, 1, 1) for i in range(5)]

    def forward(s, x):
        a = lambda t: F.leaky_relu(t, .2); c1 = a(s.conv1(x)); c2 = a(s.conv2(torch.cat((x, c1), 1))); c3 = a(s.conv3(torch.cat((x, c1, c2), 1))); c4 = a(s.conv4(torch.cat((x, c1, c2, c3), 1)))
        return s.conv5(torch.cat((x, c1, c2, c3, c4), 1)) * .2 + x


class RRDB(nn.Module):
    def __init__(s): super().__init__(); s.rdb1, s.rdb2, s.rdb3 = Dense(), Dense(), Dense()
    def forward(s, x): return s.rdb3(s.rdb2(s.rdb1(x))) * .2 + x


class Plus(nn.Module):
    def __init__(s, nf=64):
        super().__init__(); s.conv_first = nn.Conv2d(3, nf, 3, 1, 1); s.body = nn.Sequential(*[RRDB() for _ in range(23)])
        s.conv_body, s.conv_up1, s.conv_up2, s.conv_hr = [nn.Conv2d(nf, nf, 3, 1, 1) for _ in range(4)]; s.conv_last = nn.Conv2d(nf, 3, 3, 1, 1)

    def forward(s, x):
        a = lambda t: F.leaky_relu(t, .2); f = s.conv_first(x); f = f + s.conv_body(s.body(f)); u = lambda t: F.interpolate(t, scale_factor=2, mode='nearest')
        return s.conv_last(a(s.conv_hr(a(s.conv_up2(u(a(s.conv_up1(u(f)))))))))


def upscale(im, model='general', scale=2., denoise=.5, tile=192, pad=12):    # BGR uint8 -> BGR uint8
    if model == 'plus': net = Plus(); net.load_state_dict(weights('RealESRGAN_x4plus.pth'))
    else:
        a, b = weights('realesr-general-x4v3.pth'), weights('realesr-general-wdn-x4v3.pth'); net = Compact(); net.load_state_dict({k: a[k] * denoise + b[k] * (1 - denoise) for k in a})
    net.eval(); H, W = im.shape[:2]; x = torch.from_numpy(im[:, :, ::-1].copy()).permute(2, 0, 1)[None].float() / 255; o = np.zeros((H * 4, W * 4, 3), 'f4')
    with torch.inference_mode():
        for y0 in range(0, H, tile):
            for x0 in range(0, W, tile):
                a, b, c, d = max(0, y0 - pad), min(H, y0 + tile + pad), max(0, x0 - pad), min(W, x0 + tile + pad); r = net(x[:, :, a:b, c:d])[0].permute(1, 2, 0).numpy(); y1, x1 = min(H, y0 + tile), min(W, x0 + tile)
                o[y0 * 4:y1 * 4, x0 * 4:x1 * 4] = r[(y0 - a) * 4:(y1 - a) * 4, (x0 - c) * 4:(x1 - c) * 4]
    o = np.clip(o[:, :, ::-1] * 255, 0, 255).astype('u1'); return o if scale == 4 else cv2.resize(o, (int(round(W * scale)), int(round(H * scale))), interpolation=cv2.INTER_AREA)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('src'); p.add_argument('dst'); p.add_argument('--scale', type=float, default=2); p.add_argument('--model', default='general', choices=('general', 'plus')); p.add_argument('--denoise', type=float, default=.5)
    a = p.parse_args(); im = cv2.imread(a.src); o = upscale(im, a.model, a.scale, a.denoise); cv2.imwrite(a.dst, o); print(a.dst, o.shape[1], 'x', o.shape[0])

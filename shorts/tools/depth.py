#!/usr/bin/env python3
"""Depth maps for photos, so that compose.py can move the camera through them.  depth.py PHOTO.png ...  -> PHOTO.depth.png (white = near)"""
import sys, os, urllib.request, numpy as np, torch, cv2
from PIL import Image
from transformers import AutoImageProcessor, AutoModelForDepthEstimation

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.cache', 'models', 'depth'); os.makedirs(D, exist_ok=True)
for n in ('config.json', 'preprocessor_config.json', 'model.safetensors'):             # Depth-Anything V2 Small, Apache-2.0, 99 MB; plain download, the hub client hangs behind some proxies
    if not os.path.exists(os.path.join(D, n)):
        urllib.request.urlretrieve(f'https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf/resolve/main/{n}', os.path.join(D, n + '.part')); os.replace(os.path.join(D, n + '.part'), os.path.join(D, n))
P = AutoImageProcessor.from_pretrained(D); N = AutoModelForDepthEstimation.from_pretrained(D).eval()
for f in sys.argv[1:]:
    o = os.path.splitext(f)[0] + '.depth.png'
    if os.path.exists(o):
        continue
    im = Image.open(f).convert('RGB')
    with torch.inference_mode():
        d = N(**P(images=im, return_tensors='pt')).predicted_depth[0].float().numpy()
    d = cv2.resize(d, im.size, interpolation=cv2.INTER_CUBIC); lo, hi = np.percentile(d, (1, 99)); d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1)
    k = max(3, im.width // 120) | 1; d = cv2.GaussianBlur(cv2.dilate(d, np.ones((k, k))), (0, 0), k * .6); cv2.imwrite(o, (d * 255).astype('u1')); print(o)

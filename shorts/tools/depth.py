#!/usr/bin/env python3
"""Depth maps for photos, so that compose.py can move the camera through them.  depth.py PHOTO.png ...  -> PHOTO.depth.png (white = near)"""
import sys, os, numpy as np, torch, cv2
from PIL import Image
from transformers import AutoImageProcessor, AutoModelForDepthEstimation

M = 'depth-anything/Depth-Anything-V2-Small-hf'; P = AutoImageProcessor.from_pretrained(M); N = AutoModelForDepthEstimation.from_pretrained(M).eval()
for f in sys.argv[1:]:
    o = os.path.splitext(f)[0] + '.depth.png'
    if os.path.exists(o):
        continue
    im = Image.open(f).convert('RGB')
    with torch.inference_mode():
        d = N(**P(images=im, return_tensors='pt')).predicted_depth[0].float().numpy()
    d = cv2.resize(d, im.size, interpolation=cv2.INTER_CUBIC); lo, hi = np.percentile(d, (1, 99)); d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1)
    k = max(3, im.width // 120) | 1; d = cv2.GaussianBlur(cv2.dilate(d, np.ones((k, k))), (0, 0), k * .6); cv2.imwrite(o, (d * 255).astype('u1')); print(o)

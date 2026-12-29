#!/usr/bin/env python3
"""Cuts the main thing (an animal, an aircraft, a person) out of real photos and clips: BiRefNet lite, MIT licence, on the CPU, about 9 s a frame.

  matte.py photo.jpg OUT.png                      one photo -> BGRA cut-out
  matte.py clip.mp4 FOLDER FROM TO                frames FROM..TO-1 of a clip -> FOLDER/NNN.png (frames that exist are skipped)
As a module: alpha(bgr picture) -> 0..1

The model (224 MB) is loaded from Hugging Face into .cache/models the first time. It needs about 7 GB of memory: never run it next to the photo generator, one of the two gets killed.
A real animal cut out of a real clip and put into a generated landscape looks far better than an animal that the generator has to invent (see projects/01-ant).
"""
import os, sys, urllib.request
import cv2, numpy as np

M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.cache', 'models', 'birefnet_lite.onnx'); URL = 'https://huggingface.co/onnx-community/BiRefNet_lite-ONNX/resolve/main/onnx/model.onnx'; _s = None


def alpha(im, n=1024):
    global _s
    if _s is None:
        import onnxruntime as ort
        if not os.path.exists(M):
            os.makedirs(os.path.dirname(M), exist_ok=True); urllib.request.urlretrieve(URL, M + '.part'); os.replace(M + '.part', M)
        o = ort.SessionOptions(); o.intra_op_num_threads = os.cpu_count(); _s = ort.InferenceSession(M, o, providers=['CPUExecutionProvider'])
    x = cv2.resize(im, (n, n), interpolation=cv2.INTER_AREA)[..., ::-1].astype('f4') / 255; x = (x - np.array([.485, .456, .406], 'f4')) / np.array([.229, .224, .225], 'f4'); y = _s.run(None, {_s.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[-1][0, 0]
    if y.min() < 0 or y.max() > 1:
        y = 1 / (1 + np.exp(-y))
    return cv2.resize(y, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC).clip(0, 1)


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 2:
        im = cv2.imread(a[0]); cv2.imwrite(a[1], np.dstack([im, (alpha(im) * 255).astype('u1')]))
    elif len(a) == 4:
        os.makedirs(a[1], exist_ok=True); c = cv2.VideoCapture(a[0]); i = -1
        while True:
            ok, f = c.read(); i += 1
            if not ok or i >= int(a[3]):
                break
            p = f'{a[1]}/{i:03d}.png'
            if i >= int(a[2]) and not os.path.exists(p):
                cv2.imwrite(p, np.dstack([f, (alpha(f) * 255).astype('u1')])); print(i, flush=True)
    else:
        print(__doc__)

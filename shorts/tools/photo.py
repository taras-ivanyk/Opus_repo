#!/usr/bin/env python3
"""Photorealistic pictures with FLUX.2 klein 4B (Apache-2.0) on the CPU: no account, no quota, 2-4 minutes per picture.

  tools/photo_setup.sh                 once: installs PyTorch and downloads the model (16 GB)
  .cache/ai/bin/python tools/photo.py JOBS.json OUTDIR
JOBS.json: [{"name": "storm", "prompt": "...", "seed": 5, "w": 768, "h": 1344, "ref": ["photo to edit.png"]}]
Run it in the background. Pictures that already exist in OUTDIR are skipped.
"""
import sys, json, os, time, gc, torch
os.environ.setdefault('HF_HUB_OFFLINE', '1')
from PIL import Image
from diffusers import Flux2KleinPipeline, Flux2Transformer2DModel, AutoencoderKLFlux2

D = os.environ.get('KLEIN', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.cache', 'klein')); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
J = [j for j in json.load(open(sys.argv[1])) if not os.path.exists(f"{out}/{j['name']}.png")]; t = time.time(); log = lambda *a: print(round(time.time() - t), 's', *a, flush=True)
pipe = Flux2KleinPipeline.from_pretrained(D, transformer=None, vae=None, torch_dtype=torch.bfloat16)
with torch.inference_mode():
    E = [pipe.encode_prompt(prompt=j['prompt'], device='cpu', num_images_per_prompt=1)[0] for j in J]
sch, tok = pipe.scheduler, pipe.tokenizer; del pipe; gc.collect()
tr = Flux2Transformer2DModel.from_pretrained(D + '/transformer', torch_dtype=torch.bfloat16); vae = AutoencoderKLFlux2.from_pretrained(D + '/vae', torch_dtype=torch.float32)
dec = vae.decode; vae.decode = lambda z, *a, **k: dec(z.float(), *a, **k)      # full precision here removes a faint grid from the picture
pipe = Flux2KleinPipeline(scheduler=sch, vae=vae, text_encoder=None, tokenizer=tok, transformer=tr, is_distilled=True); log('model ready')
with torch.inference_mode():
    for j, e in zip(J, E):
        ref = {'image': [Image.open(r).convert('RGB') for r in j['ref']]} if j.get('ref') else {}
        pipe(prompt=None, prompt_embeds=e, width=j.get('w', 768), height=j.get('h', 1344), num_inference_steps=4, guidance_scale=1.0,
             generator=torch.Generator().manual_seed(j.get('seed', 7)), **ref).images[0].save(f"{out}/{j['name']}.png"); log('saved', j['name'])

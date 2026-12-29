#!/bin/bash
# PyTorch for the CPU and the FLUX.2 klein model for tools/photo.py and tools/depth.py. About 5 minutes, 17 GB.
set -e
cd "$(dirname "$0")/.."; V=.cache/ai; M=.cache/klein
[ -x $V/bin/python ] || python3 -m venv $V
$V/bin/python -c 'import torch, diffusers, transformers, cv2' 2>/dev/null || { $V/bin/pip install -q --index-url https://download.pytorch.org/whl/cpu torch; $V/bin/pip install -q numpy pillow diffusers transformers accelerate safetensors sentencepiece opencv-python-headless; }
R=https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/resolve/main; mkdir -p $M/{transformer,text_encoder,tokenizer,vae,scheduler}
for f in model_index.json scheduler/scheduler_config.json transformer/config.json vae/config.json text_encoder/{config.json,generation_config.json,model.safetensors.index.json} \
  tokenizer/{added_tokens.json,chat_template.jinja,merges.txt,special_tokens_map.json,tokenizer.json,tokenizer_config.json,vocab.json} \
  vae/diffusion_pytorch_model.safetensors text_encoder/model-0000{1,2}-of-00002.safetensors transformer/diffusion_pytorch_model.safetensors; do
  [ -s $M/$f ] || { curl -sfL -C - --retry 5 -o $M/$f.part $R/$f; mv $M/$f.part $M/$f; }
done
echo "photo model ready: $(du -sh $M | cut -f1)"

# Drawings of L02: state
All 36 clips are done (`d/LINE_LETTER_word.mp4`, 1920x1080, 24 fps), `drawings.json` (labels, times), `drawings_sources.json` (address and licence of every texture), `d/drawings_1.jpg` (one of each place), `d/drawings_final.jpg` (two moments of every piece with the labels of drawings.json).

## Files
- `textures.py FOLDER` makes `tex/` from the photos (numbers in the file are Pexels ids; Earth and clouds from the npm package three-globe).
- `mat.py` material, light, words, lines, cut-outs. `earth.py` place 1. `places.py` places 2 to 8. `pieces.py` the 36 pieces.
- `pieces.py still 67@3 02@1.5` preview with labels; `pieces.py film 67 02` renders (3 processes, folder for parts in OUT); `make_json.py`; `check.py sheet`, `check.py calm`.
- They run from `work/L02-digging/d` (fonts are found from there). In `projects/` only the text files are kept, not tex/ and not the clips.

## Upright, 1080x1920 (for a Short)
Start with `SIZE=1080x1920`: picture size, middle of the shafts (CX = 626), place of the depth line (DL = 80) and the light follow. Tried with one still each:
- Everything as a parameter, looks right at once: `earth(cx, cy, R, t, hole)` with `dot`, `channel`; `air(t, y0, w, ..., solid=)` (the shaft with the man and the solid floor); `sign(t, kind, k, cx, R, yt)`; `well(t, yg, p, dig)`; `sinking(t, tip, L, wm)`; `sea(t, ys, p, zf, zm)`.
- Only partly: `lake(t, yg, p)` fits, but the lake (x 380 to 1840) and the top of the salt are fixed to the wide picture, so the shape is cut off. `bottom`, `hole`, `bore`, `drill` take position from CX and H, not tried upright.
- NOT upright: the pieces in `pieces.py`. Their numbers (heights, zoom ends, label places) are written for 1920x1080. For the Short write new pieces that call the place functions. Values that looked good: earth(500, 960, 520), air(w=560, y0=-2000, solid=1350) with the man 430 px high, sign(cx=540, R=300, yt=700). `film` and `still` take W and H from SIZE.
- For the last chapter use pieces 02, 57, 59 (fall), 61, 65 (air), 67 (landing) as models.

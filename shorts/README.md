# Shorts

Makes vertical science videos "You can't build X" and checks them before publishing. Claude runs it with the skill `daily-short`; `short-reviewer` judges every video, `short-improver` repairs it.

```
setup.sh            tools, voice model, fonts, jazz (30 s)
tools/tts.py        script.txt  -> voice.wav, seg.json
tools/nasa.py       real 4K footage, public domain
tools/pexels.py     real 4K stock footage (Pexels licence), ids come from a web search
tools/commons.py    real footage and photos from Wikimedia Commons: several searches, one sheet, only usable licences
tools/look.py       one contact sheet from anything: pictures, folders, videos on disk or on the web (use it instead of own scripts)
tools/cut.py        cuts pieces out of any video on disk or on the web, several in one call
tools/photo.py      photorealistic pictures on the CPU (tools/photo_setup.sh first)
tools/layers.py     one thing in a photo moves (a mountain sinks), the rest stands still
tools/matte.py      cuts a real animal, aircraft or person out of a photo or clip (BiRefNet, needs 7 GB of memory)
tools/upscale.py    makes a generated photo sharp and up to four times as large (Real-ESRGAN, some seconds)
tools/globe.py      a real full-disc photo of a planet becomes a turning globe
tools/compose.py    edit.json   -> final.mp4, or previews with --stills
tools/qa.py         technical check and frames for the reviewer
tools/listen.py     speech recognition listens to the finished video: is every word understood over the music?
tools/stats.py      compares the published videos at the same age and says which hook works
tools/long.py       horizontal video of 8-10 minutes from plan.json (skill weekly-long)
tools/comments.py   prints the public comments under a video (skill channel-comments)
topics.json  long.json  music.json  lessons.md
projects/           script, edit and sources of every video    work/  files, not in git
```

## Project files

`script.txt`: one phrase per line, `text|pause`. `meta.json`: `title`, `description`, `tags`, `category`, `ai`, `facts[{claim, source}]`. `sources.json`: `{"file.mp4": {"licence": "public domain (NASA)", "from": "...", "url": "...", "credit": "only for CC BY"}}`; allowed licences: public domain, CC0, CC BY, Pexels, Pixabay, Adobe Stock (free collection), `AI: model name`, own.

`edit.json`, times in seconds, 24 frames per second:

```json
{"highlight": ["words shown in yellow"],
 "music": {"file": "../../.cache/music/10.mp3", "start": 0, "db": -13},
 "shots": [{"src": "a.mp4", "in": 0.2, "from": 0, "to": 2.33, "speed": 1.0, "px": [0.5, 0.45], "py": 0.5, "zoom": 1.0,
            "shift": 0, "flip": false, "reverse": false, "sound_db": null,
            "grade": [{"name": "cold", "k": [0, 1]}], "fx": [{"name": "rain", "from": 39.3}]}],
 "hud": [{"type": "hook", "from": 0, "to": 2.3, "l1": "YOU CAN'T FLY THIS", "l2": "TO SPACE", "color": "yellow", "s1": 150, "s2": 230, "y": 300}],
 "sfx": []}
```

- Shots follow each other without gaps. `[a, b]` means a slow change from a to b during the shot.
- A 16:9 source is cut to its middle third. `px` = (centre of the object, 0-1, minus 0.158) / 0.684.
- `shift` moves the picture down by that many pixels and stretches the sky above it, to make room for text.
- Photos: run `.cache/ai/bin/python tools/depth.py photo.png` first, then give the shot `"dolly": [0, 0.14]` (camera moves in, `[0.14, 0]` out), `"pan": [[-14, 0], [14, 0]]` (sideways, in pixels) and, for leaves, grass or water, `"wind": 6` or `{"k": 12, "area": [[0, 0, 0.35, 1]], "root": 1.0}` (only in those boxes, still at the root). `fx` puts rain, snow, dust, embers or fog into the air; `k` is the strength.
- `"move": [...]` makes something inside a photo really happen, made from the photo's own pixels: `spin` (a wheel turns), `squash` (a mountain sinks and spreads), `close` (a hole gets narrower), `drop` (a part slides). Parameters stand above `moves()` in `compose.py`. Ask for a photo that suits the move: the whole mountain in the frame, the wheel seen exactly from the front, the hole exactly from above. `"blur": 3` adds motion blur.
- `"shake": [{"at": 5.9, "k": 16, "len": 1.0}]` (top level) shakes the camera at an impact. `"cap_at": {"water snap.": 28.1}` (top level) starts one caption at the exact moment of its word. `"hold": true` keeps a label to the last frame without fading.
- `speed` below 0.97 adds in-between frames. Below 0.5 it shows.
- Texts: `hook`, `stat` (small line, big line), `tag` (label at `x`, `at`), `line` (dashed line at `at`). Free zone: 140-1520 px from the top, captions sit at 1330.
- Grades: cold, warm, storm, dead, brown. Sounds: only real recordings with a visible cause (`"name": "file"`, see `sound.md`); the synthetic ones (whoosh, boom, snap, rain, surf, wind, rocks) are not used any more. `tools/hear.py` names every effect it finds in a finished film.

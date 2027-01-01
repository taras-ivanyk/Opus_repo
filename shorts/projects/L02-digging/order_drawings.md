# Order: the drawings of the film "What Happens If You Keep Digging Down"

Horizontal, 1920x1080, 24 frames a second, 8.8 minutes, calm, slow piano. Work folder /home/user/Opus_repo/shorts/work/L02-digging. In `shots.json` every picture with kind `drawing` (36 pieces, about 165 seconds) is yours; the voice is fixed: `seg.json` has start and end of every line, `voice.wav` the sound, `script.txt` the story. Real footage for the other pictures is being collected by others; an editor puts everything together afterwards.

## What they must look like
The owner's words about earlier films: too many inserts nobody understands. These drawings replace what nobody can film, so they have to be clearer and more beautiful than footage.
- **One world, eight places.** Always the same look: a cut through real material. Rock, chalk, salt, water, air, fire are REAL photographic textures (free photos from Pexels: chalk cliffs near Brighton, salt mine wall, granite, olivine or dark green rock, lava or molten iron, water surface), lit from one side, dark towards the edges, a little grain. On top of it only thin clean lines and few words in the channel's font (Barlow Condensed, .cache/fonts). No cartoon, no icons, no clip art, no flat vector colours, no 3D models, no generated pictures.
- **One thing changes per picture**, slowly, and it is the thing the sentence says. Readable within one second without sound (`mute` says what must be understood). At most two labels at the same time, never smaller than 44 pixels, none in the lowest 120 pixels.
- **True to scale** wherever it says so; where a width cannot be true (a shaft one metre wide in 392 metres), say it once small: WIDTH NOT TO SCALE. A thin vertical depth line with its number is the thread of the whole film: the same form, place and font in all pictures.
- People are small cut-outs from one real photo (from behind, helmet or jacket, no face), always the same figure.
- Calm camera: a slow push, a slow move down. No jerks, no flashes, nothing that blinks.
- The Earth cut open: outside the real Earth (a picture with the disc is in work/05b-rope, see disc.py and src; NASA or NOAA), inside the layers true to scale (surface 6,371 km, iron from 2,900 km, solid iron from 5,150 km down), rock dark green-brown, liquid iron glowing, the inner core brighter.

## The places (build each once as a function with parameters, then render the pieces)
1. Earth cut open: lines 2, 31, 46, 48, 49, 56, 57, 59
2. Well in the chalk: 7, 8, 9, 11
3. Lake over the salt mine: 13, 15
4. Shaft with the column of air: 19, 20, 61, 65, 67 (20 and 61 must be recognised as the same thing: line 22 says "Remember that air")
5. Borehole in rock: 27, 28, 29, 30, 33, 36, and the glowing wall of 58
6. Sea floor and crust: 38, 41, 42
7. Iron that sinks in rock: 52, 53, 54
8. Three signs, water, rock, air: 16, 37, 68 (strong simple pictures: the same round hole seen from above or cut open, closed each time by something else; in 68 all three side by side)
Line 34: two bars of real drill pipe instead of a chart.

Numbers: only from `facts.json` and `calc.py`. Estimates and calculations carry the word ESTIMATE or CALCULATION as in `shots.json`.

## Way of working
1. First the textures and one still of each place, all eight on one sheet (`drawings_1.jpg`, tools/look.py). Look at it as a stranger and as a film maker: would this stand in a good documentary? Repair until yes. Only then movement.
2. Render the pieces as `d/LINE_LETTER_word.mp4`, length = time of the line part (`sec`, adjusted to the real time in seg.json) plus 1.5 seconds, the change happens when the word is spoken (word times: tools/listen.py writes them, or estimate from the line).
3. Put words that belong to the picture into the picture only when they move with it (numbers that count, marks on the depth line). All other words go into `drawings.json` as `label` with position and second, the editor sets them.
4. `drawings.json`: a list with `line`, `file`, `seconds`, `starts` (second in the film), `shows`, `label` (list of text, x, y, from, to, size), `hit` (second in the clip at which the important change happens), `to_scale` (what is true to scale and what is not), `sources` of the textures with address and licence.
5. At the end one sheet with two moments of every piece (`drawings_final.jpg`), checked once as a stranger without reading the script.

Tools: Python with numpy, OpenCV, PIL in shorts/.cache/venv/bin/python (run from /home/user/Opus_repo/shorts), look.py, cut.py, pexels.py (photo address: https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg, ids through WebSearch with allowed_domains pexels.com). The drawing scripts of the last films (projects/L01-elevator/draw.py, projects/05b-rope/space.py) show how clips are written; look only at the parts you need.

Rules: no command longer than 4 minutes, longer renders in the background with a log and a look every 3 minutes; at most three processes at a time, others use the processor too. Render at 1920x1080 directly, no 4K. Write `state.md` in `d/` after every place (done, next), so that a fresh helper can go on. If your context passes 260,000 tokens, finish the place you are at, write the state and stop. Your own scratch folder: /tmp/claude-0/s/550954152888/scratchpad/dig_draw. No tool that may ask the owner for a permission. Do not commit, do not publish. The repository is public: nothing about the owner in any file. At the end copy the scripts, drawings.json and order files to shorts/projects/L02-digging.

Last message, short: how many pieces are done, which are weak and why, what the editor must know.

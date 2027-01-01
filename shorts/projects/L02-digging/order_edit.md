# Order: edit the film "What Happens If You Keep Digging Down" (L02)

Horizontal, 1920x1080, 24 frames, 8.8 minutes, for Sunday 10 January 2027, 16:05. Work folder: /home/user/Opus_repo/shorts/work/L02-digging. The voice is finished (`voice.wav`, `seg.json`, `script.txt`), so are the pictures. You put the film together until it can go to an independent reviewer. Read first: .claude/skills/weekly-long/SKILL.md (stages 3 and 4), shorts/sound.md, shorts/lessons.md (the newest third), the head of shorts/tools/long.py (format of plan.json). Model for plan.py, music and labels: shorts/projects/L01-elevator/plan.py, music.py.

## Material
- `shots.json`: per line what a stranger must see and understand. `script_review.json`: weak lines, pronunciation.
- Footage and photos: `src_A.json` (lines 1-16), `src_B.json` (17-37), `src_C.json` (38-56), `src_D.json` (57-68), `src_E.json` (Adobe Stock, fills gaps of A and B), files in `src/`. Fields: shows, fits, label, moment, licence, credit. First choice first; alternatives are named there.
- `wm/`: pictures from Wikimedia that arrived later; licence, author and use stand in `src_C.json` under `why` of the lines 40, 42, 43, 44, 45, 51, 55 (Steinbeck, sediment cores, pillow lava, peridotite, green sand, diamond, fissure, Lehmann, seismograph). Check licence and content of each before use (one sheet); no SA, NC, ND.
- Drawings: `drawings.json` (36 clips in `d/`, all words in `label`, `starts` and `hit` say where they belong), read the notes in `d/state.md`.
- Generated pictures, two only, both labelled: `gen/10_cracked_floor.webp` (line 10, second picture: the floor breaks, label "GENERATED PICTURE" small) and `gen/67_solid_air.webp` (line 67: the landing, label "CALCULATION"; use it as the last strong picture after the drawing of line 65, the drawing of 67 with the depth line directly after it). Slow push, nothing else.

## Gaps
4.2, 4.3, 5.2, 6.1, 7.2, 14.2, 19.1, 26.2, 30.2, 33.2, 35.2, 36.1, 40.1, 51.1 and a few more have no picture. In this order: (1) give the time to the other picture of the same line, if it still fits the sentence for that long (a photo at most 6 s, a clip at most 8 s); (2) for 14.2 (Lake Peigneur, 29.98 N 91.98 W) and 30.2 (Kola site, 69.396 N 30.61 E) make a real satellite picture from the public Landsat archive as in projects/24-atlantic/sat.py, colours natural, a thin ring around the place; (3) one search in Pexels, several subjects in one step (ice in an ice factory, trench with struts, edge of a pit breaking off, water seeping into a hole in sand, a plain white plate from above, press in a laboratory); (4) otherwise a longer neighbouring drawing. Never a picture of something else without a label, never the same picture twice except where shots.json wants it (the three signs, the Earth cut open, the air column).

## The film
- The picture changes on the word, every 2.5 to 7 seconds, never at the same rhythm for long. Photos move slowly (push, pull, `dolly` with depth when it helps); neighbouring pictures differ in size and light. One calm colour mood: a little darker and cooler than the stock material, skin and fire natural. Cross fades only between places (chapters), otherwise hard cuts.
- Chapter changes: one second of calm with the depth line or a wide picture and the depth as a big number (392 m, 4 km, 12 km, 40 km, 2,900 km, ?), the same form every time: the viewer travels down.
- Labels: channel font, at most two at once, none over the subject, readable on a phone, none in the lowest 120 pixels. All labels of drawings.json, the honest labels of the src files, miles and Fahrenheit where shots.json asks for them.
- Music: slow piano and strings, calm, serious, the owner likes "Immersed"; three to five tracks from music.json, two of them new for the channel's long films, a new one at a chapter, the last one ends on its own last note after the last word; distance to the voice 10 to 13 LU. No synthetic effects, no whooshes, no booms. Real sounds only where the cause is visible and only if they are quiet and clean (water in the shaft, wind in the hole); leave them out if in doubt.
- End: the last sentence over the three signs, then the small disc of sky seen from the bottom of the well for about three seconds until the music has ended.

## Steps
1. `plan.py` -> `plan.json`, `sources.json` (every file with licence, credit, address, command), credits of all CC BY files and music into `meta.json` description, chapters.
2. `long.py ... build --stills`, look at the sheets, repair. Check with the sheet beside the script: does every picture show what the sentence says?
3. Full build in the background, `long.py ... check`, tools/listen.py, tools/hear.py (in parts as in projects/L01-elevator/hearparts.py), true peak below -1 dB, no jumps between left and right above 0.3.
4. One look at the whole film as a stranger (sheet every 3 seconds, without the script): note every picture you cannot explain, repair it.
5. Three thumbnails 1280x720 from gen/67_solid_air.webp (a cleaner, higher crop of the shaft; words SOLID AIR, or 300 km DOWN), readable at 160 pixels, as thumbs/a.jpg, b.jpg, c.jpg.

Rules: no command longer than 4 minutes, renders in the background with a log and a look every 3 minutes, at most three processes (another helper may render too). look.py for sheets, cut.py for cuts. state.md after every step. If your context passes 280,000 tokens, write state.md and stop. Scratch folder: /tmp/claude-0/s/550954152888/scratchpad/dig_edit. No tool that may ask the owner for a permission. Do not commit, do not publish. The repository is public: nothing about the owner in any file. Copy the text files to shorts/projects/L02-digging at the end.

Last message, short: length, share of real pictures, what is still weak (with times), the checks with numbers.

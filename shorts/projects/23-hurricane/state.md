# 23 Hurricane in the chain form: state on 1 January 2027

Finished: `script.txt`, `meta.json` (title, description, facts, objections, links, first sentences), `shots.json`, `calc.py`. 
`hooks.json` and `objections.md` belong to the old 40-second script (its text is in git); the new objections are in `meta.json`.

## Uncertain
1. **The film on the sea** has the weakest sources: a patent application and an article by one of its authors, no reviewed paper. The wind at which it breaks up is given as 10 m/s in one and 13 to 14 m/s in the other; "a strong breeze" (Beaufort 6) covers both.
2. **"More than half a billion tonnes"** is NOAA's example for one eye (20 km radius, category 5 to 2), not a number for every hurricane.
3. **72 bombs a day** uses NOAA's own comparison, the low end of its estimate. A specialist may say: far more. Nobody can say: fewer.
4. **Not used on purpose**: the press release of the cooling study says that the energy equals "more than 100 times" what the United States used in 2019. Our own calculation gives 1.6 times (21,000 km³ by 2 °C = 1.7 × 10^20 joules). Do not put this number on the screen.
5. **The end of a hurricane**: three ways, not all. Wind that changes with height is missing in the voice.
6. This question became famous through politics. No politician, no quotation, no hint in picture, title or comment. No damaged houses, no people in danger, never a storm that is known for its victims. Best storm for the whole film: Hurricane Kristy (October 2024, eastern Pacific), as far as we remember category 5 with 260 km/h, far from any land, no damage: check that in the report of the National Hurricane Center before it gets a label.
7. The pages were read through search results, not opened one by one. Wikimedia Commons was too busy on 1 January and answered only one search (satellite films of hurricane eyes, public domain, named in `shots.json`): the view from inside the eye, Ivy Mike, the Stormfury aircraft and Debbie 1969 still have to be found and their licences checked.

## For the editor
- Everything depends on the first picture: the blue hole from inside, filmed from an aircraft. If no film exists, take a photo of the eye wall and move through it (tools/depth.py).
- After every plan the same calm picture of the spiral with the same number: that is the joke, do not explain it.
- The second hook is line 5, the turn is line 11 (radioactive, then a short silence), the serious place is line 25: no wind number, no effect.
- Simulation in line 22: the picture is a NASA simulation, not the one of the study.

# Film finished, 1 January 2027
`final.mp4` 84.8 s. Order: `scenes.py NAME` (own scenes), `mk.py` (edit.json; splits seg_raw.json into seg.json), `compose.py`, `shrink.sh` (file below 95 MB, true peak below -1 dB). gen/jobs.json = the two generated pictures (first and last shot).
Wikimedia: originals were refused for 10 minutes at a time, ready-made sizes (thumb 1280 px, transcoded 480p/720p webm) came through with patience.
The clip from inside the eye is Hurricane Irma, 2017 (NOAA): named in sources.json, not on the screen and not in the description.

# Repair after review 1, 1 January 2027
Order now: `s/voice2.py` (two lines spoken again into `s/voice1.wav`, writes voice.wav and seg_raw.json) → `scenes.py NAME` → `mk.py` (seconds are those of the first recording, `m()` moves them) → `s/final.sh` (compose, shrink, qa, listen, hear).
`scenes.py inflow` takes about two minutes: run it in the background.
Internet Archive and noaa.gov are closed here, Commons search answered 429. The house film exists here only in 322x240.
Not in the film any more: cut, cover, engine, blast, gauge, pipe, plane, road, film, calm, empty. `src/foam.mp4` has no known source: do not use it.
Repaired film: 85.0 s, 62.9 MB, qa 0 errors, -14.3 LUFS, peak -1.7 dB, listen 0 wrong words, music 13.4 LU below the voice. Sheet of the changed shots: sheets/repair1.jpg.
`hear.py` beside another render: start it with T=2 OMP_NUM_THREADS=2 OMP_WAIT_POLICY=PASSIVE, otherwise its threads wait for each other for 20 minutes.

# 16 Jupiter in the chain form: state on 1 January 2027

Finished: `script.txt`, `meta.json` (title, description, facts, objections, links, first sentences), `shots.json`, `calc.py`. No voice, no picture yet.
`hooks.json` and `objections.md` belong to the old 40-second script (its text is in git); the new objections are in `meta.json`.

## Uncertain
1. **The layer as warm as a living room** is our own calculation from the two ends of the probe's measurement (166 K at 1 bar, 428 K at 22 bar). No page was found that names the depth of 20 °C. Error a few kilometres; the cloud tops themselves lie 10 to 20 km above the 1 bar level, so "about 80 km" only stands on the gauge, not in the voice.
2. **Balloon with a reactor**: a thought experiment with round numbers (8 tonnes, 50 m). The voice says "on paper". Pure hydrogen would float without heat, but weakly: see the objections, this comment will come.
3. **Melting depths** (200, 640, 850 km): the measured profile continued downwards, perhaps 10 percent off. Label: OUR ESTIMATES.
4. **Wind**: two numbers from NASA sources (530 and 610 km/h). "More than five hundred" fits both.
5. **"The biggest ocean in the solar system"** is NASA's wording for liquid hydrogen. No water, no shore.
6. The pages were read through search results, not opened one by one.

## For the editor
- The weakest picture is the best idea: the armchair in the clouds (lines 12, 13, 20). If it looks like a sticker, replace the chair by a real thermometer at 20 °C hanging in the haze, and the slipper by the red balloon.
- The second hook is line 6 (hotter than the Sun), the turn is line 25 (the signal dies), the quiet place is line 30 (no sound at all).
- Lines 1, 31 and 32 show the same balloon in different light. The last picture is not the first one.
- Never flames after line 10: nothing burns on Jupiter. The burner in line 17 and the candle in line 18 are on Earth, and that is the joke.

# Film finished, 1 January 2027
`final.mp4` 91.8 s. Order: `scenes.py NAME` (own scenes), `mk.py` (writes edit.json; it splits seg.json, so copy seg_raw.json over seg.json first), `compose.py`, `shrink.sh` (file below 95 MB). gen/jobs.json = the two generated pictures.
The heart balloon replaces the plain red one (the best real clip with a hand). Instead of a slipper the heart falls past the chair; instead of a glass balance it sinks through the clouds.

# After review 1 (1 January 2027): 85.25 s, this replaces what stands above
Order of rebuilding: `voice_cut.py` (voice_raw.wav -> voice.wav, the two wind sentences out), `cut16.py` (clean cut-outs of hand, heart, silver balloon, chair; BiRefNet, 7 GB, masks kept in .matte), `scenes.py NAME,NAME`, `mk.py` (reads seg_raw.json, writes seg.json and edit.json; its seconds are those of voice_raw.wav and are moved by itself), `compose.py`, `shrink.sh`.
New scenes: opener, melt, deeper, fog, sea, whole, splash. New clip: loaded log truck from above (Pexels 2711305, turned by 90 degrees). Shadows of drift2 darkened (logo gone).
Open: TOMORROW: NUKING A HURRICANE only if film 23 really comes the next day, otherwise NEXT:. The registration letters inside the hot-air balloon (47 to 49 s) are faintly readable, mirrored.

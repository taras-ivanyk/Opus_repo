# 24-atlantic, second version, 1 January 2027 (final.mp4). Repaired after review_1.json (verdict "fix"), not yet reviewed again, not published. The first version is final_v1.mp4.

Slot: Saturday 2 January 2027, 09:20 Warsaw. Hook kind `number`: LONGEST BRIDGE SPAN: 2 km / ATLANTIC: 3,000 km. Music 14 (Gothamlicious). No effects, no generated pictures (`ai`: false). Voice, script and music are those of the first version.

## How it is made (all scripts run in this folder)
tts.py -> `mk.py` (edit.json, caption entries of seg.json; times in frames) -> compose.py. `mkmeta.py` (meta.json from meta_v1.json, sources.json), `shotlist.py` (shots.json, hooks.json).
Plates: `small.py opener` (opener), `globe.py` (line Canada-Ireland), `depth.py` (section through the sea; `depth.py dive` = the camera goes down along one tower), `plates.py` (float_full, hood, sign_full; `plates.py bridge` = last shot), `storm.py` (storm1, storm2; with .cache/ai/bin/python, 15 minutes), `sink.py` (satellite picture, the west half sinks, then the whole fjord), `sat.py` (satellite pictures), `waves.py` (low.mp4, high.mp4: Port Tudy), `up.py` (Real-ESRGAN for the photos).
Satellite pictures: `sat.py` out of one Landsat 8 scene (public domain, gs://gcp-public-data-landsat, LC08_L1TP_047027_20210529_20210608_01_T1) -> src/l8_*.png, src/l8_near_x4.jpg. Sentinel-2 would be free, too, but its licence is not on the list of the channel (qa.py).

## Changed after the first review
- "sank": the bridge as a thick line exactly on the real one (the old NASA picture ended 12 km west of it), the west half breaks into pieces and goes down; the rebuilt west half is taken out of the picture. Then the camera pulls back to the fjord, one shot instead of two (20 shots now).
- "they did": the road on its pontoons without the submarine. "Then in 1979, one storm": the biggest wave of the storm clip. "Too deep to stand": dive along the tower. "Too rough to float": a wave swallows the walkway. Diver and trawler are gone.
- Lighthouse: Port Tudy, Groix (tower 10 m, ibiblio), calm day; the drawn waves roll in, dashed line at 5.0 m.
- Opener from second 8.95 of the clip; globe and boards fade to dark, nothing mirrored; labels ONE WAVE and A SYMBOL, BUT A REAL ONE are gone.

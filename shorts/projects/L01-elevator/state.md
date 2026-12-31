# L01 repair 1, state (31 Dec): DONE, waits for the second review
final.mp4 = the repaired film (7.7 min, 111 shots); final_v1.mp4 = the film of round 0. long.py check: no errors. preview.mp4, thumbs/final.jpg ready.
Order of the scripts: mk.py -> shots_merged.json, sources.json; plan.py -> plan.json; tools/long.py build. New pictures: draw.py SCENE SECONDS (lengths in the sources), fix6.py heli|ship|mug, thumbfinal.py.
lineshift.py: never run it again. After a change of the voice: chapters.txt into the description of meta.json.
Changed tools: "tail" in tools/long.py; tools/compose.py takes a track shorter than 5 s between two others.

# Repair 2 (sound, pictures, ending), stopped 31 Dec about 18:05 UTC
DONE: final.mp4 = repair 2, first full build (464.0 s, 324 MB, 106 shots); long.py check: no errors, -14.2 LUFS. final_v2.mp4 = the film before. Share (share.py): generated 11.0 %, real footage 43.0, real photos 17.8, own drawings 28.2. No sound effects. meta.json: real/generated list and music credits are new.
Order of the scripts: music.py (-> mus/N/ID.wav) -> mk.py -> plan.py -> long.py build. draw.py has the new scenes ask and drop; vest.py makes vest.jpg.
Music: 12 Immersed 0-113 s, 11 Ossuary 7 113-259.5, 20 Eternal Hope 259.5-309.7, 01 lift tune 309.7-313.3 (its own last bars), 15 Space 1990 313.3-408, 20 Eternal Hope 408-464 (last chord 457.75, rings, dies away).
hear.py is too slow for the whole film: hearparts.py OUT cuts it into 5 parts, then hear.py OUT/N. Heard: part 1 music 11.9 LU below the voice, part 5 12.9, end dies away, no holes; 3 "effects" at -20 to -22 dB (90.4, 98.3, 451.6 s), none was laid: probably what the limiter or the coder leaves over. Part 3 (with the lift tune) 12.4 LU; its two "effects" at 310.7 and 312.2 s at -15 dB lie inside the lift tune, look whether it is too loud; its "cut off" is only the cut between the parts. Parts 2 and 4 not measured.
HALF FINISHED: levels in plan.py lowered after the build (12: -13, 20: -13.5), so plan.json is newer than final.mp4 -> one more build (4 min, in the background, log render.log). tools/listen.py was started, result not read.
NEXT: build; long.py check; look once at qa/full_*.jpg (changed after the last look: candle 0:51, vest 2:39 and thread 2:48 with labels, ship 6:14, meteor 6:42); hear.py on the parts; listen.py; loudness curve over the whole film; preview.mp4 (720p, under 50 MB; the present one is OLD); copy the text files to projects/L01-elevator (also music.py, vest.py, share.py, hearparts.py).
New footage: f01 sugar (Pexels 6546261), f02 sugar cubes (5987613), f03 lift view (5080921), f04 Artemis II launch (NASA), px5504455 dishes, px30082138 candle, px320335 piano strings, vest.jpg (9099796), px15937623 thread, px4792290 two sheets, p_meteor (NASA NHQ202508030001); from the old cuts a25, b09, c11, c20.
Weakest: golden sewing thread for Zylon 2:48; two microscopes 3:18 and 3:53; result card 7:14 with an empty middle for 4 s.

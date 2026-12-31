# Repair of the skyscraper Short (goes out tomorrow, Friday 1 January, 09:20)

Read: `review_1.json` in this folder (what is wrong, with seconds and repairs), then `.claude/skills/daily-short/SKILL.md` sections 2 to 4, `shorts/sound.md`, `shorts/README.md`, and in this folder `script.txt`, `edit.json`, `meta.json`, `sources.json` and the drawing scripts. Carry out every point of the review; decisions of the producer where there is a choice:

1. **Opening.** Shot 1 at most 1 s, the tower already in motion; the camera rises along a slim dark silhouette of the impossible tower (own drawing on the real Dubai picture, true to scale, hazy, quiet), the yellow line beside it lands on `5 km` with the word. Hook text stays.
2. **Concrete.** Shot 3 goes. The line of the opening climbs on to `9 km` on the word "nine".
3. **The rope.** New sentence: `Past five hundred metres, a steel rope mostly lifts itself.|.2` Label `ONE RIDE IN A TOWER` / `500 TO 600 m`. The label with 70 % only if two sources confirm the number (WebSearch), in words a stranger understands; `PEOPLE: UNDER 10 %` goes.
4. **Wind, ropes, stop (the disaster of the film).** One own drawing in the flat style of the floor plan at the end, about 4 s, understood without sound: section through the top of a very tall tower; the tower leans a little to one side and back in the wind; the long rope in the shaft swings wider and wider and beats against the wall; the cabin jerks, stops, its lamp turns red; the camera goes in on the cabin: the little man of the last picture stands in it ("With you in it."). The same little man then sits in the last free square at the end. Nothing childish: dark background, few colours, the same tiles.
5. **New York.** A clip without one famous tower in the middle; label `A NEW YORK TOWER, 2019` / `STUCK FOR 85 MIN`.
6. **Glass elevator** instead of the dirty window: seen from outside, rising.
7. **Stairwell** with ten or more floors, no ground visible.
8. **Tagline** `A NEW IMPOSSIBLE THING EVERY DAY` not in the key sentence but over the stairs at "Take the stairs?".
9. **Floor plan.** `OFFICE TOWER, GROUND FLOOR`, small `OUR ESTIMATE`; a thin tower bar at the side grows to 5 km while the percentage runs.
10. **Brands and faces**: paint out the marks on the helmet and the sign on the building; no part of a face.
11. **Highlights**: `can't` instead of `you`; `you` only in "With you in it".
12. **Music.** The owner chose piano and strings for the last video. Here: id 16 (Light Thought var 1, electric piano, curious) laid by the rules of `sound.md`; if it does not measure well, id 20 (Eternal Hope). No effects.
13. `shots.json` and `hooks.json` brought up to date or deleted.

Rules: real footage stays above two thirds of the time; no generated picture; no logos; few large steps; look at pictures as sheets; look with `ps` before a render, another agent uses the machine. New voice with `tools/tts.py PROJECT` (default speed). Finish: stills, full render, `tools/qa.py` without errors (read the whole list), `tools/listen.py`, `tools/hear.py`, mute test on `qa/cold_*.jpg`, file under 90 MB, text files to `shorts/projects/26-skyscraper`. No git, nothing published, no further agents.

Final answer, at most 15 lines: what of the review is done, what not and why; length; result of the three checks; the weakest moment with its time.

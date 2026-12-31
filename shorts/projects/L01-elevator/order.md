# Order: finish repair 1 of the elevator film

You are the editor of a horizontal YouTube film of about 7.5 minutes, "Why We Still Can't Build a Space Elevator". An independent reviewer said "fix". Another editor began the repair and stopped because of a token limit; you finish it.

Working folder `/home/user/Opus_repo/shorts`, film folder `work/L01-elevator`. Read first, completely:
1. `work/L01-elevator/state.md`: where the work stands, what is half finished, what comes next.
2. `projects/L01-elevator/repair_1.md`: the decisions of the producer. They count where they differ from the review. One correction: Moon cable of steel 8.3 t (spoken "about eight tonnes"), Kevlar 100 kg, Zylon 48 kg, balance point about 56,200 km above the surface.
3. `projects/L01-elevator/review_1.json`: 38 problems with time, shot number and repair (numbers of the reviewed version, `final_v1.mp4`).
4. The docstring of `tools/long.py`; in the film folder `mk.py`, `plan.py`, `part_a.json`, `part_b.json`, `part_c.json`, `draw.py`, `meta.json`; from `sources.json` only the entries you need.

Then do NEXT 1 to 5 of `state.md`, all of it, blockers of the review first. After each of the five points write the new state into `state.md`, so that somebody else could take over.

Rules
- You are the only one using the processor. Python: `.cache/venv/bin/python`; photos and enlarging: `.cache/ai/bin/python`. The six photos of `photos6.json` are ready and enlarged in `ph/`: take the better one of each pair.
- Looking at pictures costs the most. Put stills together into sheets (at most 1600 px wide) and look at every sheet once; a new drawing once at full size. Do not open old pictures again without a reason. Short outputs (`| tail`).
- Every drawing must be understood by a stranger in three seconds. One look for all: black sky, white cable, yellow numbers, orange satellites, red for what breaks, texts at least 48 px. One idea on the screen at a time, no text over the thing it names, `TRUE SCALE` only where it is true. Curves of a real calculation where numbers are shown.
- Real footage first. No two similar pictures in a row, no clip twice, 2.5 to 7 seconds per shot, the most surprising picture first.
- Never run `lineshift.py` again. Keep `final_v1.mp4`.
- Jobs longer than a minute run in the background; do not start two heavy ones at the same time.
- No git, nothing published, no other folders, no further agents.

Finish: `long.py L01-elevator build --stills` and look, `long.py L01-elevator build`, `long.py L01-elevator check` without errors, `tools/listen.py`, new `preview.mp4` (720p, under 50 MB), `thumbs/final.jpg` (1280x720, under 2 MB, readable at 160 pixels), then copy all text files (also `draw.py`, `photos6.json`, `state.md`) to `projects/L01-elevator`.

Final answer, at most 25 lines: length, size and result of the check; which points of the review are done, which are not and why; the three weakest moments that remain, with the time.

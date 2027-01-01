# Repair 3 of the elevator film (publication Sunday 3 January, 16:05)

Read `review_2.json` (17 problems with time, reason and tested repairs), then `state.md` from "Repair 2" on, then mk.py, plan.py, draw.py, music.py as far as needed. Carry out all 17 repairs; where the reviewer gives a choice:

1. **New opening (problem 8, the most important change).** The film starts with the promise of title and thumbnail. New first two lines of script.txt: `This is a space elevator.|.25` and `Made of the best steel you can buy, its cable alone would be heavier than the Sun.|.6` Picture: the climbing cabin (d_climb.mp4, from the first frame in motion) with the label `A SPACE ELEVATOR`, then the scene with the Sun (e05b.mp4). Then comes the satellite of 1996 as now. The old sentence about the Sun at the end of chapter 1 goes; the chapter ends with `So why can't we build it?|.7`. At 0:29.6 the climb may come again only in the other framing.
2. `But the problem was never the elevator.` becomes `The problem was never the elevator.`
   For 1 and 2 only these sentences are spoken anew (tools/tts.py, same voice and speed); all "at" numbers of plan.py/mk.py that count lines must be shifted correctly (never run lineshift.py blindly: check three places per chapter on stills afterwards). chapters.txt into the description of meta.json again.
3. Robot (4:45): turned over, thin beam from below, tag `OUR PICTURE OF THE ROBOT`; the description says that the beam is drawn (the real one was infrared).
4. Ships (0:20): painted out. Tsiolkovsky (0:51): crop on the candle, label on the empty wall. Passenger (5:30): floor of ph/cabin.png. Drop picture (5:43): real Earth with ROT.
5. Aircraft carriers (2:43): a real carrier from Wikimedia Commons (public domain, US Navy) if the download works, otherwise the third line of the label goes and the logo is blurred.
6. NASA contest (3:47): the table with YEARS 2005 TO 2011, TEAMS MORE THAN 10, WINNERS 0.
7. All other minor points as written there.
8. Thumbnail: thumbs/final2.jpg with the rope about twice as thick and brighter; this one will be used. Under 2 MB, 1280x720.

**New generated clips, excellent, use them:** ai_clips/canva_climb_1.mp4 (1344x768, 24 fps, no sound), three shots: 0.0-4.6 s the cabin climbs the rope above the clouds (this is the first picture of the film, with `A SPACE ELEVATOR`; upscale with tools/upscale.py only if it is visibly soft), 4.8-9.9 s the cabin's roof with the rollers on the rope, from close by, 10.0-15.0 s straight down along the rope to the platform in the ocean. They replace our own climb (d_climb.mp4, d_climbfar.mp4) and every other generated still of cabin, cable from outside and platform, so that the film shows ONE cabin. The passenger at 5:30 needs an interior that fits (dark window frames, white metal). If there is canva_2.mp4, it holds more of the same kind (see the note beside it).
The film then contains realistic generated video: the description says so, the label is set at publication.

Everything in "keep" of the review stays. Generated pictures at most 12 %. No synthetic effects. Finish: stills of all changed places, one full build (background, log, a look every 3 minutes), `tools/long.py work/L01-elevator check` without errors, hear.py on the changed parts only, listen.py on the new sentences, new preview.mp4 (720p, under 50 MB), share.py, text files to projects/L01-elevator, state.md.

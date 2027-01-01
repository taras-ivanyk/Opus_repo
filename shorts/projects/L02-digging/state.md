# L02 What Happens If You Keep Digging Down: state on 1 January 2027

## Finished
- `facts.json`: 51 facts with number, addresses, how sure, and the lines of the script that use them (an empty list = reserve).
- `script.txt`: 66 lines in 7 chapters. Opening question in the first 5 seconds, its answer is the last sentence. Every chapter is a depth; water, rock and air each close the hole once.
- `shots.json`: for every line the pictures, the kind, search words, the meaning without sound, seconds.
- `meta.json`: title, two more titles, three thumbnails, description with sources, nine objections with answers, tags.
- `calc.py`: our own numbers (weight by depth, air in the open shaft, fall, limit in granite, years to the centre). Needs numpy and CoolProp.

## Uncertain
1. "At about three hundred kilometres the air turns solid" is a calculation (range 260 to 310 km). Solid nitrogen at room temperature is measured, solid air is not: we extended a published formula. The film says twice that this is a calculation. It carries the opening and the ending.
2. "Fifteen kilometres, maybe twenty" is our use of a formula from one laboratory study. The script says "we estimate".
3. Kola: the fossils, the water and the closing walls come from popular sources that quote Soviet reports. The temperature at 12 km is 180 degrees in most sources, 212 in a review of 2026. The script says 180.
4. The price of the diamond (20 dollars) stands only in press reports.
5. Lake Peigneur: the federal report named no exact cause. The script says that the rig broke into the mine, as nearly all sources do.
6. All sources were read through search results, not page by page. The reviewer should open the five riskiest: granite study, solid nitrogen, Meng Xiang, Kola review 2026, Guinness page of the well.
7. Free historic photographs are not secured: the search of Wikimedia Commons was overloaded on 1 January. Still to check for licence (public domain, CC0 or CC BY only): Kola tower and lid, CUSS I, John Steinbeck, Inge Lehmann, KTB tower, the bacterium, ringwoodite, diamond anvil cell. If one is missing, the other real picture of the same line gets its time, the drawing only after that: real pictures have 69 % of the time now and must stay above two thirds. Never a picture of something else without a label.
8. Length: 1,247 words. At 140 words a minute that is 8.9 minutes, but the voice of the elevator film speaks at 181 words a minute without pauses (1,276 words, 7.66 minutes). At that setting this film has about 7.4 minutes. With `tts.py PROJECT am_michael 0.9` it has about 8.2. Under 8 minutes YouTube allows no advertisement in the middle. Instead of slower speech: reserves in `facts.json` (magma that rose into a drill hole in Hawaii, water two billion years old), about 110 words.

## For the editor
- The drawings need only eight basic pictures, always the same style and true to scale: depth line, well in the chalk, lake with mine, column of air, borehole with walls, sea floor, the Earth cut open, the three signs (water, rock, air). Later lines change only one thing in them.
- Labels carry what the voice leaves out: miles next to kilometres, Fahrenheit next to Celsius (60 C = 140 F, 100 C = 212 F, 180 C = 356 F), 392 m and 381 m, ESTIMATE and CALCULATION where the script says so.
- Modern clips that stand for an old or another machine get a label (drill ship, rig).
- One generated picture at most: line 10, the cracked floor of the shaft. Nobody photographed it.
- Sound: only real recordings with a visible cause (shovel, water, ladder, drill, wind in the shaft). No synthesised booms or whooshes. The last picture, the small disc of sky, stays until the music has ended by itself.
- A viewer may leave at three places. Line 7 (a date, old history): the floor must already move 25 seconds later, do not stretch it. Line 32 (steel pipes): it is the viewer's own objection, show the pipes at once. Line 39 (scientists at breakfast): keep the joke about Congress close behind it.

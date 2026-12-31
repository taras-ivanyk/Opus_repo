# Repair 1: decisions of the producer on review_1.json

The review is right in almost everything. Carry out every point of `problems`, in this order: blockers, majors, minors. Shot numbers and times are those of the reviewed version. Different from the review or decided here:

## Voice (the only changes of the script)

- line 7: `Hang it from the sky, and ride up it, all the way to space. No rocket, and no fuel on board.`
- line 9: `So why can't we build it? Made of the best steel you can buy, the cable alone would be heavier than the Sun.` First half: the burned end again (a04.jpg, tight), second half: the Sun.
- line 32: pause 1.4. Line 65: pause 1.3. Line 86 (`It is simply too heavy.`): pause 1.4. The music comes up by itself when nobody speaks.
- line 52: `So the cable would have to be spun from countless short tubes. And over a hundred thousand kilometres, mistakes are certain.`
- line 62: pause 1.7, the elevator tune (music 01) enters on `One way.` and stands alone in the pause, then the night sax goes on. Its credit goes into the description.
- new line after 62: `They wanted to start building in twenty twenty-five. The cable still doesn't exist.` (not `They didn't`: no source says so.) Over the Skytree with the tag `OBAYASHI: THE BUILDERS OF THIS TOWER`.
- line 78: `In the movies, it wraps around the planet like a whip. But that takes a cut far out in space.` Label `IN THE MOVIES`.
- lines 82, 83, 84: cut, with their pictures and texts.
- line 89 stays. New line after it: `The same bag of sugar, the same steel. On the Moon, the cable weighs about eight tonnes.` Text: `STEEL CABLE FOR 1 kg, ON THE MOON` / `8 tonnes`.
- line 90: `With a fibre that is on sale today, less than fifty kilograms.` Text: `ZYLON, ON THE MOON` / `48 kg`.
- The last picture stays about 5.5 s after the last word, with music (give `plan.json` a field `tail`, default 2.5, read by `tools/long.py`), so that an end card has room.

The number of lines changes: adapt all line numbers in `mk.py`, `plan.py` and `part_*.json` with one small mapping, not by hand.

## Pictures and texts

- Shot 5 is the real photo of the lost cable only if NASA's caption says so: check it in `sources.json` before writing `REAL PHOTO`.
- Bars instead of shots 54-57 (tensile strength, GPa): steel 5, Zylon 5.8, NEEDED: AT LEAST 50 (a line across), nanotube on paper 100. At `One atom` the nanotube falls to 40, below the line. The 50 and the 40 come from the coverage of the Hong Kong study (New Scientist 2016, techradar.com 1323426): find a second source and add it to `facts`; if there is none, write `NEEDED: ABOUT 50`.
- Shot 43: blur the logo, add `= ABOUT 130 AIRCRAFT CARRIERS` (100,000 t each, US Navy fact file; add it to `facts`).
- Clarke's words on the screen without a year.
- New drawings (wire with the counter to 65 km, bars, whole 100,000 km, satellites that make the cable flash, the ship that pulls the cable aside, Earth and Moon true to scale, the formula with our inputs, the list of the four results): one common look. Black sky, white cable, yellow numbers, orange satellites, red for what breaks; texts at least 48 px; understood in three seconds; `TRUE SCALE` only where it is true.
- New photos where the review asks for them (sugar bag hooked to the lower end of a vertical steel cable; the same dark mug falling in front of the curved Earth and a black sky; exactly two sheets of paper on a scale). Two seeds each, take the better one.

## Package

- Title stays: Why We Still Can't Build a Space Elevator.
- Thumbnail `thumbs/final.jpg`: the picture of 3.jpg (vertical cable, cabin), the words HEAVIER THAN THE SUN and the arrow to the cable.
- Description: the calculation for the Moon (from the surface to the balance point, 56,000 km up, same method and materials: steel 8.4 t, Kevlar 100 kg, Zylon 48 kg), the line about further AI pictures and the two removed logos, the fifth music credit, better sources for the Japanese plan (sciencealert.com/?p=129141 instead of the herox blog and aitimeline.in).
- `sources.json`: one entry for the sound effects: own, synthesised by tools/compose.py.

Afterwards as before: stills, look at every changed shot, full render, `long.py check` without errors, `listen.py`, new `preview.mp4`, copy the text files to projects/L01-elevator. No git.

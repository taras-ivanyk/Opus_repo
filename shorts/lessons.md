# Lessons

General rules learned from reviews and from the owner. Read before every Short, add one line when something can happen again.

**Picture**
- Real 4K footage beats AI, AI photo footage beats 3D. Look at Pexels (`tools/pexels.py`) and NASA (`tools/nasa.py`) before drawing anything; AI photos are for things that do not exist. Plastic 3D models were rejected by the owner ("what the hell are these lines and grass on top").
- A picture that needs explaining is replaced, not explained.
- The owner about the mountain video: too many generated inserts nobody understands (a mountain that slides down like a stage set), and clips with trucks that have nothing to do with it. Share of generated pictures: helicopter 5 % (the best start of all), mountain 74 %, tree 93 %. Real footage for at least two thirds of the time.
- Keep the main object inside the middle third of a 16:9 frame before cropping to 9:16, and follow it with `px`.
- Never bring the first shot back near the end: in a looping feed it looks as if the video has started again.
- A colour grade does not make a new picture. "Dead" or "burnt" objects need their own footage or photo.
- When a line or a limit is drawn, check the last frame of the shot: moving objects must not cross it.
- Letterboxed sources (NASA Earth views) need `zoom` 1.08 or black bars show at the bottom.
- `fps=1/3` contact sheets are up to 1.5 s off. Use `nasa.py sheet`, which prints exact seconds.

- No slow motion on clips with a turning rotor, wheel or propeller: in-between frames tear it apart. Play them at speed 1.0 or use a 60 fps source.
- Look for cuts inside a clip (`nasa.py scenes`) before choosing `in`: a stray cut flashes like a glitch.
- Check rockets, planes and clothes for brand names; crop them out.
- Fog, water or smoke set in motion inside a photo: everything solid stays on its pixel, also the feet of houses inside the fog, and frame 0 is the photo itself. Subtract the photo from frame 0 to check it (`projects/26-skyscraper/opener.py`).
- A drawing that follows a real shot takes over its sky, its light (one lit, one shaded side) and its haze, otherwise the film seems to get worse at the first cut.
- The ids next to a good Pexels clip or photo (up to 15 on both sides) are the same series: the same place from other angles, often one without a face or with the missing action.
- A photo is never shown standing still: `tools/depth.py`, then `dolly` + `pan`, plus `wind`, `fx` (rain, dust, fog) where the scene has them. Anything that flies in the photo itself (leaves, birds, raindrops) gives it away: ask for a photo without them.
- A thing that breaks, fills or falls must be seen doing it. Take one photo, animate the part that changes from the photo's own pixels (see `projects/02-tree/straw.py`), and keep the look of the object the viewer already knows.
- Do not play a shot backwards or mirrored to stretch a story: viewers recognise it.
- Archive clips often start or end in a dissolve: look at the first and the last frames of every cut.
- The view must fit the height that is talked about: no view from orbit under a number for 12 km.
- The last frame decides the ending: the object of the punchline must still be visible in it.
- When something in a photo sinks, grows or breaks, only that thing may move: cut it out with `tools/layers.py`. Horizon, houses, fields and surf stay where they are. Squeezing the whole photo is noticed at once.
- A size nobody can imagine (under a millimetre, as wide as a city) needs a known object next to it, true to scale, with a small label and an arrow (`"type": "tag"` with `"point"`): a mountain next to grains of salt.
- Look at every generated vehicle, device and sign at four times its size: badges, number plates and nonsense letters are painted out.
- A person cut out of a photo is checked at four times the size: head, both hands, both legs. A rule by colour once left a man without a head.
- A hole needs light on one wall and shadow on the other, and its end off the middle. Even rings around a light in the centre read as a slice of a tree trunk.
- A comparison of length shows both ends of the thing inside the frame.
- Steam, smoke, water and flames in a photo never stand still while something else moves: let two copies drift, half a period apart, and cross-fade them.
- The generator cannot draw a known animal in an unknown size: a giant ant came out as an elephant with feelers. Cut the real animal out of real footage (`tools/matte.py`) and put it into a generated landscape. Same for aircraft from NASA photos over real sea footage.
- A cut-out looks like a sticker until four things are done: shrink the mask by 2-3 pixels and take the colour of the edge from inside; make the background around it as soft as the object; put a shadow on the ground; let bright blades of the photo's own grass cover the feet (see `projects/01-ant/scene.py`).
- Cut-out parts end where the source ends: take legs from a picture that shows whole feet, a back from one that shows the whole back. Rags and flat cuts are seen at once, most of all in the last frame.
- Source frames are played once, forwards, slowed down with in-between frames. Playing ten frames back and forth moves like a wind-up toy, starting them again is a visible jump.
- If the voice says it snaps, the picture shows it snapping, on the same animal the viewer has followed so far.
- Five shots of the same thing in the same place are one shot. Change the distance, the light and what is seen; put a macro or real footage in between.
- Keep the object of the punchline out of the picture until the last line: before it, show only the parts.
- Never place a real person from a photo in a scene that did not happen to them: take the person out or show a faceless shape.
- What moves needs a visible cause. Wings that beat while the arms hang idle look like a trick; put the arms into the wings and turn both as one piece.
- A label with a size must be true in the picture: 25 m next to a man of 1.78 m are fourteen men. When something grows, pull back the camera and the ground together with the person, otherwise the person seems to shrink.
- A drawn height needs a calm plate: over a storm photo the real spray is read as the wave, and a flat edge as a sheet of glass. Let the wave roll in, give it real foam, fade its foot into the sea (`projects/24-atlantic/waves.py`).
- Machines are built from photos and moved by a small simulation (`projects/07-wheel`): one photo of the wheel from the front, one of the same place without it (the generator can remove it), one of a loose part. Cut the parts out, let gravity move them, and the viewer sees that it is true.
- Keep the light where it is when a round thing turns: even out its own shading before turning, put the light of the room back afterwards, draw the metal hub without turning it.
- The last shot is the strongest one. A black silhouette in front of the Sun beats a detailed cut-out with a wrong light.
- Every generated photo goes through `tools/upscale.py` before it is animated or enlarged.
- Before a thing leaves its place in a photo, make the same photo without it: `tools/photo.py` with `"ref": [photo]` and "Remove the ship. Keep the camera, the light and every building exactly where they are". It fits pixel by pixel; blurred or mirrored patches leave a ghost.
- Metal is crushed by a small simulation, not by a filter (`projects/03-balloon/shell.py`): compute the thin shell, then colour every point with the spot of the photographed ball that faces the same way (`metal.py`). The first frame must equal the photo.
- Balls in generated photos are slightly egg-shaped. Fit an ellipse to the edge before replacing one, otherwise a thin arc of the old ball stays in the air.
- Thick against thin, full against empty: cut the object open. Two edited photos from the same camera explain it faster than a label.
- Squeezing works as a warp of the photo: waist and fingers move in together within a tenth of a second, the folds come from an edited second photo (`projects/03-balloon/can.py`).
- Tiny people from the generator look like dolls. Leave the basket, the deck or the cabin empty.
- Real test footage that nobody can name is worse than a plain photo of the thing the voice talks about.
- A picture that fits only one word of the sentence is the wrong picture (a diver for "deep", a boat for "float", a submarine beside the bridge). Show the thing the sentence is about, and let the disaster itself be seen, if necessary drawn on a real picture of the place.
- A drawing on a satellite picture: first compute whether the picture reaches the place. Any place on Earth, 15 m per pixel, public domain: `gsutil ls gs://gcp-public-data-landsat/LC08/01/PATH/ROW/`, colours, sharpness and water mask as in `projects/24-atlantic/sat.py`. Take today's object out of the picture before its loss is shown.
- A person who pushes or pulls rocks with the whole body: hands and feet stay fixed, back and hips move a few pixels (`projects/03-balloon/push.py`).
- One strip of texture tiled side by side shows its seams. Draw strands, bricks or scales from a formula, or blend the tiles.
- Never black out or smear a face: it looks censored or like a picture error. Crop so that the face is outside the frame, enlarge the rest with `tools/upscale.py` (not for photos shown as evidence) and put the label on the part that stays free.
- A picture that stands for "nothing on it", "empty" or "thicker" is read literally: the thing itself must have this property in the frame, and a change of shape is shown happening from a plain start (a thread that swells), not by an object that only shares the word.

**Hook**
- First comparison of two published videos (a hint, not proof): the one with 2.2 s per shot, a disaster in the first second and a second one at 12 s kept clearly more viewers than the one with 3 s per shot, two shots of 5 s and a title that repeated the voice. It ends on a hard line without a question and is watched again.
- The first nine videos opened with a title that repeated the voice, four of them over a still picture. All were cut again: picture, text and voice each bring something of their own (`daily-short`, step 2).
- Show the failure first: the balloon is crushed at 1.1 s, the legs of the giant ant snap at 0.95 s, the mountain sinks from 0.45 s. The explanation comes afterwards.
- A text hook over modern footage must not claim that this machine did it. "RECORD: 12.4 km UP / THEN THE ENGINE DIED" is safe, "HIS ENGINE DIED" is not.

**Text**
- One idea on screen at a time. If the voice says it, the title may go; labels stay.
- Numbers go above the object, never on the spot the number is about.
- Nothing to read below y 1480: the name of the channel and the title lie there on a phone. If a caption hides the thing it talks about, move the picture up, not the caption down.
- The word on the screen appears with the spoken word, not before it. This includes the answer in a label: start it when the voice says it.

- When an object moves through the picture, keep it beside the captions, not behind them (`px` decides).
- A modern stand-in for a historic machine gets a small label on screen, every time it plays the old one, and dates on it are hidden.
- A caption must not tear a name or a number from its unit ("in New / York."). `compose.py` only counts letters, but words of two entries in `seg.json` never share a caption: split the sentence there (`CUT` in `projects/26-skyscraper/mk.py`).

**Facts**
- Separate dates that belong to different steps (launch and first flight).
- Use the word of the trade where viewers know the trade. 'He glided down' in a helicopter brought corrections within hours: it is autorotation. Name it once, then explain it in plain words. The voice may keep the plain word when the label shows the exact one: 'BREATHING HOLES / SPIRACLES', 'FARTHER OUT / MORE TORQUE'.
- An example must really prove the sentence. A mill driven by a river says nothing about a machine that drives itself; the same goes for a car tyre that stands for a magnet.
- Say 'official record' when a higher unofficial one is reported.
- Every number in the voice needs a source that says this very number, with the address in `meta.json`. A press release that only talks around it is not enough.
- Records get old: search once for a newer one before the video goes out (the longest nanotube: 55 cm in 2013, up to 65 cm reported in 2019).
- If a number comes from computer models, the description says so.
- A label is a claim too. 'THE ONLY HOPE' or 'REAL PHOTO' need a source like any number in the voice. Full-disc satellite pictures are often composites: write 'satellite view'.
- After shots were swapped, read the description again: it names as real footage only what is still in the film.
- Words like "one", "only" or "best" in the narration are claims too: check each like a number, or say "a", "very". A measuring line drawn on a photo is measured against something of known size in the same photo.
- Two sources that agree can both be old: before a record goes on the screen, search for "beats the record" with the current year. And the drawing beside a calculated number shows exactly the case that was calculated.

**Sound and rights**
- The owner about our synthesised booms and whooshes at the cuts: awful. Real recordings with a visible cause, or silence. The music is not cut off at the end.
- Let the machine listen too: `tools/listen.py` writes down what it hears over the music. All ten first videos passed; one number ("a hundred and sixteen") was heard as sixty. Put such a number on the screen or say it differently.
- The mix is measured, not believed: `qa.py` checks that the pauses are not silent. A whole render once went out without its music because of a wrong path.
- Stock clips often carry an empty sound track. Places get their own sound from the mixer: `surf`, `wind`, `rocks` at about -10 to -14 dB; below -18 dB nobody hears them under the voice.
- Music comes from `music.json`, never generated. Its credit goes into the description word for word.
- Say honestly in the description what the footage shows when it is not the event itself.

**Publishing**
- YouTube upload quotas of Metricool and Buffer reset at 09:00 Warsaw time. Publish at 09:20, not late at night.
- A cut-out by colour leaves holes in skin and crumbs at the edge. Use `tools/matte.py`, fill the holes, pull the edge in by 3 pixels, recolour the rim, and look at it at full size in front of a dark and a bright background.
- Small channels in our field break out with a chain (problem, fix, next problem) of 65 to 120 seconds and a question as title, not with a list of reasons in 40 seconds under a title that gives the answer away. Form and numbers: `format_chain.md`.
- Recolouring clothes only between two picture rows leaves ruler-straight colour edges that show in a close-up. Trace the garment by hand on a 4x enlargement, soft edge, times the dark outline, and look at the close-up first.

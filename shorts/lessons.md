# Lessons

General rules learned from reviews and from the owner. Read before every Short, add one line when something can happen again.

**Picture**
- Real 4K footage beats AI, AI photo footage beats 3D. Look at Pexels (`tools/pexels.py`) and NASA (`tools/nasa.py`) before drawing anything; AI photos are for things that do not exist. Plastic 3D models were rejected by the owner ("what the hell are these lines and grass on top").
- A picture that needs explaining is replaced, not explained.
- Keep the main object inside the middle third of a 16:9 frame before cropping to 9:16, and follow it with `px`.
- Never bring the first shot back near the end: in a looping feed it looks as if the video has started again.
- A colour grade does not make a new picture. "Dead" or "burnt" objects need their own footage or photo.
- When a line or a limit is drawn, check the last frame of the shot: moving objects must not cross it.
- Letterboxed sources (NASA Earth views) need `zoom` 1.08 or black bars show at the bottom.
- `fps=1/3` contact sheets are up to 1.5 s off. Use `nasa.py sheet`, which prints exact seconds.

- No slow motion on clips with a turning rotor, wheel or propeller: in-between frames tear it apart. Play them at speed 1.0 or use a 60 fps source.
- Look for cuts inside a clip (`nasa.py scenes`) before choosing `in`: a stray cut flashes like a glitch.
- Check rockets, planes and clothes for brand names; crop them out.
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
- Machines are built from photos and moved by a small simulation (`projects/07-wheel`): one photo of the wheel from the front, one of the same place without it (the generator can remove it), one of a loose part. Cut the parts out, let gravity move them, and the viewer sees that it is true.
- Keep the light where it is when a round thing turns: even out its own shading before turning, put the light of the room back afterwards, draw the metal hub without turning it.
- The last shot is the strongest one. A black silhouette in front of the Sun beats a detailed cut-out with a wrong light.
- Every generated photo goes through `tools/upscale.py` before it is animated or enlarged.
- One strip of texture tiled side by side shows its seams. Draw strands, bricks or scales from a formula, or blend the tiles.

**Text**
- One idea on screen at a time. If the voice says it, the title may go; labels stay.
- Numbers go above the object, never on the spot the number is about.
- Nothing to read below y 1480: the name of the channel and the title lie there on a phone. If a caption hides the thing it talks about, move the picture up, not the caption down.
- The word on the screen appears with the spoken word, not before it. This includes the answer in a label: start it when the voice says it.

- When an object moves through the picture, keep it beside the captions, not behind them (`px` decides).
- A modern stand-in for a historic machine gets a small label on screen, every time it plays the old one, and dates on it are hidden.

**Facts**
- Separate dates that belong to different steps (launch and first flight).
- Say 'official record' when a higher unofficial one is reported.
- Every number in the voice needs a source that says this very number, with the address in `meta.json`. A press release that only talks around it is not enough.
- Records get old: search once for a newer one before the video goes out (the longest nanotube: 55 cm in 2013, up to 65 cm reported in 2019).
- If a number comes from computer models, the description says so.
- A label is a claim too. 'THE ONLY HOPE' or 'REAL PHOTO' need a source like any number in the voice. Full-disc satellite pictures are often composites: write 'satellite view'.
- After shots were swapped, read the description again: it names as real footage only what is still in the film.

**Sound and rights**
- The mix is measured, not believed: `qa.py` checks that the pauses are not silent. A whole render once went out without its music because of a wrong path.
- Stock clips often carry an empty sound track. Places get their own sound from the mixer: `surf`, `wind`, `rocks` at about -10 to -14 dB; below -18 dB nobody hears them under the voice.
- Music comes from `music.json`, never generated. Its credit goes into the description word for word.
- Say honestly in the description what the footage shows when it is not the event itself.

**Publishing**
- YouTube upload quotas of Metricool and Buffer reset at 09:00 Warsaw time. Publish at 09:20, not late at night.

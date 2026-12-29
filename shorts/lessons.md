# Lessons

General rules learned from reviews and from the owner. Read before every Short, add one line when something can happen again.

**Picture**
- Real 4K footage beats AI, AI photo footage beats 3D. Plastic 3D models were rejected by the owner ("what the hell are these lines and grass on top").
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
- The last frame decides the ending: the object of the punchline must still be visible in it.

**Text**
- One idea on screen at a time. If the voice says it, the title may go; labels stay.
- Numbers go above the object, never on the spot the number is about.
- The word on the screen appears with the spoken word, not before it.

- When an object moves through the picture, keep it beside the captions, not behind them (`px` decides).
- A modern stand-in for a historic machine gets a small label on screen.

**Facts**
- Separate dates that belong to different steps (launch and first flight).
- Say 'official record' when a higher unofficial one is reported.

**Sound and rights**
- Music comes from `music.json`, never generated. Its credit goes into the description word for word.
- Say honestly in the description what the footage shows when it is not the event itself.

**Publishing**
- YouTube upload quotas of Metricool and Buffer reset at 09:00 Warsaw time. Publish at 09:20, not late at night.

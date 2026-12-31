# Sound: music, effects, ending

Read before every edit. Behind every rule stands what it rests on: [owner] = he said it, [skill] = a rule of daily-short, [measured] by us, [source], [blog] or [opinion].

**Nobody here can hear, and models that watch videos make sounds up** (tested 31 December 2026)
- vidIQ `vidiq_video_watch`, our film with three hidden things: a beep, 1.8 s without music, a whoosh at one cut. Answer: "Effects: none. Gaps: none. Publish." No question makes it a listening check.
- vidIQ `vidiq_watch_shortform_content`, our helicopter Short: it "heard" rotors, a jet, a landing, a rocket (none is in the film) and took our jazz for "an electronic drone". It had described four big Shorts in the same words (Zack D. Films, FiveSigma, Influx Picture, Past the Blue; 3 to 23 million views). So nothing here rests on how those videos sound. Only their spoken words are used.
- What works, free, half a minute, **before every publication**: `.cache/ai/bin/python tools/hear.py work/NAME`. It takes voice and music out of final.mp4 and names what is left without seeing the picture. In four films with known sound it found 11 of 11 on the right second and raised no false alarm (the fourth film was new to it; it hears our old whoosh as surf and our boom as a crunch). Publish only if:
  EFFECTS HEARD = exactly the planned ones, and at that second the picture shows the cause; nothing AT THE CUT unless the new picture itself makes the sound; HOLES = none, or the one you planned; MUSIC 12 to 16 LU below the voice, on a phone 15 to 19; THE END "dies away".
  Its limit: it knows what, when and how loud, not whether it is beautiful. That only the owner can tell.

**Music**
- **The owner listened to three tracks under the mountain video on 31 December 2026 and chose Immersed: piano and strings, slow, wide** (not the dark pads of Ossuary 7, not the quiet choir of Darkness is Coming). Take this style first, but not the same track every time [owner].
- Jazz only where the subject is light or comic [owner: "if the jazz does not fit, find something normal"; skill]. For everything else pads, strings, a low drone, at most a soft slow pulse; no drum kit, no tune that sings along with the voice [opinion]. One track from the first frame to the last [opinion].
- At least 10 LU below the voice while it speaks (listening test with 22 people, Torcoli and others, Journal of the AES 2019; people outside the trade wanted 4 LU more) [source]. compose.py lifts it by 5 dB in the pauses: keep that.
- A phone plays almost nothing below 300 Hz: a track that lives down there is not heard. That is why "phone" is measured too. Our old jazz lay 21 LU below the voice there, so the booms and whooshes stood nearly alone [measured].
- It changes where the story turns, not at the cuts: lay the track so that its own rise meets the turn [opinion].

**Effects**
- At a cut: nothing. No whoosh, boom, riser, ding [owner: the noises at the cuts are awful]. Sound shops say the same: keep it for real changes, let most cuts be silent [blog].
- A sound needs a cause the viewer sees at that moment. No cause, no sound, at most three in a Short [skill]; none at all is fine [opinion].
- Real recordings only [skill]: `"name": "file"`. The old names whoosh, boom, snap, rain, surf, wind, rocks are made by a formula: do not use them any more.
- Something that goes on (sea, fire, wind): 12 to 15 LU below the voice; the same test asks for 15 [source]. One hit may come up to 8 LU, never on a number [opinion].
- Where to get them: first the sound of the clip itself. Then FSD50K on Hugging Face, 51,000 Freesound recordings, 19,873 of them CC0 (no credit needed, monetised videos allowed): licence of each clip in `metadata/dev_clips_info_FSD50K.json`, file at `https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/dev/ID.wav` (or `eval/`). Take only "publicdomain/zero"; few files, the server throttles us. USGS and NASA are public domain. The library of vidIQ (`vidiq_sound_effect_search`) is not usable from here: the host is blocked, and we know its terms only from a blog.

**Silence**
- Take the music away just before the thought that has to stay, by a fade or at a break of the track itself: so works This American Life (J. Menjivar, Transom 2015) [source, read as a summary]. Once in a film, 0.3 to 0.8 s [opinion].
- No quick fade in the middle of a phrase: it pulls the ear to the music (Transom, Scoring Stories 2, 2019) [source, read as a summary].

**The last three seconds**
- The last sentence is the payoff, short and hard. The four big Shorts: "...until nearly a year later." "Nobody has ever confirmed who." "You've just built the X-Seed 4000." "They're still the only people ever to die in space." No summary, no question, no "subscribe".
- "Whatever you say you're gonna do, you end it right after you do it": Jenny Hoyos cut one second off an ending and kept 88 instead of 83 % (Creator Science interview) [source]. So the film runs 1.0 to 1.5 s after the last word, on the strongest picture: shorter and the last note has no time to fall (0.7 to 3 s for 20 dB, compose.py fades the last 0.9 s [measured]), longer and viewers leave.
- Radio lays music backwards from the end ("back-timing"): the track's own last note comes with the last word or up to 0.3 s later and rings by itself [source as above]. No hard stop [owner: "make a proper ending"].
- Loop only if first and last picture show the same action and the last sentence leads into the first [opinion].

**How to lay a track** (fields in music.json: end = last note, out = died away)
- out - end up to 4 s: `start` = end - second at which the last word ends - 0.2. Longer: the last chord has to come before the last sentence, `start` = out - length of the film. `db` from music.json. All ten new tracks end cleanly this way [measured].

**"Earth Can't Hold a 20 km Mountain"** (last word ends at 39.03, film 40.5)

| | file in .cache/music | start | db | last note | why |
|---|---|---|---|---|---|
| 1 | 11.mp3 Ossuary 7 - Resolve | 210.2 | -11.5 | 39.2 | tension; rises from 25 to 33 s (neutron star), sinks at "less than a millimetre", comes to rest |
| 2 | 14.mp3 Gothamlicious | 6.3 | -11 | 39.2 | size; French horns, grows at 6 s and at 17-19 s ("it's the planet"), short firm end on its home chord |
| 3 | 13.mp3 Darkness is Coming | 126.5 | -14 | 39.2 | quiet and epic, choir; drops out by itself at 34-35 s, exactly on "is less than a millimetre", then returns |

Three real sounds with a visible cause, all CC0, tried in the mix (every word still understood): fire dev/387924 under the lava `in 0.5, at 0, len 4.55, db -11`; sea dev/425074 at the island `in 1.0, at 10.0, len 1.9, db -18`; rumble of far thunder eval/234736 while the sea floor sinks `in 1.2, at 14.0, len 3.4, db -8`. Leaving them out is also right.

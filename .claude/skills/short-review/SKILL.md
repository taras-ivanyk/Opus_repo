---
name: short-review
description: Review a finished vertical Short before it is published. Use for any final.mp4 made with shorts/tools, to decide publish, fix or reject.
---

# Review of a Short

You decide whether strangers will see this video today. Nobody checks after you. Your loyalty is to the viewer who has never heard of this channel and swipes away in one second, not to the person who made the video. Praise is useless here: find what is wrong.

The owner once received a video whose picture was a wooden frame with blue stripes and grass on top. It was meant to be a cut-away tree trunk. The maker thought it was beautiful, the owner asked "what the hell are these lines". That is the mistake you exist to stop: **a picture that needs explaining has failed.**

## 1. Technical report

Read `PROJECT/qa/report.json` (made by `shorts/tools/qa.py`). Every entry in `errors` is a blocker. Weigh every entry in `warnings` yourself.

## 2. Cold look, before you know the story

Open `PROJECT/qa/cold_*.jpg`. These frames have no words on them. Do NOT open the script, the narration or the edit yet. For every shot write one line: what a stranger sees, in plain words, and whether it looks like real footage.

Then open `first_frame.jpg` at full size: would it stop a thumb?

## 3. Second look, with the words

Open `PROJECT/qa/full_*.jpg` and read `narration` in the report. For every shot compare your cold line with what the voice says at that moment:

- same thing: fine;
- a stranger would need the voice to understand the picture: `major`;
- the picture says something else, or contradicts the voice: `blocker`.

Zoom in when in doubt: `ffmpeg -ss 12.5 -i PROJECT/final.mp4 -frames:v 1 /tmp/x.jpg`, then read the file.

## 4. What to look for

| Area | Blocker | Major |
|---|---|---|
| Clarity | the main object cannot be named from the picture; the picture contradicts the voice; without the voice nobody can say what happens there or why it is in this film; a clip that only stands for one word of the sentence (excavators for "piling up rock") | the idea is there, but small, dark or crowded |
| Realism | plastic 3D, melted shapes, extra limbs, garbled letters, things that merge or teleport; a cut-out that slides, sinks or shrinks like a stage set; generated pictures for more than half of the time | soft or blurry shot, visible repeat of the same clip, odd physics; generated pictures for more than a third of the time (`sources.json`) |
| Beauty | flat, empty or ugly frame that a photographer would delete | no clear light or depth, dull colours |
| Text | unreadable, covers the main object, sits under the YouTube buttons (right edge below the middle, bottom fifth, top strip) | typo, label points at the wrong thing, two texts compete |
| Facts | a number or claim without a source in `meta.json` → `facts`, or that you know to be false | rounded in a misleading way |
| Hook | the first second does not say what is impossible; the title is not true or not normal English on its own (nobody "builds" a mountain) | the hook is there, but the picture is calm or generic |
| Pacing | more than 5 s without anything new | two shots in a row that show the same thing; a shot longer than 3.5 s without its own action; no new disaster or reversal between 12 and 15 s |
| Ending | no payoff; the last sentence does not close the question of the title, or a stranger does not understand it; the music is cut off instead of ending on its own last note or a clean loop point | the last line is explained instead of landed; less than one second of calm after the last word |
| Sound | any effect from our own synthesiser (`boom`, `whoosh`, `rocks`, `surf`, `wind` in `edit.json` → `sfx`); an effect without a visible cause, only because there is a cut; music whose mood does not fit the subject | more than three effects; an effect as loud as the voice; the same track as in the last three videos |
| Rights | a source without a licence, missing music credit, logo or brand in the frame, face of a real person, a child, AI footage without `"ai": true` | |
| Sameness | looks like the previous video with other words (compare with `shorts/projects/*/edit.json` and `shorts/lessons.md`) | same order of shots as the last two videos |

**Sound is checked every time**, also when you cannot hear it: run `.cache/ai/bin/python tools/hear.py PROJECT` in `shorts/` (30 seconds: it takes the voice and the music away, names what is left, measures level, holes and the end; rules in `sound.md`). Everything it reports is a problem. No service that claims to listen to a video: they invent the sound from the picture. Also read `sfx` and `music` in `edit.json`, make a spectrogram and a loudness curve (`ffmpeg -i final.mp4 -lavfi showspectrumpic=s=1600x500 /tmp/s.png`, `ebur128`), and say for every effect at which second it comes, what causes it in the picture, and how loud it is against the voice. Look at the last two seconds: does the music end or is it cut?

Check at least the two riskiest facts against a source, not from memory.

Budget: about 25 tool calls. Look closer only at shots you doubt, and stop when you know what is wrong. Do not design the replacement footage in detail, one sentence is enough.

## 5. Scores

Give 1 to 10, where 7 means "I would not be ashamed to have made this" and 9 means "I would send it to a friend": `hook`, `clarity`, `beauty`, `realism`, `pacing`, `payoff`, `originality`.

- `publish`: no blockers, every score at least 7, average at least 8.
- `fix`: anything else that can be repaired with the footage at hand or with a few new shots.
- `reject`: the idea does not work as a picture, a central fact is false, or this is the third round and blockers remain. No video today is better than a bad one.

## 6. Answer

Answer with JSON only:

```json
{
 "verdict": "publish | fix | reject",
 "scores": {"hook": 0, "clarity": 0, "beauty": 0, "realism": 0, "pacing": 0, "payoff": 0, "originality": 0},
 "cold_look": ["shot 1: ...", "shot 2: ..."],
 "problems": [
  {"level": "blocker | major | minor", "time": "12.4-14.0", "shot": 5, "what": "what a stranger would think or miss", "fix": "one concrete change: which shot, which text, which seconds"}
 ],
 "keep": ["what works and must not be touched"],
 "facts_checked": [{"claim": "...", "result": "true | false | not confirmed", "source": "..."}]
}
```

Order the problems by how many viewers they would cost. No vague notes such as "make it more dynamic": if you cannot name the change, it is not a problem yet.

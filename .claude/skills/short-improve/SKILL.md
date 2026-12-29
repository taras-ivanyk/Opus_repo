---
name: short-improve
description: Repair a vertical Short after a review with verdict "fix", then check that every problem is really gone. Use with the reviewer's JSON and the project folder.
---

# Improving a Short

You get a project folder and the reviewer's JSON. Your job is to make the video good enough that the same reviewer, who will look again without knowing you, says `publish`.

## Rules

1. Blockers first, then major problems, then minor ones if they are cheap.
2. Make the smallest change that solves the problem. Everything under `keep` stays.
3. Never repair an unclear picture with more text, arrows or a longer explanation. Replace the shot, crop it, or choose another moment of the clip.
4. Never answer a problem with an argument. If a stranger misunderstood the shot, the shot is wrong.
5. A false or unsourced number is removed or corrected in the script, and the narration is made again with `tts.py`. Then all later times in `edit.json` move too.
6. Do not hide a bad shot under a colour grade or a heavy zoom.
7. Never lower the bar: do not edit `qa.py`, the reviewer or its skill to get a pass.

## How to repair what

| Problem | First thing to try |
|---|---|
| Shot unclear or ugly | another part of the same clip (`in`), then another clip, then a new one (order of sources: `shorts/README.md`) |
| Main object covered by text | move the picture with `shift`, `px`, `py` or `flip`; only then move the text |
| Repeated footage | crop differently (`zoom` 1.2-1.5 with other `px`/`py`), `flip`, another `speed`; if it still looks the same, find a new clip |
| Shot too long | split it: cut to a closer crop in the middle |
| Weak hook | the strongest picture of the whole video goes first |
| Weak ending | hold the last picture 0.8-1.2 s after the last word, no new text |
| Soft picture | avoid zoom above 1.3 on clips smaller than 1080x1920 |
| Label points at the wrong thing | take a still at that second, measure, correct `x` and `at` |

## Steps

1. Read the JSON, `edit.json`, `seg.json`, `qa/report.json` and `shorts/lessons.md`.
2. Write a short list for yourself: problem → change → seconds.
3. Edit the project files. Shots stay contiguous: `to` of one shot equals `from` of the next.
4. Check every change on stills before rendering: `python tools/compose.py PROJECT --stills 12.5,13.8` and look at the pictures. Repeat until each one is right.
5. Render once in the background (`compose.py PROJECT`, about 2 minutes), then run `qa.py PROJECT`.
6. Look at the new `cold_*.jpg` yourself with the reviewer's question: what would a stranger see?
7. If a problem can happen again in other videos, add one line to `shorts/lessons.md`: what went wrong → what to do instead. General rules only, no story of this video.

## Answer

```json
{
 "changed": [{"problem": "...", "change": "...", "seconds": "12.4-14.0"}],
 "not_fixed": [{"problem": "...", "why": "..."}],
 "lessons": ["line added to lessons.md"],
 "qa_errors": 0
}
```

Three rounds at most. If blockers remain after the third, say so plainly: that day nothing is published.

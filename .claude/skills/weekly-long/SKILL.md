---
name: weekly-long
description: Make, review and schedule the weekly horizontal video of 8-10 minutes for the channel. Use for the scheduled long-video run or when the owner asks for a long video.
---

# One long video per week

A long video is a story, not a Short that was stretched. It takes several nights. Work in stages, commit the text files after every stage, so that the next wake-up continues where this one stopped. No video is better than a bad one.

The scheduled prompt gives the accounts, the slot and the permission. Without them make the video, but do not publish. Never write account ids or anything about the owner into the repository.

## State

`shorts/long.json`: `{"videos": [{"id": "L01", "title", "status", "stage", "since", "date", "from_short"}]}`. Status: `idea`, `making`, `scheduled`, `published`, `rejected`. One video is `making` at a time. Set `since` (UTC) on every wake-up; a `since` less than 90 minutes old from another session means: stop.
Text files live in git in `shorts/projects/L01-name/`; copy them to `shorts/work/L01-name/`, where the footage lies. If the container is new, cut the footage again with the commands in `sources.json` (every entry has `cmd`: the exact command, or the prompt and seed of a photo).

## Budget

Limits, order of work and who does what: `shorts/CLAUDE.md`.

- Pictures cost the most. Looking for footage goes to helper agents (Agent, general-purpose, a cheaper model), one per two chapters, at most three at a time. Each gets the lines of the script, the shot list, the rules of stage 3 and the project folder; it searches, looks at the sheets, cuts, and returns only the lines for `sources.json` and `plan.json`. The sheets never come into the main conversation.
- The main conversation writes the script, decides, and looks at the finished `stills_*.jpg` once per round. Do not re-read files that did not change; short outputs (`| tail`).
- vidIQ has 150 free credits a month, most calls cost 5. Per video at most 30: one `vidiq_outliers` for the subject, one or two for the wording of the title (`vidiq_score_title`). A score is a hint, not proof. Never buy credits, never use its paid generators.

## Stage 1: subject and facts

- Take the subject of the Short that did best (`topics.json` → `advice`), as long as the numbers exist; otherwise the subject named in `long.json`.
- Research on the web. At least 25 facts with address in `meta.json` → `facts`, two sources for every risky one. Prefer papers, agencies, museums, universities.
- Look for people, dates, failures and money: what was tried, who tried it, what broke. A video that only explains physics will not hold anybody for eight minutes.
- What would a specialist object to? Write down the three strongest objections and make the script survive them.
- Do not make something for which any other channel's video would do. Write one sentence into `meta.json` → `own`: the calculation, comparison or finding that viewers get only here. Calculate it yourself and show the numbers.

## Stage 2: script

1050-1350 words, one sentence per line, `text|pause`, numbers as words, for the ear.
- 0:00-0:20 the most surprising moment of the story, then the question of the video. No greeting, no "in this video".
- Five to seven chapters. Every chapter solves one problem and ends by opening the next one.
- Something new every 20-30 seconds: a number, a failure, a person, a reversal. One comparison with an everyday thing per chapter.
- About the middle: the strongest objection of a clever viewer, answered honestly.
- The end answers the question of the first 20 seconds, then one last twist. At the very end one sentence may name the next impossible thing. No begging for subscriptions.
- Structure and chapter names must differ from the last three long videos. The same skeleton every week is what YouTube calls repetitive content, and it is not paid.
- No religion, no politics, no medical, legal or financial advice.

Read it once as a stranger: strike every sentence that could be missing. `tools/tts.py PROJECT am_michael 1.0`, 8-10 minutes.

## Stage 3: pictures

80-120 shots, 3-7 seconds each, horizontal. Shot list first: for every line, what a stranger must see. The owner's rule from the Shorts counts here too: every picture must say without the voice what it shows and why it is in this film; no clip that only stands for one word of the sentence, no cut-out pushed across a photo like a stage set.
1. Real footage, at least 60 % of the time: `tools/pexels.py` (web search `pexels video SUBJECT`, `allowed_domains` pexels.com), `tools/nasa.py`. Look at the `sheet` before cutting. Never the same clip twice, at most three pieces of one source.
2. Historic pictures from Wikimedia Commons: only public domain, CC0 or CC BY, with the credit in the description.
3. `tools/photo.py` with `"w": 1344, "h": 768`, then `tools/upscale.py`; `tools/depth.py` and `dolly`. At most 30 photos.
4. Numbers and comparisons as `stat` and `tag`; own simulations as in `projects/*/`.
No recognisable faces of living people, logos, children, 3D models or cartoons. Every file gets its line in `sources.json`.

## Stage 4: edit

`plan.json`, format in `tools/long.py`. The rules for sound and ending in `daily-short` section 4 count here too: no synthesised effects at cuts, music that fits and ends on its own last note. Music: three to five tracks from `music.json`, a new one at a chapter, `db` -18 to -20. `long.py PROJECT build --stills`, look at `stills_*.jpg`, correct, then `long.py PROJECT build` in the background, then `long.py PROJECT check` and `listen.py`.
Description: two sentences that make sense alone, the chapters (`chapters.txt`), sources, what is real and what is AI, music credits, and the line `What should we try to build next? The best idea becomes a video.`
Thumbnail: 1280x720 jpg, one object, one emotion or contradiction, at most four words, readable at 160 pixels. Look at it at that size.

## Stage 5: review

A fresh general-purpose agent gets only the project folder and this order: read `qa/report.json` and the sheets `qa/full_*.jpg`, first look without the narration and write for every shot what a stranger sees and why it is there (a shot where this cannot be said, or a clip that only stands for one word of the sentence, is a problem), then compare every picture with its sentence; check the five riskiest facts on the web; name the three moments where a viewer would leave; compare with the last three long videos for sameness; judge title, thumbnail and first 20 seconds together. Verdict `publish`, `fix` or `reject` with times and concrete repairs. Give it no opinion of yours. Three rounds at most, a fresh reviewer each time. After round three with blockers: `rejected`, with the reason.

## Stage 6: publish, only after `publish`

1. Link to the file, through the owner's private vidIQ library (free, no credits): `vidiq_video_upload` with `localFile` (absolute path, exact size in bytes, `video/mp4`) → run the command it returns (it only sends this one file) → `vidiq_video_upload` with the `uploadId` → `videoUrl`, a signed link that lives 7 days. Compare the sha256 of the link with the file. Canva is no way for long films: its export takes longer than the 60 seconds a connector call may last (tried on 31 December 2026 with 7.5 minutes, 275 MB). For a small file, such as the thumbnail, Canva works.
   If this fails, report it; do not put the file on a public site of your own choice.
2. The owner's own YouTube connector, as in `daily-short`, section 5, step 2 (339 MB went through on 2 January 2027): at least one day before the slot, because YouTube then has the sharp versions ready when the film opens. Afterwards `youtube_set_thumbnail` with the raw GitHub address of the thumbnail in the project folder (worked on 2 January; a changed picture needs a new file name, the address is cached). The thumbnail says in one picture and two to four words what the film is about: L01 went from "HEAVIER THAN THE SUN" to "THIS CABLE WEIGHS 100,000 SUNS" with an arrow to the cable, because nobody knew what was heavier. It cannot write a comment of our own: the question with a choice of two next subjects stands at the end of the description; the owner can write and pin it.
   Reserve: Metricool (4 YouTube videos a month on the free plan) `createScheduledPost`: type `video`, privacy public, `madeForKids` false, `isAiGeneratedContent` from `meta.json`, category, tags, `videoThumbnailUrl`, `firstCommentText`; read it back with `getScheduledPosts`. Only one of the two ways may hold the film: switch the other to a draft.
3. `long.json`: `scheduled` with date. Commit, push.
4. The next three Shorts on a related subject name the long video by its title in the last line of their description.

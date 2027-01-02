---
name: daily-short
description: Make, review and schedule one YouTube Short "You can't build X" from start to finish without questions. Use for the daily scheduled run or when the owner asks for the next video.
---

# One Short per day

Result of a run: one video passed the review and is scheduled for the next free slot. Or nothing is published, and the report says why. Never publish to fill a slot.

The scheduled prompt gives you the publishing data (accounts, slot, time zone, permission). Without that data make the video, but do not publish. Work from the repo root, on the branch named in the prompt. Limits, order of work and who does what: `shorts/CLAUDE.md`, read it first.

## 0. Is there anything to do?

1. Look at the scheduled posts of the next 36 hours (Metricool `getScheduledPosts`, Buffer `list_posts`). The prompt says which slots must be full; if they are, stop: one line of report.
2. Look at the last published post. If it failed, schedule the same file for the next slot and stop.
3. `shorts/topics.json`: a topic with status `making` and a `since` less than 3 hours old belongs to another run: stop. An older one was interrupted: take it over.
4. Take a `ready` topic first (its files are in `shorts/projects/`, footage is cut again with the commands in `sources.json`), otherwise the next `todo`. Set it to `making` with `since` (UTC), commit and push before you start.

## 0b. What did the last videos teach?

A separate evening task collects the numbers and writes its advice into `topics.json` → `advice`: which hook, which length, which topics. Read it and follow it when you choose. The numbers themselves are private and never go into this repo.

The evening task works like this: get views, engaged views, likes, comments, shares and average view duration of every published video (Windsor.ai `get_data`, connector `youtube`; reserve: Metricool `getAnalyticsDataByMetrics`, connector `all videos`). The share of people who stayed instead of swiping away is the real grade of a hook; only YouTube Studio shows it, so it comes from the owner's screenshots. Write everything to `rows.json` as described in `tools/stats.py`, run `python3 tools/stats.py stats.json rows.json`. Compare only videos of the same age and change one thing at a time. One video proves nothing: no rule from fewer than two videos of a kind. Every Monday one lesson from the numbers goes into `lessons.md`: what the best video did differently, without view counts.

## 1. Prepare

`shorts/setup.sh`, then read `shorts/lessons.md` and `shorts/README.md`. Commands run from `shorts/` with `.cache/venv/bin/python`. Project folder: `shorts/work/NN-name`.

## 2. Topic and script

**From 4 January 2027 on the form is `shorts/format_chain.md` (read it first): 65 to 100 seconds, a chain of problem and fix, a question as title, `TOMORROW: ...` in the calm second at the end. Where this section says otherwise (length, title "You can't build X"), the chain counts.**

Take the first `todo` topic that can be shown with real footage for at least two thirds of its length. When fewer than 3 `todo` topics are left, turn two ideas into topics: check the facts first.

Script in `script.txt`, 75-105 words, 30-46 seconds, English:
- line 1 says what is impossible;
- every fix creates the next problem;
- **a second hook at 12-15 seconds**, where viewers start to leave: a new disaster or reversal that belongs to the story ("Then, at minus sixty three degrees, the engine died"). No stock phrase such as "but the real problem is";
- one number per sentence, written as words;
- the last line turns the idea around in at most eight words. Nothing after it.
- No "did you know", no questions to the viewer, no request to subscribe, no religion.

**Three hooks, all inside the first two seconds.** They work together and never say the same thing twice:
1. Picture: something happens in the first second. It breaks, falls, sinks, snaps, or the camera dives in. Never a still picture with a title.
2. Text: at most six words that open a question. Not the sentence of the voice; the captions already show that one.
3. Voice: the claim, from the first tenth of a second.

**The series.** People subscribe when they see that more of the same will come. Two small labels, never spoken:
- `IMPOSSIBLE #N` under the text hook from the first frame for two seconds: `{"type": "tag", "from": 0, "to": 2, "l1": "IMPOSSIBLE #11", "x": 540, "at": 575, "s1": 50, "color": "white"}`. N = the highest `number` in `topics.json` plus one; write it there as `number`.
- In every second video (even N) `A NEW IMPOSSIBLE THING EVERY DAY` for 1.5 seconds at about 70 % of the length, at a moment without any other label: `tag`, x 540, at 230, s1 56, yellow. Write `"tagline": true` or `false` into `topics.json`: the statistics compare subscribers per 1000 views and the seen percentage of both groups after at least three videos each. If the label costs viewers, it goes.

Write three versions of the text hook, one of each kind: `disaster` (THEN THE ENGINE DIED), `contradiction` (MOONLIGHT IS SUNLIGHT. SO WHY NO FIRE?), `number` (20 YEARS OF DRILLING. 0.1 % OF THE WAY). Take the kind that `stats.py` recommends, otherwise the one that was used least. Write the kind into `topics.json` as `hook`. A text hook is a claim: it needs a source like any number.

**The title** must be true and normal English on its own. `You Can't Build` only for things people build (a skyscraper, a bridge). Nobody builds a mountain or an ant: `Earth Can't Hold a 20 km Mountain`. The owner had that video renamed on the day it came out.

Before the script is final write down the three strongest objections of a specialist (`objections.md`) and make the script survive them; use the word of the trade. Every number gets a source in `meta.json` → `facts` (search the web, two sources for the risky ones). `tools/tts.py PROJECT` makes the voice and prints the seconds.

## 3. Pictures

Write a shot list before looking for anything: for every 2-3 seconds, what a stranger must see. Average 2-2.5 seconds per shot, none longer than 3.5. 

The owner about the mountain video (31 December 2026, 74 % generated pictures): too many generated inserts nobody understands, such as a mountain that slides down, and clips with trucks that have nothing to do with the story. The video that did best had 5 % generated pictures. So:
- **Real footage for at least two thirds of the time.** Generated pictures only for the one thing that cannot be filmed.
- **Mute test**, before anything is rendered: look at the sheet without the texts and write for every shot, in five words, what a stranger sees and why it is in this film. Cannot be said: another picture.
- **A clip shows the thing the sentence is about**, never a stand-in for one of its words. No excavators for "piling up rock".
- **No cut-out that is pushed across a photo like a stage set.** Something sinks, breaks or bends only when the eye sees why.

Then go down this list, for each shot separately:

1. **Real footage.** `tools/nasa.py` (space, Earth, aircraft, rockets, Moon, Mars, labs). Search, `sheet`, `cut`. `tools/pexels.py` (animals, nature, sea, fire, industry, cities, sport): web search `pexels video SUBJECT` with `allowed_domains` pexels.com, take the ids from the addresses, `sheet`, `cut`. Most shots of a video come from here. `tools/commons.py` for the real thing with a name (that bridge, that ship).
   **Adobe Stock, free collection** (connector Adobe, connected by the owner on 31 December 2026; first call `adobe_mandatory_init`): `asset_search` with entityScope `StockAsset`, filters contentType `Video`, pricing `free`, limit 10; take only results with `isGenTech` false; look at the two to four best by name with `asset_inline_preview` (tiny pictures, cheap); `asset_license_and_download_stock` with size 1080 or 2160 gives a link for one hour; `tools/look.py OUT.jpg 'LINK@/4'` for the moments, `tools/cut.py 'LINK@12+3=clip.mp4'` for the piece. Licence in `sources.json`: `Adobe Stock (free collection)`. An answer with a price or `confirmationRequired`: leave the clip, never confirm.
   Search with several subjects in one step, not one after the other.
2. **AI video**, if a connector for it is available in this session: Canva `create-video` (engine h3max, free, monthly quota that starts again on the 1st, 01:00 Warsaw): **excellent** (tested on 1 January 2027 with projects/L01-elevator/canva_climb.json: three shots of five seconds in one order, 1344x768, real movement, looks filmed, ready in two minutes). The quota is two orders of 15 seconds a month (January's are used for the elevator film): six shots, so choose the six scenes of the month that nobody can film. One scene per shot, one movement, no text, sound `none`. For the one thing that cannot be filmed, mainly in the long films, because the picture needs YouTube's label for generated content. Hugging Face (`dynamic_space`, Wan 2.2) works, but gives only 3 seconds at 832x480 with hardly any movement and a call may not take longer than 60 seconds (tested on 31 December 2026): not for the film. Its picture tool `gr1_z_image_turbo_generate` is excellent (2048x1152 in seconds, free) for the one thing nobody can film; the movement then comes from our own layers. Free quotas are small: keep them for the shots nothing else can give. Never buy anything.
3. **Photo.** `tools/photo.py`: any realistic picture, no quota, slow start (5 minutes of set-up, then 2-4 minutes per picture: start all of them early, in the background). A photo never stands still: `tools/depth.py`, then `dolly`, `pan`, `wind`, `fx`. The same tool edits a photo (`"ref"`): the place without the object, the object cut open, the same hand after the squeeze. The one thing the story is about must be seen happening: `move` (sink, spin, close, slide) or a small script like `projects/02-tree/straw.py`. At most 3.5 seconds per photo.

No 3D models and no drawings. No faces, logos, children. Note the origin of every file in `sources.json`.

## 4. Edit and check

**Sound and ending.** Read `shorts/sound.md` first (rules with their evidence, how to lay a track). The owner about the mountain video (31 December 2026): the noises at the cuts are awful, the jazz does not fit, the ending is bad. So:
- **No effects from our own synthesiser** (`boom`, `whoosh`, `rocks`, `surf`, `wind` in `sfx`). An effect is a real recording, has a visible cause in the picture, and there are at most three in a Short. No sound just because there is a cut.
- **The music fits the subject** and carries the story: tension before the turn, space for the voice, a change at the turn. Jazz only where the subject is light or comic.
- **The music ends, it is not cut off:** lay the track so that its own last note comes with the last word, or on a clean loop point. Then 1 to 1.5 seconds of calm on the strongest picture.
- **The last sentence closes the question of the title** and is understood without knowing any physics. A joke that needs an explanation is not an ending.

1. `edit.json` (format in the README), music from `music.json` that fits the mood and was not used in the last three videos.
2. `compose.py PROJECT --stills ...` at one moment per shot; look at the pictures, correct.
3. `compose.py PROJECT` in the background, then `qa.py PROJECT` and `.cache/ai/bin/python tools/listen.py PROJECT` (nobody else hears the voice) and `.cache/ai/bin/python tools/hear.py PROJECT` (finds effects, holes and a bad end in the sound). Errors and words that were heard wrongly are fixed before the review: say the line in other words, or turn the music down.
4. Agent `short-reviewer` with the project folder only, no opinion of yours. If that agent type is missing, give a general-purpose agent the text of `.claude/agents/short-reviewer.md`.
5. Verdict `fix`: agent `short-improver` with the reviewer's JSON, then a new review by a fresh reviewer. Three rounds at most.
6. Verdict `reject`, or blockers after round three: publish nothing, put the reason into `topics.json`.

## 5. Publish

Only after `publish` from the reviewer. The permission in the prompt covers exactly this: scheduling this one video on this one channel.

**State on 2 January 2027:** the first way is the owner's own YouTube connector (tools `youtube_...` of My_YouTube_Connector; the owner added it so that videos are uploaded through it). It uploads from a link, sets the publish time, the label for altered pictures and the thumbnail, changes texts, reads and answers comments. Seven uploads on one day worked, and its films really open to the public. Reserve: vidIQ (three YouTube uploads a day, the count starts again at 09:00 Warsaw; the owner agreed that no single draft needs their yes: «Так, можна, мого підтвердження не треба»), then Windsor.ai (one upload a day, no label). Metricool publishes only 4 YouTube videos a month, Buffer none automatically.

1. A link to the file, through the owner's private vidIQ library: `vidiq_video_upload` with `localFile` (path, exact size, `video/mp4`), `tools/upload_last.py FILE` (finds the link of the answer by itself), `vidiq_video_upload` with the `uploadId` until it says `ready`: its `videoUrl` is the link (signed, 7 days). This alone publishes nothing, so do it at once after the last review: the container can vanish, the library stays.
2. `youtube_upload_video`: `channel_id` of this channel from `youtube_list_channels` (the other channel there is made in another conversation: never touch it), `source_url` = the `videoUrl`, `title`, `description` (at most 5000 bytes, no angle brackets) = the whole description with the music credit and, before the hashtags, one line with a choice of two spectacular next topics (`What next: a 5 km skyscraper or a bridge across the Atlantic?`; no yes-or-no question, and never a question or a call to subscribe in the video itself), `tags`, `category_id` 27, `language` en, `made_for_kids` false, `privacy` private together with `publish_at` (with the time zone), `synthetic_media` true when realistic pictures were altered, composed or generated (drawings on a photo that could be taken for the real event count). Then `youtube_get_upload_status` (`wait_seconds` 60): `done`, right time. YouTube opens the video by itself. Id into `topics.json`.
   Reserve vidIQ: `vidiq_social_post_draft_create` (YOUTUBE, `platformAccountId` from `vidiq_social_account_list`, `publishAt`, `containsSyntheticMedia`, `allowDeferral` false, `media` with the `uploadId`), then `vidiq_social_post_publish` with `postId` and `revision`, then `vidiq_social_post_status`. Reserve Windsor: `youtube_upload_video` (account from the prompt, file under 95 MB).
   Never upload the same video twice, also not with another tool: a video that did not open is made public (`youtube_update_video`, `privacy` public), not uploaded again.
   **Cover** (wish of the owner, 2 January 2027: «банери на всіх нових роликах роби привабливішими і зрозумілими, щоб зразу була зрозуміла ідея»): `tools/cover.py SPEC.json` makes it from one clean picture of the film, at most one cut-out figure and two to four big words; examples are the `cover.json` files of 05b-rope, 16-jupiter, 23-hurricane, 28-hole. One subject, strong colours, the idea readable at 150 pixels width, the words say what the title does not (title "What If You Tried to Land on Jupiter?", cover NO GROUND), nothing promised that the film does not show. Commit it as `projects/FOLDER/cover.jpg`, then `youtube_set_thumbnail` with its raw GitHub address, only after YouTube has finished processing the film. In the Shorts feed nobody sees the cover, there the first second is the cover: the same test counts for the first frame.
3. Check: `https://www.youtube.com/oembed?url=...&format=json` answers 200 as soon as the video is public (403 while private); look again a few minutes after the slot.
4. Never delete or change posts that you did not create in this run.

## 6. Finish

1. `topics.json`: status `scheduled` with `date` ("2027-01-08 09:20"), `length` in seconds and `hook`; copy `script.txt`, `edit.json`, `meta.json`, `sources.json` to `shorts/projects/NN-name/`. No videos in git, nothing about the owner, no account ids.
2. Commit and push to the same branch.
3. Report to the owner in Ukrainian, at most five lines: what is scheduled and when, how yesterday's video did (views from Metricool analytics, only if there are numbers), what did not work. No praise.


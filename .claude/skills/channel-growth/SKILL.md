---
name: channel-growth
description: Rules for growing a channel, from the idea to the next film (channel page, subject, title, cover, first seconds, reading the numbers, leading the viewer on). Use when choosing a subject, writing a title or making a cover, when publishing, and when judging how a film did.
---

# Growing the channel

The owner gave the transcript of a creator's video about how YouTube tests new channels (2 January 2027) and asked for rules made from it. Each statement was compared with YouTube's help pages and with our own films:
**[YT]** YouTube says so · **[ours]** seen on our films, few so far · **[claim]** only the video says so: follow it where it costs nothing, never rebuild a film because of it.

## 1. The channel looks alive (check once a month)
- Picture, banner, a description that says what the channel is about and when films come, sections on the home page, a playlist for each series. An empty channel looks like spam and stays in search only [claim].
- The account checks in Studio are done up to the advanced features. Without them a comment cannot be pinned.
- One channel, one subject, one promise. No near-copies, no pile of films on one day. Steady quality comes before many uploads [YT].

## 2. YouTube has to understand who it is for
- Before the script, one line in the project: "for somebody who ..., and wants to know ...". No line, no film.
- The title names the thing itself, in the words people use, and leaves a question open. True, never vague.
- The description is never empty. First two lines: the subject again in plain words. Then context, sources, credits, chapters (long film), the link to the next film.
- Say the name of the thing in the first ten seconds: YouTube writes down every word [claim]. Upload our own script as subtitles, so that names and numbers are right.
- Cover: by the cover rule in `daily-short` and `weekly-long`. Same subject as the title, not the same words.

## 3. The click (long films)
- Idea, title and cover come before the script. Three titles, two covers, placed beside the covers that a search for the subject shows today. If ours is not the one to click, change the idea, not the colours.
- Click rate: half of all channels and videos lie between 2 and 10 % [YT]. The video calls 4 to 5 % normal and says that under 3 % nothing is promoted [claim].
- Our rule: under 3 % after 1,000 impressions, a new cover; a week later, if needed, a new title. One change at a time, or nothing is learned. In the first week, or under 100 views, the figure swings widely [YT]: leave it.

## 4. Staying counts more than the click
- Steep fall at the start: the first picture and the first sentence are wrong. One hole: cut that sentence. An even fall to the end: the idea or the script is weak, no editing will save it.
- Shorts have no click, people swipe. Aim: three of four stay. Clearly below that the feed stops within hours [ours].
- Long film: aim for four minutes watched on average.

## 5. It is shown in waves
- A small group, their reaction, then a larger group or a stop [claim, fits ours]. Judge a Short after two days, a long film after seven, the first films of a new channel after two weeks (our own rule).
- In the first 48 hours change nothing but errors. A weak film is not deleted and not uploaded twice; its lesson goes into the next one.
- First the home feed, then the column beside other films [claim]. That place needs a clear audience, so stay on one line.

## 6. The end of a film starts the next one
- The last sentence closes the question. Then one line names the next film.
- On the day it opens: playlist, link in the description, the Shorts of the week point to the long film.
- A new film goes first to those who watched the last one [claim]. Five films on one line before another line is tried.
- The video calls time spent on YouTube after our film the strongest signal [claim]. YouTube itself names how long people watch, likes and dislikes, and surveys about whether it was worth it [YT]. So no tricks that hold people and leave them annoyed.

## 7. Talk back
- One real question about the subject in every film or in the first comment. Replies by the skill `channel-comments`.
- Per film: subscribers won and lost, returning viewers, what the comments ask for. A question asked twice is a subject.

## 8. Left out on purpose
- "Use an old trusted mail address": no proof, and the channel exists already.
- "No promotion in the first 24 hours": our Shorts were shown within hours [ours].
- The offer of a free channel review in a chat group: advertising.

## 9. With which tool
Owner's YouTube connector (`youtube_...`): `update_channel`, `set_banner`, `add_section`, `create_playlist`, `add_to_playlist`, `upload_subtitles`, `set_thumbnail`, `update_video`, `post_comment`, `get_analytics`. Only by hand in Studio: picture and name of the channel, pinned comment, "Related video", end screen, the share who swiped away. Impressions and click rate: Studio, until the connector has them.

## 10. Before `publish`, one line each
viewer line · title names the thing · description full · own subtitles · cover readable when small · thing named in ten seconds · next film named · playlist

Sources: https://support.google.com/youtube/answer/7628154 (click rate), https://support.google.com/youtube/answer/16533387 (recommendations).

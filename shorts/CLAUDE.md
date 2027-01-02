# Working rules for the channel (read before any work in shorts/)

If you are a helper agent, do only the task you were given; this page is for the main conversation.

## Budget: use the limits, do not burn them

This repository is public. Nothing about the owner (name, mail, other work, plans, money) goes into any file or commit.

Standing wish of the owner (30 December 2026): the token limits are used every day, nothing is lost at a reset. The highest effort is allowed where it makes the video better.

- See the state first: `list_events` of this session, kinds `["rate_limit_event"]`, newest entry, `unifiedWindows`: `five_hour` and `seven_day`, each with `utilization` and `resetsAt`. The numbers cover the whole account, also the owner's own chats and other scheduled tasks.
- `tools/spend.py` reads our own use from the transcripts on disk without tokens: about one dollar of list price is one percent of the five hours (1 January, holiday promotion). `spend.py watch START DOLLARS` in the background wakes the conversation when our share is used. The rest of the utilization is the owner's other chats: if it grows faster than our dollars, stop helpers earlier.
- Pace: `seven_day` should be near the share of the week that has passed since the last reset. Behind it: after the duty work take the next point of the list below. Ahead of it: duty work only.
- Reserve for the owner: from 6:30 to 23:00 Warsaw start nothing heavy above 75 % of the five hours, at night above 90 %. **By day stop running helpers too when 80 % is reached** (on 1 January they ran on to 100 % and the owner was locked out until 14:00). Weekly stop at 92 %; on the day of the reset, after 9:00, at 97 %.
- Measured on 30 December: four helpers at the highest effort together with this conversation took 38 % of the five hours in 18 minutes; a full five-hour window is about 13 % of the week. So: read the limits BEFORE starting helpers, never in the same step; at most two at the highest effort at a time, started soon after a window reset and at night; the third and fourth only when the first ones are done.
- Measured on 31 December: one Short with search, edit, review and repair is about 3 % of the week, a review of the long film at the highest effort about 1 %, its edit about 2 %. One step of a conversation with 300,000 tokens costs as much as four with 70,000: few steps here, the work in fresh helpers.
- When a window is nearly used: stop the helpers (TaskStop, their work is kept), note their ids and the order in `long.json` or in a reminder, continue them with SendMessage after the reset.
- The night belongs to the channel, but other scheduled tasks of the account run between 6:30 and 9:00 Warsaw and live on the same limits: that is what the reserve is for.
- A helper reads its whole context again at every step. Above about 300,000 tokens do not continue it: let it write `state.md` (done, half finished, next) and start a fresh one with an `order.md` in the work folder.
- Until Monday 4 January 2027, 01:00 Warsaw, usage counts only half (holiday promotion of the plan): heavy work belongs before that hour.
- **No single wait above 4 minutes.** The memory of a helper is kept cheap for 5 minutes only; after a longer command its whole context is billed again, twelve times the price of a normal step. Measured on 31 December over 29 helpers: 53 of 236 dollars (list price) went into such waits, mostly 6 to 10 minute renders. Full renders, `long.py build`, `listen.py`, `hear.py` of long files: in the background with a log, a look every 3 to 4 minutes. Write this into every order.
- **One call instead of ten.** The most frequent actions have tools: `look.py` (any contact sheet), `cut.py` (any cuts), `commons.py`, `pexels.py`, `nasa.py`. No own scripts for these. An action done three times by hand becomes a tool. The language does not matter: 70 % of a render is the encoder, under 5 % is Python.
- A helper above 300,000 tokens stops with `state.md`, a fresh one goes on (the Atlantic helper reached 580,000: its last steps cost six times those of a fresh one).
- A second machine: `parallel.md` is the order for another session. It shares the plan's limits, but has its own processor.
- Never pay for extra usage. Never make a video, a check or a rewrite only to use tokens.

## Order of work

1. Empty main slots of the next three days.
2. The long video for the next Sunday.
3. Second slots, then main slots up to seven days ahead. Not further: the numbers of the published videos must still be able to change the next ones.
4. Checked facts, scripts and shot lists for the next ten topics (`status: todo`, `folder` in `topics.json`).
5. The long video after the next one.
6. One repair of a weak place that reviewers or viewers named twice (tool, skill, lesson).

Nothing useful left: stop. A weak or repeated video costs the channel more than unused tokens.

## Direction from 7 January 2027

Decided on 2 January 2027; the owner allowed changes of the plan that day ("change the plan whenever you think it is right"). Until then nothing changes: the finished films of 2 to 6 January go out as planned.

1. **The long film is the main work, the Shorts come out of it.** One research a week, one film on Sunday with six or seven chapters, and **a Short every day** of the week after it (owner, 2 January: daily stays). Each Short is one chapter, complete in itself: same facts, same footage, same voice, but its own first second. They go out after the film, because a Short can link only to a film that is public. This makes seven Shorts cheaper than seven subjects. A Short that fails the review is never published just to fill the day.
2. **Subject: real people and machines at the limit, and what gave way first.** With the original film of the event, without generated pictures. Topics 29 to 34; together they are one long film ("What Breaks First When Humans Go Too Far", working title). The people are real: names, dates and injuries only with two sources, the dead with respect, nothing invented.
3. **First second:** a machine or a person in danger, moving, recognisable on a small screen. No landscape, no skyline, no view from above, no still. Second sentence: the next problem, no background before second 10.
4. **Comparison on 15 January:** the first six films, the chain films (Jupiter, hurricane, hole) and the first true events, at the same age: the share who stay, then the views of the first two days, then subscribers. The best form gets the weeks after that.
5. **Growth rules** are in `.claude/skills/channel-growth/SKILL.md` (asked for by the owner on 2 January). Read it when you choose a subject, write a title or make a cover, when you publish, and when you judge how a film did.

## Who does what

- The main conversation is long, and every step in it reads all of it again. It decides, starts helpers, looks once at the result and publishes.
- Long work goes to helper agents. They start empty and use the same disk: facts and script (highest effort), review (highest effort, a fresh one every round, no opinion of ours), editing (normal effort), footage search and mechanical work (a cheaper model).
- The processor is the bottleneck, not the tokens: one job with photos or rendering at a time. While it runs, helpers do work that only needs the web.

## With the owner

- Changes of the rules for the videos are proposed first, with a recommendation, then written into the skill.
- Messages only for a decision, a problem, or a comment that deserves a reply. Short, in Ukrainian.

"""What works? Keeps the numbers of every published Short and compares them at the same age.
python3 tools/stats.py stats.json rows.json [YYYY-MM-DD]     adds one line per video and prints the table and the advice
rows.json: [{"title": "...", "views": 1000, "likes": 20, "comments": 0, "seconds": 30, "shares": 0, "engaged": 46.5, "stayed": 72.5, "first_day": 900, "url": "..."}, ...]
seconds = average view duration; engaged = 100 * engaged_views / views of YouTube Analytics (watched past the first seconds), both from one request; stayed = the share in % that did not swipe away, only in YouTube Studio
("viewed / swiped away"), it measures the hook. first_day = views on the day of publication from YouTube Analytics (field date), needs no run on that evening. Everything but title and views may be missing. Never put "engaged" into "stayed": they are different measures.
stats.json: {"updated": date, "videos": [{"id", "title", "published", "length", "hook", "snaps": [[date, views, likes, comments, seconds, shares, engaged, stayed], ...]}]}, private: it is not kept in this repo
Take the numbers every day from the same service at the same hour: the services lag behind YouTube Studio by some hours.
topics.json gives the id, the day of publication and the kind of hook: disaster (it breaks in the first second), contradiction (two facts that do not fit), number (one striking figure), repeat (the title says what the voice says), chain (every film of 60 seconds or more: a chain of problem and fix, see format_chain.md)"""
import sys, json, os, datetime as dt
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); f, rows = sys.argv[1], json.load(open(sys.argv[2])); day = sys.argv[3] if len(sys.argv) > 3 else dt.date.today().isoformat()
S = json.load(open(f)) if os.path.exists(f) else dict(videos=[]); T = json.load(open(R + '/topics.json')); T = T if isinstance(T, list) else T['topics']; V = {v['title']: v for v in S['videos']}
for t in T:                                                  # every published or scheduled topic has its line
    if t.get('status') in ('scheduled', 'published'):
        v = V.get(t['title']) or next((x for x in S['videos'] if x.get('id') == t['id'] and not x['snaps']), None) or dict(snaps=[]); V[t['title']] = v; v.update({k: t[k] for k in ('id', 'title', 'hook', 'length') if t.get(k)}); v['published'] = (t.get('date') or v.get('published') or '')[:10]; v['at'] = (t.get('date') or '')[11:16] or v.get('at', ''); v['hook'] = 'chain' if (v.get('length') or 0) >= 60 else v.get('hook', '?')
        if v not in S['videos']: S['videos'].append(v)
live = {t['title'] for t in T if t.get('status') in ('scheduled', 'published')}; S['videos'] = [v for v in S['videos'] if v['snaps'] or v['title'] in live]      # a video taken out of the queue leaves the table
for r in rows:
    v = V.get(r['title'])
    if not v: print('not in topics.json:', r['title']); continue
    if r.get('url'): v['url'] = r['url']
    if r.get('first_day'): v['d1'] = r['first_day']
    old = next((s for s in v['snaps'] if s[0] == day), []); new = [day, r.get('views') or 0, r.get('likes') or 0, r.get('comments') or 0, r.get('seconds'), r.get('shares') or 0, r.get('engaged'), r.get('stayed')]
    v['snaps'] = [s for s in v['snaps'] if s[0] != day] + [[n if n is not None else (old + [None] * 8)[i] for i, n in enumerate(new)]]      # a second run on the same day fills the gaps
S['videos'].sort(key=lambda v: v.get('published') or '9'); S['updated'] = day; age = lambda v, d: (dt.date.fromisoformat(d) - dt.date.fromisoformat(v['published'])).days
print(f"{'video':44} {'hook':13} {'age':>3} {'day 1':>6} {'views':>6} {'like%':>6} {'com':>4} {'stay%':>6} {'eng%':>6} {'seen%':>6}"); G = {}      # day 1 = the count in the evening of the publication day, the first fair comparison
last = lambda v, i: next((q[i] for q in reversed(v['snaps']) if len(q) > i and q[i]), None); num = lambda x: '-' if x is None else f'{x:.0f}'
for v in S['videos']:
    if not v['snaps']: continue
    d, n, l, c = v['snaps'][-1][:4]; sec, eng, st = last(v, 4), last(v, 6), last(v, 7); seen = 100 * sec / v['length'] if sec and v.get('length') else None; e = [v['d1']] if v.get('d1') else [q[1] for q in v['snaps'] if age(v, q[0]) == 0]
    print(f"{v['title'][:44]:44} {v.get('hook', '?'):13} {age(v, d):3} {e[0] if e else '-':>6} {n:6} {100 * l / n if n else 0:6.1f} {c:4} {num(st):>6} {num(eng):>6} {num(seen):>6}")
    two = next((q[1] for q in v['snaps'] if age(v, q[0]) >= 2), None); G.setdefault(v.get('hook', '?'), []).append((two, seen, st))      # views: the same age for everybody, the first count at two days or later
mid = lambda a: sorted(a)[len(a) // 2] if a else None
print('\nby hook (middle values; stay% shows the hook itself, views also depend on the topic and on the feed):')
for h, a in sorted(G.items(), key=lambda x: -(mid([y[2] for y in x[1] if y[2]]) or 0)): print(f"  {h:13} {len(a)} videos, stay {num(mid([y[2] for y in a if y[2]]))} %, seen {num(mid([y[1] for y in a if y[1]]))} %, views at two days {num(mid([y[0] for y in a if y[0]]))}")
A = []
for v in S['videos']:
    sec, st = (last(v, 4), last(v, 7)) if v['snaps'] else (None, None)
    if sec and v.get('length') and 100 * sec / v['length'] < 60: A.append(f"{v['title']}: seen only {100 * sec / v['length']:.0f} %. The middle is too slow: next videos of this kind 25-35 s, no shot without a new fact")
    if st and st < 65: A.append(f"{v['title']}: {100 - st:.0f} % swiped away. The opening is weak: do not repeat this kind of opening, give the queued videos of this kind another one")
for i, what in ((2, 'stay%'), (0, 'views')):                 # one video proves nothing: a kind needs two
    E = {h: mid([y[i] for y in a if y[i]]) for h, a in G.items() if len([y for y in a if y[i]]) >= 2}
    if len(E) > 1: A.append(f"hook '{max(E, key=E.get)}' leads by {what}. Use it for two of the next three videos, keep the third for another kind, so that the comparison goes on"); break
print('\n' + ('\n'.join('- ' + a for a in A) if A else 'Too little data for advice: at least two videos of every kind with an age of two days.')); json.dump(S, open(f, 'w'), ensure_ascii=False, indent=1)

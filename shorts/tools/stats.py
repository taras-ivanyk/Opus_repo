"""What works? Keeps the numbers of every published Short and compares them at the same age.
python3 tools/stats.py stats.json rows.json [YYYY-MM-DD]     adds one line per video and prints the table and the advice
rows.json: [{"title": "...", "views": 1000, "likes": 20, "comments": 0, "seconds": 30, "shares": 0, "url": "..."}, ...] as the analytics service gives them (seconds = average view duration, null if unknown; the url is optional)
stats.json: {"updated": date, "videos": [{"id", "title", "published", "length", "hook", "snaps": [[date, views, likes, comments, seconds, shares], ...]}]}, private: it is not kept in this repo
Take the numbers every day from the same service at the same hour: the services lag behind YouTube Studio by some hours.
topics.json gives the id, the day of publication and the kind of hook: disaster (it breaks in the first second), contradiction (two facts that do not fit), number (one striking figure), repeat (the title says what the voice says)"""
import sys, json, os, datetime as dt
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); f, rows = sys.argv[1], json.load(open(sys.argv[2])); day = sys.argv[3] if len(sys.argv) > 3 else dt.date.today().isoformat()
S = json.load(open(f)) if os.path.exists(f) else dict(videos=[]); T = json.load(open(R + '/topics.json')); T = T if isinstance(T, list) else T['topics']; V = {v['title']: v for v in S['videos']}
for t in T:                                                  # every published or scheduled topic has its line
    if t.get('status') in ('scheduled', 'published'):
        v = V.setdefault(t['title'], dict(snaps=[])); v.update({k: t[k] for k in ('id', 'title', 'hook', 'length') if t.get(k)}); v['published'] = (t.get('date') or v.get('published') or '')[:10]
        if v not in S['videos']: S['videos'].append(v)
for r in rows:
    v = V.get(r['title'])
    if not v: print('not in topics.json:', r['title']); continue
    if r.get('url'): v['url'] = r['url']
    v['snaps'] = [s for s in v['snaps'] if s[0] != day] + [[day, r.get('views') or 0, r.get('likes') or 0, r.get('comments') or 0, r.get('seconds'), r.get('shares') or 0]]
S['videos'].sort(key=lambda v: v.get('published') or '9'); S['updated'] = day; age = lambda v, d: (dt.date.fromisoformat(d) - dt.date.fromisoformat(v['published'])).days
print(f"{'video':44} {'hook':13} {'age':>3} {'day 1':>6} {'views':>6} {'like%':>6} {'com':>4} {'seen%':>6}"); G = {}      # day 1 = the count in the evening of the publication day, the first fair comparison
for v in S['videos']:
    if not v['snaps']: continue
    d, n, l, c, s, sh = v['snaps'][-1]; seen = 100 * s / v['length'] if s and v.get('length') else None; e = [q[1] for q in v['snaps'] if age(v, q[0]) == 0]; print(f"{v['title'][:44]:44} {v.get('hook', '?'):13} {age(v, d):3} {e[0] if e else '-':>6} {n:6} {100 * l / n if n else 0:6.1f} {c:4} {'-' if seen is None else round(seen):>6}")
    for q in v['snaps']:                                     # the same age for everybody: the first count at two days or later
        if age(v, q[0]) >= 2: G.setdefault(v.get('hook', '?'), []).append((q[1], 100 * q[4] / v['length'] if q[4] and v.get('length') else None)); break
if G:
    print('\nby hook, first count at an age of two days or more:')
    for h, a in sorted(G.items(), key=lambda x: -sorted(y[0] for y in x[1])[len(x[1]) // 2]): p = [x[1] for x in a if x[1]]; print(f"  {h:13} {len(a)} videos, middle value {sorted(y[0] for y in a)[len(a) // 2]} views" + (f", seen {sum(p) / len(p):.0f} %" if p else ''))
A = []
for v in S['videos']:
    if v['snaps'] and v.get('length') and v['snaps'][-1][4]:
        p = 100 * v['snaps'][-1][4] / v['length']
        if p < 60: A.append(f"{v['title']}: seen only {p:.0f} %. The middle is too slow: next videos of this kind 25-35 s, no shot without a new fact")
E = [h for h in G if len(G[h]) >= 2]                         # one video proves nothing
if len(E) > 1: b = max(E, key=lambda h: sorted(y[0] for y in G[h])[len(G[h]) // 2]); A.append(f"hook '{b}' leads. Use it for two of the next three videos, keep the third for another kind, so that the comparison goes on")
print('\n' + ('\n'.join('- ' + a for a in A) if A else 'Too little data for advice: at least two videos of every kind with an age of two days.')); json.dump(S, open(f, 'w'), ensure_ascii=False, indent=1)

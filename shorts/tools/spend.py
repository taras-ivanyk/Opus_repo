#!/usr/bin/env python3
"""How much of the five-hour window this session and its helpers have used, from the transcripts on disk, without asking anybody (no tokens).

  spend.py since 2027-01-01T13:00Z [until ...]          list price in dollars since then, per helper
  spend.py watch 2027-01-01T13:00Z DOLLARS              waits until this sum is reached, then ends (run it in the background: its end wakes the conversation, which then stops the helpers)
One percent of the window in dollars: compare `since` with the utilization of the newest rate_limit_event. The owner's own chats are not in here: leave room for them.
"""
import sys, os, json, glob, time, datetime as D
ROOT = '/root/.claude/projects'; PRICE = {'opus': (5, 25), 'sonnet': (3, 15), 'haiku': (1, 5), 'fable': (10, 50)}
ts = lambda s: D.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()


def cost(a, b=1e12):
    out = {}
    for f in glob.glob(ROOT + '/**/*.jsonl', recursive=True):
        if os.path.getmtime(f) < a:
            continue
        seen = {}
        for l in open(f, errors='ignore'):
            if '"usage"' not in l:
                continue
            try:
                d = json.loads(l)
            except Exception:
                continue
            m = d.get('message') or {}; u = m.get('usage'); t = d.get('timestamp')
            if not u or not t or not a <= ts(t) < b:
                continue
            p = next((v for k, v in PRICE.items() if k in (m.get('model') or '')), PRICE['opus']); c = u.get('cache_creation') or {}
            w1 = c.get('ephemeral_1h_input_tokens', 0); w5 = c.get('ephemeral_5m_input_tokens', u.get('cache_creation_input_tokens', 0) - w1)
            seen[m.get('id') or t] = (p[0] * (u.get('input_tokens', 0) + 2 * w1 + 1.25 * w5 + .1 * u.get('cache_read_input_tokens', 0)) + p[1] * u.get('output_tokens', 0)) / 1e6
        if seen:
            out[os.path.basename(f)[:30]] = (sum(seen.values()), len(seen))
    return out


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    a = ts(sys.argv[2])
    if sys.argv[1] == 'watch':
        while True:
            s = sum(v[0] for v in cost(a).values())
            if s >= float(sys.argv[3]):
                print(f'{s:.1f} dollars since {sys.argv[2]}: limit reached, stop the helpers'); break
            time.sleep(60)
    else:
        r = cost(a, ts(sys.argv[3]) if len(sys.argv) > 3 else 1e12)
        for k, v in sorted(r.items(), key=lambda x: -x[1][0]):
            print(f'{v[0]:7.2f}  {v[1]:4d} steps  {k}')
        print(f'{sum(v[0] for v in r.values()):7.2f}  all')

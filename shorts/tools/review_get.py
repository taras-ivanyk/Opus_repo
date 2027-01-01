#!/usr/bin/env python3
"""Takes the JSON out of a helper's final report and stores it: review_get.py AGENT_ID OUT.json [OUT2.json]"""
import sys, json, glob
f = glob.glob(f'/root/.claude/projects/**/agent-{sys.argv[1]}.jsonl', recursive=True)[0]; best = None
for l in open(f):
    c = (json.loads(l).get('message') or {}).get('content')
    for x in c if isinstance(c, list) else []:
        if x.get('type') == 'tool_use' and x['name'] == 'SubagentHandback':
            best = next((v for v in x['input'].values() if isinstance(v, str) and '"verdict"' in v), best)
        if x.get('type') == 'text' and '"verdict"' in x['text']:
            best = best or x['text']
j = json.loads(best[best.index('{'):best.rindex('}') + 1])
for o in sys.argv[2:]:
    json.dump(j, open(o, 'w'), ensure_ascii=False, indent=1)
print(j['verdict'], len(j['problems']), 'problems')

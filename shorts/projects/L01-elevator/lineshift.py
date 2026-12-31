"""One small mapping for repair 1: old line numbers -> new ones (82-84 cut, one new line after 62, one after 89). Run once on mk.py, plan.py and part_*.json."""
import json,re
def N(n):
    if n in(82,83,84):return None
    return n if n<=62 else n+1 if n<=81 else n-2 if n<=89 else n-1
def at(a):
    a=str(a);n,s,r=a.partition('+');m=N(int(n));return None if m is None else f'{m}{s}{r}'
if __name__=='__main__':
    for p in 'abc':
        f=f'part_{p}.json';d=json.load(open(f));d['shots']=[dict(s,at=at(s['at'])) for s in d['shots'] if at(s['at'])];json.dump(d,open(f,'w'),indent=1,ensure_ascii=False)
    s=open('mk.py').read()
    def r(m):
        a=at(m[2].strip("'"));return f"{m[1]}'{a}'," if a else f"{m[1]}'CUT',"
    s=re.sub(r"\b([VPGD]\()('?\d+(?:\+[\d.]+)?'?),",r,s);s=re.sub(r"[VPGD]\('CUT',[^;\n]*;?","",s);open('mk.py','w').write(s)
    s=open('plan.py').read();q=lambda m:f"{m[1]}'{at(m[2])}'"
    s=re.sub(r"(\b(?:st|tg)\()'(\d+(?:\+[\d.]+)?)'",q,s);s=re.sub(r"(when=)'(\d+(?:\+[\d.]+)?)'",q,s);s=re.sub(r"(\()'(\d+)'(?=,'[A-Z])",q,s);open('plan.py','w').write(s)

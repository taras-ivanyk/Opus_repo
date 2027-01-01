"""Fetches single files from Wikimedia Commons patiently: one at a time, a minute apart, and as long a pause as the server asks for. wm_get.py 'File name.jpg=width' ... (width 0 = original)"""
import sys,hashlib,urllib.request,urllib.parse,urllib.error,time,os
UA={'User-Agent':'shorts-footage/1.0 (generic client)'}
todo=[a.rsplit('=',1) for a in sys.argv[1:]]; end=time.time()+5*3600
while todo and time.time()<end:
    n,w=todo.pop(0); k=n.replace(' ','_'); h=hashlib.md5(k.encode()).hexdigest(); q=urllib.parse.quote(k); b=f'https://upload.wikimedia.org/wikipedia/commons/'
    u=b+f'thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}' if w!='0' else b+f'{h[0]}/{h[:2]}/{q}'
    try:
        d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); open(k,"wb").write(d); print('got',k,len(d),flush=True); time.sleep(45)
    except urllib.error.HTTPError as e:
        r=int(e.headers.get('retry-after') or 60); print(e.code,k,'pause',r,flush=True)
        if e.code==429: todo.append([n,w]); time.sleep(min(r+30,600))
        else: time.sleep(20)
    except Exception as e: print(type(e).__name__,k,flush=True); todo.append([n,w]); time.sleep(60)
print('left:',[t[0] for t in todo])

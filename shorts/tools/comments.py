"""Prints the public comments (first page) under YouTube videos. Read only.
python3 tools/comments.py VIDEO_ID [VIDEO_ID ...]"""
import re,json,sys,urllib.request as u
H={'Content-Type':'application/json','Accept-Language':'en'}
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for x in o: yield from walk(x,k)
def nxt(body,ver):
    body['context']={'client':{'clientName':'WEB','clientVersion':ver,'hl':'en'}}
    return json.load(u.urlopen(u.Request('https://www.youtube.com/youtubei/v1/next?prettyPrint=false',json.dumps(body).encode(),H),timeout=30))
for v in sys.argv[1:]:
    t=u.urlopen(u.Request('https://www.youtube.com/watch?v='+v,headers={'Accept-Language':'en'}),timeout=30).read().decode()
    ver=(re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)',t) or [0,'2.20261201.00.00'])[1]
    g=lambda p:(re.search(p,t) or [0,None])[1]
    print('==',v,g(r'<title>(.*?)</title>'),'views',g(r'"viewCount":"(\d+)"'),'status',g(r'"playabilityStatus":\{"status":"(\w+)"'))
    r=nxt({'videoId':v},ver); tok=None
    for s in walk(r,'itemSectionRenderer'):
        if s.get('sectionIdentifier')=='comment-item-section': tok=next(walk(s,'token'),None)
    if not tok: print('no comment section token'); continue
    c=nxt({'continuation':tok},ver)
    n=0
    def show(d,mark):
        for p in walk(d,'commentEntityPayload'):
            print(mark,p['author']['displayName'],'(CHANNEL)' if p['author'].get('isCreator') else '','|',p['properties'].get('publishedTime'),'|',p['properties']['content']['content'],'| likes',p['toolbar'].get('likeCountNotliked') or 0,'replies',p['toolbar'].get('replyCount') or 0)
    for p in walk(c,'commentEntityPayload'): n+=1
    show(c,'-')
    for th in walk(c,'commentRepliesRenderer'):
        t2=next(walk(th,'token'),None)
        if t2: show(nxt({'continuation':t2},ver),'   reply:')
    print(n,'comments')

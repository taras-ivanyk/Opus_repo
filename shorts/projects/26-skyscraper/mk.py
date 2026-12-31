import json
S=[]
def s(src,to,**k):                                                # to = last frame, 24 a second
    a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':round(to/24,4)},sound_db=None,**k))
s('opener.mp4',22)
s('rise.mp4',75)                                                   # one movement of the camera, two entries: up along the tower, then the whole of it
s('rise.mp4',114,i=round(53/24,4))
s('src/p20591230c.jpg',133,dolly=[0,.12],pan=[[-10,0],[10,0]],px=.56,zoom=1.08)
s('nine.mp4',161)
s('press.mp4',185,i=.45,px=[.42,.47],zoom=[1.0,1.05])
s('lift2.mp4',209)
s('burj2.mp4',254,i=.3,zoom=[1.38,1.03],px=[.24,.35],py=[.80,.15],grade=[{'name':'deep','k':.30},{'name':'cold','k':.7}])
s('src/p41115659.jpg',280,zoom=[1.0,1.10],px=[.4,.55],dolly=[0,.1])
s('src/p40624647.jpg',304,zoom=[1.0,1.06],px=.1,py=[.55,.35],dolly=[0,.10],pan=[[-8,0],[8,0]])
s('src/p28951257.jpg',326,zoom=[1.0,1.16],px=.47,py=.4,dolly=[0,.34])
s('src/p31161354.jpg',344,px=.25,zoom=[1.02,1.10],dolly=[0,.08])
s('button.mp4',361,i=.38,px=[.45,.45])
s('gold2.mp4',378,i=0,px=.5)
s('wind.mp4',413,i=.2,px=.5,zoom=[1.0,1.06])
s('sway.mp4',470)                                                  # one drawing, two entries: the tower, then the cabin
s('sway.mp4',510,i=round(57/24,4))
s('ny2.mp4',551,fx=[{'name':'fog','k':.55}])
s('feet.mp4',582,i=1.0,px=[.06,.12])
s('stairs2.mp4',618)
s('climb.mp4',648,i=.3,px=[.12,.16])
s('src/p9409990c.jpg',699,dolly=[0,.12],pan=[[-8,0],[8,0]],zoom=1.2,px=.25,py=.55)
s('floors.mp4',740,i=.3,px=.5,speed=1.0)
s('src/p18533100.jpg',781,zoom=[1.0,1.18],px=.55,py=[.5,.8],dolly=[0,.12])
s('plan1.mp4',861)
s('plan2.mp4',937)
END=S[-1]['to']
T=lambda a,b,l,x=540,at=230,s=72,c='white',**k:{'type':'tag','from':a,'to':b,'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
H=lambda a,b,l1,l2,c='yellow',**k:{'type':'stat','from':a,'to':b,'l1':l1,'l2':l2,'color':c,**k}
hud=[{'type':'hook','from':0,'to':2.1,'l1':'BUILD HIGHER.','l2':'GET LESS ROOM.','color':'yellow','s1':168,'s2':168,'y':326},
 T(0,2.0,'IMPOSSIBLE #12',at=558,s=50),
 H(9.1,10.55,'ONE RIDE IN A TOWER','500 TO 600 m',s2=160),
 H(21.35,22.92,'A NEW YORK TOWER, 2019','STUCK FOR 85 MIN',s2=130),
 T(23.0,24.22,'A NEW IMPOSSIBLE THING EVERY DAY',s=56,c='yellow',at=230),
 H(24.35,25.72,'STEPS TO THE TOP','28,000'),
 H(27.6,29.08,'OXYGEN IN EVERY BREATH','ABOUT HALF','blue',s2=170),
 T(36.1,END,'LEFT FOR THE BUILDING: 1 %',s=88,c='yellow',at=420,point=[540,880],hold=True)]
last=json.load(open('seg.json'))[-1]['end'];M=dict(file='../../.cache/music/16.mp3',start=round(151.7-last-.2,2),db=-12)
E=dict(title="You Can't Build a 5 km Skyscraper",highlight="can't five kilometres nine upstairs hundred itself again wind swing stops York thousand half elevators nothing no room".split()+['you\u200b','new\u200b'],
 music=M,shots=S,hud=hud,sfx=[])
E['cap_at']={'skyscraper five':.95,'fall.':4.10,'metres,':9.74,'a steel rope mostly':10.66,'And again.':14.98,'The ropes start to':17.34,'Twenty-eight thousand':24.29,'of them.':25.28}       # captions on their words (Whisper, checked against the loudness of the voice)
json.dump(E,open('edit.json','w'),indent=1)
g=json.load(open('seg.json'))
for x in g:
    if x['text'].startswith('With you'):x['text']='With you\u200b in it.'                                   # only this "you" is yellow (the invisible sign makes it another word)
    if x['text'].startswith('It happened'):x['text']='It happened in New\u200b York.'
json.dump(g,open('seg.json','w'),indent=1)
print(END,M,len(S),','.join(f"{(x['from']+x['to'])/2:.2f}" for x in S))

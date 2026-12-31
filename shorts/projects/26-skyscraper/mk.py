import json
S=[]
def s(src,to,**k):                                                # to = last frame, 24 a second
    a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':int(to/24*1e4+1e-6)/1e4},sound_db=None,**k))         # rounded down: a caption that ends with the cut must not stand on the next picture for one frame
s('opener.mp4',32)                                              # the real photo stays until 'skyscraper' is half spoken
s('rise.mp4',75)                                                   # one movement of the camera, two entries: up along the tower, then the whole of it
s('rise.mp4',109,i=round(43/24,4))
s('src/p20591231.jpg',133,dolly=[0,.12],pan=[[-10,0],[10,0]],px=.80,zoom=1.03)          # men at the end of a concrete pipe, all from behind
s('nine.mp4',161)
s('press.mp4',185,i=.45,px=[.42,.47],zoom=[1.0,1.05])
s('lift2.mp4',209)
s('burj2.mp4',254,i=.3,zoom=[1.38,1.03],px=[.24,.35],py=[.80,.15],grade=[{'name':'deep','k':.30},{'name':'cold','k':.7}])
s('src/p41115659.jpg',280,zoom=[1.0,1.10],px=[.4,.55],dolly=[0,.1])
s('src/p40624647.jpg',304,zoom=[1.0,1.06],px=.1,py=[.55,.35],dolly=[0,.10],pan=[[-8,0],[8,0]])
s('src/p28951257.jpg',322,zoom=[1.0,1.16],px=.47,py=.4,dolly=[0,.34])
s('open.mp4',344,i=.80,speed=1.36,zoom=1.49,px=.41,py=1.)          # doors slide open; the frame begins below the faces
s('call2.mp4',361)                                                 # call button, arrow up (button.py)
s('gold2.mp4',378,i=0,px=.5)
s('wind.mp4',420,i=.2,px=.5,zoom=[1.0,1.06])
s('sway.mp4',482,i=round(7/24,4))                                 # the drawing starts 7 frames later than it did, its ropes, the stop and the red lamp stay on their words
s('inlift.mp4',510,i=1.3,zoom=1.613,px=0.,py=1.)                   # left 62 % of the width, lower part: a hand on the rail, no face, no reflection of one
s('ny2.mp4',551,fx=[{'name':'fog','k':.55}])
s('feet.mp4',582,i=1.0,px=[.06,.12])
s('stairs2.mp4',618)
s('climb.mp4',648,i=.3,px=[.12,.16])
s('src/p9409990o.jpg',699,dolly=[.06,0],pan=[[-8,0],[8,0]],zoom=1.10,px=.5,py=.02)         # gloves, bottle, tube; the camera draws back, so the gloves stay below the label
s('floors.mp4',740,i=.3,px=.5,speed=1.0)
s('src/p18533100.jpg',792,zoom=[1.0,1.18],px=.55,py=[.5,.8],dolly=[0,.12])
s('plan1.mp4',861)
s('plan2.mp4',937)
END=S[-1]['to']
T=lambda a,b,l,x=540,at=230,s=72,c='white',**k:{'type':'tag','from':a,'to':b,'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
H=lambda a,b,l1,l2,c='yellow',**k:{'type':'stat','from':a,'to':b,'l1':l1,'l2':l2,'color':c,**k}
hud=[{'type':'hook','from':0,'to':2.1,'l1':'BUILD HIGHER.','l2':'GET LESS ROOM.','color':'yellow','s1':168,'s2':168,'y':326},
 T(0,2.0,'IMPOSSIBLE #12',at=558,s=50),
 H(21.35,22.92,'A NEW YORK TOWER, 2019','STUCK FOR 85 MIN',s2=130),
 T(23.0,24.22,'A NEW IMPOSSIBLE THING EVERY DAY',s=56,c='yellow',at=230),
 H(24.35,25.72,'STEPS TO THE TOP','28,000'),
 T(25.95,27.0,'5 km UP',s=110,c='yellow'),
 T(27.6,29.08,'OXYGEN IN EVERY BREATH',s=62,at=192,scrim=.42),T(27.6,29.08,'ABOUT HALF',s=142,c='blue',at=282),             # two labels close to the upper edge: free of the gloves
 T(36.1,END,'LEFT FOR THE BUILDING: 1 %',s=88,c='yellow',at=420,point=[540,880],hold=True)]
last=json.load(open('seg.json'))[-1]['end'];M=dict(file='../../.cache/music/16.mp3',start=round(151.7-last-.2,2),db=-12)
E=dict(title="You Can't Build a 5 km Skyscraper",highlight="can't five kilometres nine upstairs hundred itself again wind swing stops York thousand half elevators nothing no room".split()+['you\u200b','new\u200b'],
 music=M,shots=S,hud=hud,sfx=[])
E['cap_at']={'skyscraper':.95,'fall.':4.10,'a steel rope mostly':round(254/24,4),'And again.':14.98,'The ropes start to':17.34,'Twenty-eight thousand':24.29,'of them.':25.28}       # captions on their words (Whisper, checked against the loudness of the voice)
json.dump(E,open('edit.json','w'),indent=1)
g=json.load(open('seg.json'));o=[]
CUT={"You can't build a skyscraper five kilometres tall.":("You can't build a skyscraper",1.56,1.72,'five kilometres tall.'),                          # one sentence as two entries: compose.py never puts words of two entries into one caption, so names and
 'Past five hundred metres, a steel rope mostly lifts itself.':('Past five hundred metres',10.22,round(254/24,4),'a steel rope mostly lifts itself.'),      # numbers stay whole. Times: pauses in voice.wav. (With its comma "Past five hundred metres," is one letter too long for one caption.)
 'Not because it would fall. New concrete might reach nine.':('Not because it would fall.',4.41,4.75,'New concrete might reach nine.'),      # "fall." leaves with its picture, not over the men on the roof
 'It happened in New York.':('It happened',21.9,21.93,'in New\u200b York.')}
for x in g:
    c=CUT.get(x['text'].replace('\u200b',''))
    o+=[{'text':c[0],'start':x['start'],'end':c[1]},{'text':c[3],'start':c[2],'end':x['end']}] if c else [x]
for x in o:
    if x['text'].startswith('With you'):x['text']='With you\u200b in it.'                                   # only this "you" is yellow (the invisible sign makes it another word)
json.dump(o,open('seg.json','w'),indent=1)
print(END,M,len(S),','.join(f"{(x['from']+x['to'])/2:.2f}" for x in S))

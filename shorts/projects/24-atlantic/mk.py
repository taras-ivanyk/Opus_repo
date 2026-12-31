"""edit.json and the caption entries of seg.json. Run after tts.py (it needs the fresh seg.json with whole sentences); all times are frames, 24 a second."""
import json
S=[]
def s(src,to,**k):
    a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':int(to/24*1e4+1e-6)/1e4},sound_db=None,**k))
s('opener.mp4',27)                      # the old railway bridge in the Florida Keys runs out into the sea
s('globe.mp4',62)
s('ggate.mp4',112,i=2.5,speed=1.5,px=.50,zoom=[1.0,1.06])                                 # Golden Gate, tower in deep water
s('burjup.mp4',154,i=.7,speed=5.2,px=[.60,.51])                                           # Burj Khalifa, the camera tilts up to the tip
s('depth.mp4',206)
s('src/float_full.jpg',234,dolly=[0,.03],zoom=[1.0,1.10],px=.5,py=.52)              # the two floating bridges of Interstate 90
s('src/hood.jpg',269,px=[.34,.62],py=1.0,zoom=[1.13,1.20])                               # Hood Canal Bridge: the road on its pontoons (plates.py)
s('storm1.mp4',326)                     # the biggest wave of another storm breaks over a walkway (storm.py)
s('sink.mp4',393)                       # satellite picture: the west half breaks off and sinks at the word "sank", then back to the whole fjord (sink.py)
s('low.mp4',445)
s('src/wave.jpg',481,px=[.45,.38],zoom=[1.04,1.10],dolly=[0,.03],py=.5)
s('high.mp4',524)
s('dive.mp4',555)                       # the drawing again: down along one tower to the sea floor (depth.py dive)
s('storm2.mp4',584)                     # a wave swallows the walkway
s('plates.mp4',635,i=2.35,px=.55,zoom=[1.0,1.06])
s('icecoast.mp4',662,i=1.0,px=[.66,.60],speed=1.5)
s('src/thingvellir.jpg',709,dolly=[0,.16],zoom=[1.0,1.06],pan=[[0,0],[0,0]],py=.6)
s('src/walk_up.jpg',747,dolly=[0,.06],px=[.14,.160],py=.44,zoom=[1.0,1.14])                 # the far end stays where it is, we walk towards it
s('src/sign_full.jpg',796,dolly=[0,.02],zoom=[1.0,1.05],py=.5)                             # nearly flat: the posts stay straight
s('bridge.mp4',863)
END=S[-1]['to'];F=lambda n:round(n/24,4);CUT=lambda n:int(n/24*1e4+1e-6)/1e4          # a label with an arrow stays to the cut: the arrow does not fade
T=lambda a,b,l,x=540,at=230,s=72,c='white',**k:{'type':'tag','from':a,'to':b,'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
hud=[{'type':'hook','from':0,'to':2.45,'l1':'LONGEST BRIDGE SPAN: 2 km','l2':'ATLANTIC: 3,000 km','color':'yellow','s1':112,'s2':160,'y':326},
 T(0,2.0,'IMPOSSIBLE #13',at=524,s=50),
 T(F(208),F(233),'THESE HIGHWAYS FLOAT',at=300,s=88),
 T(F(236),F(268),'HOOD CANAL BRIDGE',at=236,s=84),
 T(F(271),F(325),'FOOTAGE: ANOTHER STORM',at=240,s=60),
 T(F(333),F(358),'WEST HALF SANK, 1979',x=560,at=390,s=88,c='yellow'),
 T(F(363),F(392),'HOOD CANAL: A FJORD',at=236,s=84),
 T(F(447),F(480),'THE ATLANTIC, ABOUT 1940',at=236,s=66),
 T(F(586),F(634),'ABOUT 2 cm A YEAR',at=236,s=104,c='yellow'),T(F(592),CUT(635),'AMERICA',x=230,at=1010,s=76,point=[40,1010],hold=True),T(F(592),CUT(635),'EUROPE',x=800,at=1010,s=76,point=[1010,1010],hold=True),
 T(F(637),F(661),'ICELAND',at=250,s=140),
 T(F(664),F(708),'THE RIFT, ON LAND',at=236,s=84),
 T(F(711),F(746),'BRIDGE BETWEEN CONTINENTS',at=236,s=78),
 T(F(750),CUT(796),'AMERICA',x=300,at=470,s=92,c='yellow',point=[66,470],hold=True),T(F(750),CUT(796),'EUROPE',x=790,at=470,s=92,c='yellow',point=[1014,470],hold=True)]
seg=json.load(open('seg.json'));last=seg[-1]['end'];M=dict(file='../../.cache/music/14.mp3',start=round(45.5-last-.2,2),db=-11.2)
E=dict(title="You Can't Build a Bridge Across the Atlantic",highlight="can't Atlantic four tallest surface float Seattle 1979 sank fjord 5 29 deep rough apart Iceland ashore walk Continents 15".split(),music=M,shots=S,hud=hud,sfx=[],shake=[{'at':13.85,'k':11,'len':.55}])
E['cap_y']={"You can't build a bridge":1440,'Near Seattle,':760,'they did.':760,'Then in 1979,':1440,'one storm':1440,'with waves':1390,'under 5 metres.':1390,'Too deep to stand.':1440,'Too rough to float.':1440,'Just to reach':1375,'the surface.':1375,"we've measured 29.":1410,'the Bridge Between':1400,'Continents.':1400}
json.dump(E,open('edit.json','w'),indent=1)
# captions: one entry = one or two captions; numbers and names stay whole; times from Whisper (words.py), checked against the loudness of the voice
if len(seg)==12:
    json.dump(seg,open('seg_voice.json','w'),indent=1);c=[("You can't build a bridge",.12,1.10),('across the Atlantic.',1.125,2.43),("You'd need towers",2.63,3.32),('four times as tall',3.33,4.66),('as the tallest',4.68,5.38),('building on Earth.',5.39,6.42),
     ('Just to reach',6.55,7.18),('the surface.',7.19,8.01),('So let it float.',8.60,9.55),('Near Seattle,',9.80,10.34),('they did.',10.35,11.06),('Then in 1979,',11.25,13.20),('one storm',13.40,13.84),('sank half of it.',13.85,14.83),
     ('And that was in a fjord,',15.10,16.33),('with waves',16.38,17.18),('under 5 metres.',17.19,18.46),('Out in the Atlantic,',18.60,20.0),("we've measured 29.",20.12,21.36),('Too deep to stand.',21.93,23.0),('Too rough to float.',23.2,24.19),
     ('And the two sides',24.42,25.20),('keep moving apart.',25.22,26.33),('But in Iceland,',26.55,27.55),('the rift between them',27.62,28.53),('comes ashore.',28.54,29.43),('And there,',29.60,30.22),('you can walk across',30.24,31.08),('the Bridge Between',31.13,31.98),('Continents.',32.0,32.81),('It\'s 15 metres long.',33.24,34.66)]
    json.dump([dict(text=a,start=b,end=e) for a,b,e in c],open('seg.json','w'),indent=1)
print(END,M,len(S),','.join(f"{(x['from']+x['to'])/2:.2f}" for x in S))

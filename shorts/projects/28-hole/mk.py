"""edit.json of the Short 'What If You Jumped Into a Hole Through the Earth?'  s(file, last frame): 24 frames a second"""
import json
S=[]
def s(src,to,**k):
    a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':int(to/24*1e4+1e-6)/1e4},sound_db=None,**k))
s('opener.mp4',58)
s('src/boots.mp4',99,i=2.75,px=.47,zoom=[1.12,1.2],py=1.,grade=[{'name':'cold','k':.5}])
s('through.mp4',144)
s('src/54_a_lavacrust.mp4',183,i=4.6,px=.46,py=.42,zoom=[1.35,1.5])
s('closing.mp4',224)
s('cool.mp4',288)
s('so_you.mp4',313)
s('fast.mp4',368)
s('out.mp4',406,i=55/24)
s('src/clouds.mp4',434,i=.3,zoom=[1.0,1.06],speed=2)
s('airin.mp4',463)
s('squeeze.mp4',511)
s('doubles.mp4',594)
s('src/62_b_freefall.mp4',636,i=.4,px=.5,zoom=[1.0,1.06])
s('rush.mp4',672)
s('src/62_c_parachute.jpg',710,px=.33,py=[.45,.50],zoom=[1.25,1.7])
s('src/canopy2.mp4',771,i=.5,px=[.02,.12],py=[.19,.17],zoom=[2.1,2.3])
s('src/softland.mp4',827,i=1.75,px=[.62,.72],py=.92,zoom=[1.55,1.45],speed=.9)
s('thicker.mp4',864)
s('src/63_a_diver.mp4',906,i=2.7,px=[.52,.52],zoom=[1.0,1.05],speed=.8)
s('heavy.mp4',954)
s('src/walk.mp4',1005,i=.3,px=.6,zoom=1.0)
s('src/bottle.mp4',1055,i=.4,px=.5)
s('freeze.mp4',1119)
s('src/ice.mp4',1152,i=.3,px=.55,py=.7,zoom=[1.2,1.3])
s('src/61_b_gauge.jpg',1189,px=[.455,.47],py=.5,zoom=[1.15,1.5])
s('solid.mp4',1271)
s('onair.mp4',1308)
s('onair2.mp4',1340)
s('src/write.mp4',1384,i=1.,px=.42,zoom=[1.0,1.06])
s('src/66_a_anvil.jpg',1426,px=.5,py=.5,zoom=[1.0,1.1])
s('src/66_b_laser.jpg',1457,px=[.15,.25],py=.5,zoom=[1.05,1.1])
s('src/fog.mp4',1498,i=5)
s('src/shovel.mp4',1571,i=.95,px=.42,py=.75,zoom=[1.35,1.4])
s('refill.mp4',1618)
s('src/02_b_shaft.mp4',1650,i=.8,px=.47,py=.5,zoom=[1.15,1.35])
s('togo.mp4',1712)
s('bottom.mp4',1761)
s('sky_.mp4',1818)
END=S[-1]['to'];C=lambda n:S[n-1]['from']+.03
T=lambda a,b,l,x=540,at=300,s=72,c='white',**k:{'type':'tag','from':a,'to':b,'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
Q=lambda a,b,l1,l2,c='yellow',**k:{'type':'stat','from':a,'to':b,'l1':l1,'l2':l2,'color':c,**k}
e=lambda n:S[n-1]['to']-.04
hud=[{'type':'hook','from':0,'to':2.38,'l1':'12,742 km','l2':'STRAIGHT DOWN','color':'yellow','s1':180,'s2':150,'y':326},
 T(0,2.38,'IMPOSSIBLE #17',at=522,s=50),
 T(C(3),e(3),'HOLE WIDER THAN TO SCALE',at=290,s=48),
 Q(10.4,e(6),'WE CHEAT: WALLS AT','20 °C',y=400),
 T(12.15,e(7),'AND SO DO YOU',at=330,s=92,c='yellow'),
 T(C(8),16.86,'WITHOUT AIR',at=200,s=72),
 {'type':'gauge','from':C(8),'to':16.88,'keys':[[13.19,0],[16.54,38]],'l1':'{0:,.0f} MINUTES','step':[1],'at':315,'s1':120,'scrim':0,'color':'yellow'},
 T(23.0,e(13),'PRESSURE',x=870,at=430,s=54,c='yellow'),
 Q(25.9,e(15),'AT FIRST','200 km/h = 124 mph',s2=132,y=370),
 Q(30.35,e(17),'FAST AS A PARACHUTE','18 km/h = 11 mph',s2=140,y=370),
 T(38.3,e(21),'AFTER 16 HOURS',at=330,s=92,c='yellow'),
 Q(40.1,e(22),'A WALKER: 5 km/h','YOU: 3 km/h',s2=160,y=370),
 Q(46.85,e(25),'NOT COLD AT ALL','20 °C = 68 °F',s2=160,y=370),
 Q(48.2,e(26),'PRESSURE','9,000 × NORMAL',s2=132,y=370),
 T(50.9,e(27),'AN ESTIMATE',at=320,s=84,c='yellow'),
 T(C(28),e(29),'CALCULATION',at=310,s=84,c='yellow'),
 Q(56.2,e(30),'SOLID FROM','260 TO 310 km',s2=150,y=370),
 Q(C(31)+.2,e(31),'REAL LAB PRESS','25,000 × NORMAL',s2=130,y=370),
 Q(60.95,e(33),'NITROGEN','78 % OF THE AIR',s2=140,y=370),
 Q(69.3,e(37),'DONE: 300 km','TO GO: 6,071 km',s2=140,y=330),
 T(74.5,END,'SUNDAY: THE WHOLE STORY, IN 9 MINUTES',at=250,s=66,hold=True),
 {'type':'gauge','from':24.85,'to':41.8,'keys':[[24.85,0,200],[27.7,0,200],[28.0,3,168],[28.6,12,99],[29.1,20,62],[30.3,40,18],[32.3,40,18],[34.5,43,15],[35.9,60,6.4],[36.9,100,3.5],[38.3,113,3],[41.8,120,3]],'l1':'{0:,.0f} km DOWN   {1:,.0f} km/h','step':[1,1],'at':190,'s1':64,'scrim':0,'color':'white'},
 {'type':'gauge','from':41.95,'to':55.8,'keys':[[41.95,120],[44.2,150],[49.5,150],[52.3,300],[55.8,300]],'l1':'{0:,.0f} km DOWN','step':[1],'at':190,'s1':64,'scrim':0,'color':'white'}]
hl='200 150 300 300, 150, 6,000 100 hole bottom land glows squeezes cheat cool thirty-eight minutes minutes. air air. doubles two hundred parachute parachute. thicker thicker. water water. walk walk. drink ice ice. temperature pressure three calculation nitrogen shovel six thousand sky sky.'.split()
json.dump({'format':'chain','title':'What If You Jumped Into a Hole Through the Earth?','highlight':hl,'cap_y':{'you land.':900,'and days later,':900,"That's nice,":880,'because now you can\'t':880,'crash.':880},'music':{'file':'../../.cache/music/20.mp3','start':round(280.7-END,2),'db':-14.0},'shots':S,'hud':hud,'sfx':[]},open('edit.json','w'),ensure_ascii=False,indent=1)
real=sum(x['to']-x['from'] for x in S if x['src'].startswith('src/'));print(len(S),'shots',END,'s, real',round(real/END*100),'%')
# ---- captions: a number never tears from its unit; times = pauses in voice.wav, digits instead of long number words (seg_raw.json = what tts.py made)
CUT={'At first, you':[('At first, you fall at',24.901,26.12),('200 kilometres an hour.',26.12,27.80)],'Past a hundred':[('Past 100 kilometres,',36.181,37.54),('the air is as heavy as water.',37.89,39.62)],
 'You want a':[('You want a drink.',42.07,42.84),('But at 150,',43.29,44.57),('the water in your bottle is ice.',44.73,46.46)],'And at about':[('And at about 300,',49.74,51.04),('it does the same to the air.',51.35,52.72)],
 'And the centre':[('And the centre of the Earth',67.59,68.67),('is still 6,000 kilometres down.',68.85,71.13)]}
o=[]
for x in json.load(open('seg_raw.json')):
    k=next((c for c in CUT if x['text'].startswith(c)),None);o+=[dict(text=a,start=b,end=c) for a,b,c in CUT[k]] if k else [x]
json.dump(o,open('seg.json','w'),ensure_ascii=False,indent=1)

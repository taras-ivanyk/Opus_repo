# writes edit.json
import json
S=lambda src,a,b,**k:dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':b},sound_db=None,**k)
q=lambda t:round(t*24)/24
C=[0,2.875,4.375,6.625,10.0,11.75,13.4583,16.9583,19.75,22.4167,24.0417,25.9167,28.4583,31.9583,33.75,35.5417,37.9167]
sh=[S('usgs.mp4',0,0,i=19.6,px=[.52,.56],zoom=[1.12,1.2],py=.75),
 S('usgs.mp4',0,0,i=26.6,px=[.38,.42]),
 S('hawaii.jpg',0,0,zoom=[1.05,2.0],px=.496,py=.509),
 S('up.mp4',0,0),
 S('island.jpg',0,0,zoom=[1.0,1.3],px=.435,py=.595),
 S('uw.mp4',0,0,i=.1,px=[.42,.5]),
 S('down.mp4',0,0),
 S('earth.mp4',0,0),
 S('mars.mp4',0,0),
 S('olympus2.jpg',0,0,zoom=[1.0,1.15],px=0,py=.35),
 S('olympus.jpg',0,0,zoom=[1.0,1.35],px=.52,py=.46),
 S('crab.jpg',0,0,zoom=[1.0,3.0],px=.5186,py=.54,grade=[{'name':'deep','k':.5}]),
 S('star.mp4',0,0,i=.3,zoom=[1.0,1.5]),
 S('star2.mp4',0,0,i=.2,zoom=[2.6,4.6]),
 S('hand.jpg',0,0,zoom=[1.0,2.1],px=.466,py=.357),
 S('hand.jpg',0,0,zoom=[4.6,6.6],px=.466,py=.357)]
for k,s in enumerate(sh): s['from'],s['to']=q(C[k]),q(C[k+1])
T=lambda a,b,l,x,y,s=72,c='white',**k:dict(type='tag',to=b,l1=l,x=x,at=y,s1=s,color=c,**{'from':a},**k)
ST=lambda a,b,l1,l2,c='yellow',s2=190,**k:dict(type='stat',to=b,l1=l1,l2=l2,color=c,s2=s2,**{'from':a},**k)
hud=[dict(type='hook',to=2.83,l1='8 KM HAVE',l2='ALREADY SUNK',color='red',s1=150,s2=185,y=330,**{'from':0}),
 T(0,2,'IMPOSSIBLE #11',540,590,50),
 T(4.55,6.58,'MAUNA LOA, HAWAII',540,560,92,'yellow',point=[536,950]),
 ST(8.35,9.95,'FROM BASE TO TOP','17 km',y=760,scrim=0),
 ST(10.5,11.7,'ABOVE THE SEA','4 km'),
 ST(12.0,13.42,'UNDER WATER','5 km','blue'),
 T(13.6,16.92,'5 km UNDER WATER',540,430,84,'blue'),dict(type='line',to=16.92,at=975,color='white',**{'from':14.35}),T(14.0,16.92,'8 km SUNK',540,1110,140,'red'),
 T(14.6,16.92,'SEA FLOOR',850,915,60),
 ST(18.7,19.7,'GRAVITY ON EARTH','1','yellow'),
 ST(20.7,22.37,'GRAVITY ON MARS','1/3','orange'),
 T(22.6,24.0,'OLYMPUS MONS, MARS',540,300,84,'orange'),
 ST(24.3,25.87,'OLYMPUS MONS','22 km','orange'),
 T(24.7,25.87,'EVEREST: 8.8 km',540,575,64),
 T(27.3,28.42,'NEUTRON STAR',540,640,84,'blue',point=[560,1015]),
 ST(29.6,31.92,'GRAVITY x','100 BILLION','blue',160),
 T(28.55,33.7,'NASA ANIMATION',540,1462,44),
 T(33.95,35.5,'TALLEST MOUNTAIN: < 1 mm',540,300,88,'yellow',point=[503,668]),
 T(35.7,37.9167,'MOUNTAIN',540,300,130,'red',point=[506,640],hold=True)]
X=lambda n,a,l,d:dict(name=n,at=a,len=l,db=d)
sfx=[X('boom',.05,1.4,-10),X('rocks',0,2.8,-14),X('rocks',2.88,1.5,-16),X('whoosh',4.3,1.2,-17),X('surf',10.0,1.8,-14),X('boom',13.55,1.6,-9),X('rocks',15.0,1.9,-12),X('whoosh',19.7,1.2,-18),X('whoosh',25.8,1.6,-16),X('boom',28.46,1.6,-9),X('whoosh',33.3,.8,-15)]
json.dump(dict(title="Earth Can't Hold a 20 km Mountain",highlight="twenty tried Mauna Loa seventeen four five eight sunk gave way planet Mars third Olympus Mons twenty-two neutron star billion tallest less millimetre climb".split(),music=dict(file='../../.cache/music/06.mp3',start=0,db=-13),shots=sh,hud=hud,sfx=sfx,shake=[{'at':13.55,'k':8,'len':1.2}]),open('work/09b-mountain/edit.json','w'),indent=1)

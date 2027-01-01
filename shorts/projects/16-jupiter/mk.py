"""edit.json of Short 16 'What If You Tried to Land on Jupiter?'.  All seconds below belong to voice_raw.wav (91.8 s); everything after 60 moves forward by Q, because voice_cut.py took the wind sentences out.  to = second of the cut; own scenes come from scenes.py"""
import json
S=[];Q=158/24;z=lambda t:t-Q if t>60 else t
def s(src,to,**k):
    to=z(to);a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':int(round(to*24)/24*1e4+1e-6)/1e4},sound_db=None,**k))
V=lambda n:'src/'+n+'.mp4'
s('opener.mp4',1.75);s('away.mp4',3.0);s('turn.mp4',4.33);s('approach.mp4',5.85);s('dive.mp4',8.58);s('europe.mp4',10.88)
s(V('chute_up'),12.80,i=.6,zoom=[1.0,1.08],py=.5);s(V('arc3'),14.50,px=.5,zoom=[1.15,1.3],py=.6)
s(V('arc1'),17.0,i=.3,px=.33,zoom=[1.0,1.12]);s(V('sun'),19.18,i=.6,px=.74,zoom=[1.0,1.12],py=.45)
s(V('arc2'),21.62,i=.5,px=.36,zoom=[1.5,1.75],py=.5)
s(V('centri'),23.1,i=4.85,px=.5);s(V('truck_up'),25.42,i=.3,zoom=[1.0,1.06],py=.4)
s('src/probe.jpg',27.1,zoom=[1.0,1.13],px=.5,py=.35);s('site.mp4',28.82)
s(V('fire'),30.33,i=.1,px=.22);s(V('three'),31.63,i=.3,px=.42);s('sink.mp4',33.0)
s('src/chair1.png',34.52,zoom=[1.0,1.10],px=.5,py=.5);s('src/chair1.png',36.1,zoom=[2.35,2.1],px=.50,py=.55);s('nofloor.mp4',39.68)
s(V('drift2d'),41.08,i=.8,px=.22,py=.4,zoom=[1.1,1.16]);s(V('hot1'),43.72,i=.0,px=.2);s('heavy.mp4',45.5);s('below.mp4',47.05)
s(V('burner'),48.84,i=.9,px=.62,zoom=[1.0,1.06]);s(V('lighter'),50.72,i=.1,speed=.62,px=.5,zoom=[1.0,1.06]);s(V('candle'),52.45,i=2.0,px=.42,zoom=[1.0,1.05])
s('reactor.mp4',55.05);s('src/chair2.png',63.38,zoom=[1.08,1.0],px=.5,py=.2);
s('nasa/PIA25691_orig.jpg',64.85,zoom=[1.0,1.14],px=.45);s('pho/19667586.jpg',65.95,zoom=[1.1,1.75],px=.5,py=.44);s('dead.mp4',66.82)
s('deeper.mp4',68.85);s(V('cookies'),70.75,i=2,speed=5.6,px=.55);s('signal.mp4',73.08);s('abyss.mp4',74.48)
s('melt.mp4',75.86);s(V('gold'),77.2,i=.9);s(V('steel'),78.68,i=1.6,px=.42)
s('fog.mp4',80.88);s('sea.mp4',82.04);s('whole.mp4',83.6);s('nosurf.mp4',85.45);s('splash.mp4',87.2)
s('evening.mp4',89.3);s('dusk.mp4',91.84);END=S[-1]['to'];END0=END+Q
T=lambda a,b,l,at=285,s=72,c='white',x=540,**k:{'type':'tag','from':z(a),'to':z(b),'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
H=lambda a,b,l1,l2,c='yellow',**k:{'type':'stat','from':z(a),'to':z(b),'l1':l1,'l2':l2,'color':c,**k}
hud=[{'type':'hook','from':0,'to':1.75,'l1':'FULL OF HELIUM.','l2':'IT FALLS.','color':'yellow','s1':168,'s2':168,'y':326},T(0,1.75,'IMPOSSIBLE #15',at=545,s=50),
 H(6.9,8.55,'47 KM PER SECOND','106,000 mph'),T(8.75,10.84,'LONDON',at=312,s=72,x=600),T(9.2,10.84,'PARIS',at=1190,s=72,x=500),T(9.7,10.84,'344 km',c='yellow',s=110,at=700,x=790),
 T(13.0,14.46,'REAL NASA HEAT SHIELD TEST',s=60),H(15.9,16.95,'GAS ON ARRIVAL','16,000 °C'),H(17.85,19.14,'SURFACE OF THE SUN','5,500 °C'),
 H(20.3,21.58,'HEAT SHIELD','152 TO 70 kg',s2=170),H(21.85,23.06,"228 × EARTH'S GRAVITY",'YOU: 80 kg',s2=170),H(23.9,25.38,'FEEL LIKE','18 TONNES',s2=170),
 T(21.72,23.06,'REAL CENTRIFUGE TEST',s=60,at=590),T(25.6,27.06,'THE REAL GALILEO PROBE',s=66,at=250),T(27.3,28.78,'IT FELL IN HERE',s=84,c='yellow',at=300),
 T(28.95,30.28,'REAL VIEW: COMING HOME TO EARTH',s=58,at=285),
 T(11.05,12.76,'REAL PARACHUTE TEST',s=66,at=285),T(33.75,35.95,'= 68 °F',s=110,c='yellow',at=310),
 T(42.8,43.68,'86 % HYDROGEN',s=100,c='yellow',at=300),H(44.0,45.46,'HELIUM','1.7 × AS HEAVY'),
 T(49.4,52.4,'OXYGEN: NONE',s=100,c='yellow',at=300),T(52.8,55.0,'REAL RESEARCH REACTOR',s=66,at=290),
 H(71.0,73.04,'LAST SIGNAL AFTER','58 MINUTES'),
 T(74.52,78.64,'OUR ESTIMATES',s=54,at=270),T(81.0,82.02,'LIQUID HYDROGEN',s=92,at=300),T(84.1,85.39,'NO SURFACE',s=110,c='yellow',at=300),
 T(90.5,END0,'TOMORROW: NUKING A HURRICANE',s=62,at=300,hold=True)]
def g(a,b,keys,l='{0:,.0f} km DOWN   {1:,.0f} °C',**k):hud.append({'type':'gauge','from':z(a),'to':z(b),'keys':[[z(q[0])]+q[1:] for q in keys],'l1':l,'step':[1,5],'at':190,'s1':64,'scrim':0,'color':'white',**k})
# the gauge only stands there while it counts
g(30.42,36.05,[[30.42,0,-140],[31.0,0,-140],[33.5,80,20]])
g(66.0,70.72,[[66.2,80,20],[69.6,150,150]])
g(73.12,78.72,[[73.2,150,150],[74.9,200,255],[76.9,640,1060],[78.1,850,1430]])
CUT={'You arrive at forty-seven kilometres a second.':[('You arrive at',5.93,6.66),('47 kilometres a second.',6.85,8.49)],
 'In nineteen ninety-five, a NASA probe survived that.':[('In 1995,',25.51,26.66),('a NASA probe survived that.',27.12,28.71)],
 "until it's twenty degrees, like in your living room.":[("until it's twenty degrees,",33.07,34.55),('like in your living room.',34.84,35.88)],
 "A hundred and fifty kilometres down, it's as hot as an oven.":[('150 kilometres down,',66.90,68.83),("it's as hot as an oven.",69.33,70.63)],
 'No parachute survives that. So first, a heat shield.':[('No parachute survives that.',10.97,12.40),('So first, a heat shield.',12.83,14.34)],
 'The nicest place on Jupiter. It just has no floor.':[('The nicest place on Jupiter.',36.18,37.73),('It just has no floor.',38.15,39.41)],
 'First the balloon melts. Then your wedding ring. Then the reactor.':[('First the balloon melts.',74.58,75.85),('Then your wedding ring.',76.14,77.0),('Then the reactor.',77.42,78.48)],
 'But you came to land. So you switch the reactor off.':[('But you came to land.',63.49,64.47),('So you switch the reactor off.',64.90,66.50)],
 "And the sky gets thicker and thicker, until it's an ocean.":[('And the sky gets thicker and thicker,',78.78,80.53),("until it's an ocean.",80.89,81.94)],
 'The biggest in the solar system, and it has no surface.':[('The biggest in the solar system,',82.14,83.71),('and it has no surface.',84.06,85.33)]}
o=[]
for x in json.load(open('seg_raw.json')):
    if 56.5<x['start']<63:continue
    o+=[dict(text=t,start=a,end=b) for t,a,b in CUT[x['text']]] if x['text'] in CUT else [x]
o=[dict(text=x['text'],start=round(z(x['start']),3),end=round(z(x['end']),3)) for x in o]
json.dump(o,open('seg.json','w'),indent=1)
E=dict(format='chain',title='What If You Tried to Land on Jupiter?',highlight='falls falls. jupiter jupiter. forty-seven 47 seven shield hotter hot sun half truck 1995 twenty floor balloon helium heavy oxygen candle nuclear hundred land off oven silent ground melts ring reactor ocean surface splash lands'.split(),
 music=dict(file='../../.cache/music/12.mp3',start=round(245.6-END,2),db=-11.5),shots=S,hud=hud,sfx=[])
json.dump(E,open('edit.json','w'),indent=1)
D={'opener','away','approach','dive','nofloor','heavy','below','dusk','signal','nosurf','melt','evening','fog','sea','whole','splash'};ow=sum(x['to']-x['from'] for x in S if x['src'][:-4] in D-{'nofloor','melt'});ge=sum(x['to']-x['from'] for x in S if 'chair' in x['src'] or x['src'] in('nofloor.mp4','melt.mp4'))
print(END,len(S),'shots; composed',round(100*ow/END,1),'% generated',round(100*ge/END,1),'% real',round(100*(END-ow-ge)/END,1),'%; longest',max(round(x['to']-x['from'],2) for x in S))

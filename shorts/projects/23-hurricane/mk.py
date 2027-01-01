"""edit.json of Short 23 'What If We Nuked a Hurricane?'.  to = second of the cut; own scenes come from scenes.py"""
import json
import bisect
# all seconds below are those of the first recording; m() moves them to the second one (two lines spoken again, s/voice2.py)
K=[(0,0),(13.45,13.45),(16.04,16.29),(20.035,20.285),(21.45,21.18),(23.971,23.664),(83.37,83.063),(85.307,85.0)]
def m(t):
    i=min(len(K)-2,max(0,bisect.bisect([a for a,_ in K],t)-1));(a,b),(c,d)=K[i],K[i+1];return b+(t-a)*(d-b)/(c-a)
S=[]
def s(src,to,**k):
    a=S[-1]['to'] if S else 0.0;to=m(to);S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':int(round(to*24)/24*1e4+1e-6)/1e4},sound_db=None,**k))
V=lambda n:'src/'+n+'.mp4'
s('opener.mp4',1.85);s('wm/inside2.mp4',3.4,i=.3,speed=1.5,px=.535,py=.0,zoom=[1.25,1.29]);s('src/maysak.jpg',4.65,zoom=[1.0,1.18],px=.45,py=.25);s('wm/bombs.jpg',5.5,px=.10,py=.9,zoom=[1.3,1.42]);s('bomb.mp4',6.6)
s('wm/ivy.mp4',7.85,i=.2,speed=2.6,px=.50);s('wm/ivy2.mp4',9.95,i=.28,px=.48);s('scale.mp4',12.05)
s('wm/kiko.mp4',13.45,i=.3,zoom=[1.16,1.2],px=.4,py=.95);s(V('boil'),16.15,i=.2,speed=2.4,px=.50,py=.0,zoom=[1.3,1.4])
s('wm/bombs.jpg',17.8,px=[.02,.97],zoom=1.02);s('many.mp4',19.95);s('wm/t1.mp4',21.35,i=.2,speed=3,px=.10);s('wm/t2.mp4',22.7,px=.40);s('wm/t3.mp4',24.05,i=.1,px=.46)
s(V('palm'),26.45,i=.3,px=.20,zoom=[1.0,1.06]);s('inflow.mp4',31.2);s('house.mp4',34.2)
s(V('spiral'),35.55,i=1,speed=2,px=.17,zoom=[1.0,1.06]);s('fallout.mp4',37.85);s('bomb.mp4',39.3,i=.0,reverse=True,speed=1.3)
s('wm/dc6.jpg',41.1,zoom=1.03,px=[.0,.09]);s('wm/dc6.jpg',43.2,zoom=1.03,px=[.78,.70]);s('wm/debbie.jpg',44.7,zoom=[1.0,1.05])
s('wm/debbie.jpg',47.85,zoom=[1.28,1.42],px=.47,py=.28);s(V('issA'),50.75,i=8.4,speed=1.8,px=.43,py=.35,zoom=[1.25,1.32])
s(V('sunsea'),53.6,i=.5,px=.5,zoom=[1.0,1.06]);s('sheen.mp4',57.1)
s(V('lab'),58.62,i=3.2,px=.86);s(V('wave'),60.3,i=.8,px=.35)
s('cool.mp4',62.4);s('src/lakes.jpg',65.95,zoom=[1.0,1.15],px=.47)
s(V('sim'),67.85,i=2.4,px=.70,py=.10,zoom=[1.9,2.0]);s(V('sim'),69.9,i=4.35,px=.78,py=.27,zoom=[2.3,2.5])
s(V('iss2'),71.3,i=.3,speed=2,px=.40,zoom=[1.0,1.05]);s(V('grey'),72.45,i=.5,px=.3);s(V('dust'),73.35,i=.5,px=.55);s('src/paul.jpg',74.5,zoom=[1.0,1.1],px=.45,py=.4)
s(V('topsea'),76.25,i=.3,px=.75);s('src/florida.jpg',78.2,zoom=[1.1,1.3],px=.36,py=.35)
s('wm/sign.jpg',81.6,zoom=[1.0,1.12],px=.14);s('ending.mp4',85.307);END=S[-1]['to']
T=lambda a,b,l,at=300,s=72,c='white',x=540,**k:{'type':'tag','from':round(m(a),3),'to':round(m(b),3),'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
hud=[{'type':'hook','from':0,'to':1.85,'l1':'THE BOMB','l2':'GOES HERE','color':'yellow','s1':168,'s2':168,'y':690,'scrim':0},T(0,1.85,'IMPOSSIBLE #16',at=285,s=54),
 T(2.0,3.36,'REAL: INSIDE THE EYE',s=72),T(3.5,4.6,'REAL: SEEN FROM SPACE',s=72),T(6.7,9.9,'REAL TEST, 1952: 10 MEGATONS',s=66),
 T(13.6,16.1,'10 MEGATONS OF HEAT, EVERY 20 MINUTES',s=60,c='yellow'),T(18.1,19.9,'72 A DAY',s=130,c='yellow',at=330),T(20.1,24.0,'ALL TESTS EVER: ABOUT 530 MEGATONS',s=64,c='yellow'),
 T(29.3,31.15,'500,000,000+ TONNES',s=100,c='yellow',at=310),T(31.35,34.15,'REAL TEST, 1953',s=66),T(35.85,37.8,'FALLOUT',s=110,c='yellow',at=320),
 T(39.5,43.1,'PROJECT STORMFURY',s=84),T(43.3,44.65,'SILVER IODIDE: ICE FOR THE CLOUDS',s=60),T(44.8,47.75,'HURRICANE DEBBIE, 18 AUGUST 1969',s=62),
 T(48.1,50.7,'NO AIRCRAFT NEAR IT',s=72),
 T(62.6,64.4,'21,000 km³ OF WATER',s=92,c='yellow'),T(64.55,65.9,'−2 °C = −3.6 °F',s=92,c='yellow'),T(66.1,69.85,'SIMULATION',s=72),
 T(71.55,72.42,'COLD WATER',s=100,c='yellow',at=320),T(72.5,73.32,'DRY AIR',s=100,c='yellow',at=320),T(73.4,74.47,'LAND',s=100,c='yellow',at=320),
 T(83.757,85.307,'TOMORROW: A HOLE THROUGH THE EARTH',s=62,at=300,hold=True)]
def g(a,b,keys,l='WIND {0:,.0f} km/h = {1:,.0f} mph',**k):hud.append({'type':'gauge','from':round(m(a),3),'to':round(m(b),3),'keys':[[round(m(t),3),v,v/1.609344] for t,v in keys],'l1':l,'step':[2,5] if 'mph' in l else [1,1],'at':190,'s1':62,'scrim':0,'color':'white',**k})
g(3.5,43.2,[[3.5,260],[43.2,260]])
g(43.2,47.85,[[43.2,182],[45.0,182],[46.4,126],[47.85,126]])
g(47.85,70.0,[[47.85,260],[48.2,260],[49.2,200],[49.5,200],[50.6,260],[66.9,260],[69.3,221],[70.0,221]])
g(70.0,74.5,[[70.0,221],[74.4,90],[74.5,90]]);g(74.5,76.3,[[74.5,260],[76.3,260]])
_SP={'You are standing in a hurricane, and the sky is blue.':('You are standing in a hurricane,',1.47,1.87,'and the sky is blue.'),
 'This is the eye. So this is where you put the bomb.':('This is the eye.',4.42,4.78,'So this is where you put the bomb.'),
 'The fireball is six kilometres wide. The eye is about forty.':('The fireball is six kilometres wide.',9.93,10.48,'The eye is about forty.'),
 'And the hurricane? It gives off the heat of your bomb every twenty minutes.':('And the hurricane?',13.0,13.48,'It gives off the heat of your bomb every 20 minutes.'),
 'So you bring more bombs. Seventy-two a day, just to keep up.':('So you bring more bombs.',17.6,18.05,'72 a day, just to keep up.'),
 "After one day, that's more than all nuclear tests in history.":('After one day,',21.35,21.68,"that's more than all nuclear tests in history."),
 'Forget the heat, then. Go for the wind.':('Forget the heat, then.',25.22,25.43,'Go for the wind.'),
 'It blows because air is missing in the middle, more than half a billion tonnes of it.':('It blows because air is missing in the middle,',28.81,29.29,'more than half a billion tonnes of it.'),
 "A bomb pushes air away. It doesn't bring any.":('A bomb pushes air away.',32.8,33.23,"It doesn't bring any."),
 "The storm goes on. Only now, it's radioactive.":('The storm goes on.',35.31,35.79,"Only now, it's radioactive."),
 'In nineteen sixty-nine, American planes sprinkled a hurricane with silver iodide,':('In 1969,',40.61,41.16,'American planes sprinkled a hurricane with silver iodide,'),
 'So you take away its fuel, warm sea water.':('So you take away its fuel,',52.26,52.46,'warm sea water.'),
 "You cover the sea with a thin film, so it can't evaporate.":('You cover the sea with a thin film,',55.47,55.85,"so it can't evaporate."),
 'So you cool the sea: almost as much water as in the Great Lakes, two degrees colder.':('So you cool the sea:',61.48,62.06,'almost as much water as in the Great Lakes, two degrees colder.'),
 'In the computer, that makes the hurricane fifteen per cent weaker.':('In the computer,',66.8,67.17,'that makes the hurricane fifteen per cent weaker.'),
 'Hurricanes do die. Over cold water, in dry air, or over land.':('Hurricanes do die.',71.09,71.61,'Over cold water, in dry air, or over land.'),
 "So the best plan is still this one. Don't stand there.":('So the best plan is still this one.',80.04,80.42,"Don't stand there.")}
SP={k:(a,round(m(p),3),round(m(q),3),b) for k,(a,p,q,b) in _SP.items()}
o=[]
for x in json.load(open('seg_raw.json')):
    if x['text'] in SP:a,p,q,b=SP[x['text']];o+=[dict(text=a,start=x['start'],end=p),dict(text=b,start=q,end=x['end'])]
    else:o.append(x)
json.dump(o,open('seg.json','w'),indent=1)
E=dict(format='chain',title='What If We Nuked a Hurricane?',highlight='blue eye bomb megatons six forty 20 72 day history wind missing billion radioactive 1969 silver iodide thirty own fuel film evaporate breeze lakes colder fifteen cold dry land live there'.split(),
 music=dict(file='../../.cache/music/13.mp3',start=round(169.5-END,2),db=-12.0),cap_y={'So the best plan is':1430,'still this one.':1430,"Don't stand there.":1430},shots=S,hud=hud,sfx=[])
json.dump(E,open('edit.json','w'),indent=1)
DR={'bomb','scale','many','inflow','fallout','cool'};d=sum(x['to']-x['from'] for x in S if x['src'][:-4] in DR);ge=sum(x['to']-x['from'] for x in S if x['src'] in('opener.mp4','ending.mp4'))
print(END,len(S),'shots; drawn',round(100*d/END,1),'% generated',round(100*ge/END,1),'% real',round(100*(END-d-ge)/END,1),'%; longest',max(round(x['to']-x['from'],2) for x in S))

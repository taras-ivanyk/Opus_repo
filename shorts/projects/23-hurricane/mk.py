"""edit.json of Short 23 'What If We Nuked a Hurricane?'.  to = second of the cut; own scenes come from scenes.py"""
import json
S=[]
def s(src,to,**k):
    a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':int(round(to*24)/24*1e4+1e-6)/1e4},sound_db=None,**k))
V=lambda n:'src/'+n+'.mp4'
s('opener.mp4',1.85);s('wm/inside.mp4',3.4,i=.5,speed=3,px=.33,zoom=[1.02,1.08]);s('src/maysak.jpg',4.65,zoom=[1.0,1.18],px=.45,py=.25);s('bomb.mp4',6.6)
s('wm/ivy.mp4',7.85,i=.2,speed=2.6,px=.50);s('wm/ivy2.mp4',9.95,i=.28,px=.48);s('scale.mp4',12.05)
s('wm/kiko.mp4',13.45,i=.3,zoom=[1.16,1.2],px=.4,py=.95);s(V('boil'),16.15,i=.2,speed=2.4,px=.50,py=.0,zoom=[1.3,1.4])
s('wm/bombs.jpg',17.8,px=[.02,.97],zoom=1.02);s('many.mp4',19.95);s('wm/t1.mp4',21.35,i=.2,speed=3,px=.10);s('wm/t2.mp4',22.7,px=.40);s('wm/t3.mp4',24.05,i=.1,px=.46)
s(V('palm'),26.45,i=.3,px=.20,zoom=[1.0,1.06]);s('cut.mp4',29.15);s(V('gauge'),31.2,i=1,px=.44,zoom=[1.05,1.15]);s('wm/blast.mp4',34.2,px=.85,zoom=[1.06,1.1])
s(V('spiral'),35.55,i=1,speed=2,px=.17,zoom=[1.0,1.06]);s('fallout.mp4',37.85);s('bomb.mp4',39.3,i=.0,reverse=True,speed=1.3)
s('wm/dc6.jpg',41.8,zoom=1.03,px=[.04,.74]);s('wm/engine.mp4',44.7,i=.6,speed=1.5,px=.28)
s('wm/debbie.jpg',46.75,zoom=[1.0,1.1]);s(V('plane'),47.85,i=.1,py=.5);s(V('issA'),50.75,i=8.4,speed=1.8,px=.43,py=.35,zoom=[1.25,1.32])
s(V('sunsea'),52.3,i=.5,px=.5);s(V('calm'),53.6,i=.5,px=.5);s('cover.mp4',55.7);s(V('film'),57.1,i=.3,px=.5)
s(V('lab'),58.62,i=3.2,px=.86);s(V('wave'),60.3,i=.8,px=.35)
s('cool.mp4',62.4);s('src/lakes.jpg',64.45,zoom=[1.0,1.08],px=.47);s(V('pipe'),65.95,i=.4,px=.93)
s(V('sim'),67.85,i=2.4,px=.70,py=.10,zoom=[1.9,2.0]);s(V('sim'),69.9,i=4.35,px=.78,py=.27,zoom=[2.3,2.5])
s(V('iss2'),71.3,i=.3,speed=2,px=.40,zoom=[1.0,1.05]);s(V('grey'),72.45,i=.5,px=.3);s(V('dust'),73.35,i=.5,px=.55);s('nasa/GSFC_20171208_Archive_e001043_orig.jpg',74.5,zoom=[1.25,1.45],px=.10,py=.18)
s(V('empty'),76.25,i=2.6,px=.3);s('src/florida.jpg',78.2,zoom=[1.1,1.3],px=.36,py=.35)
s('wm/sign.jpg',80.1,zoom=[1.0,1.08],px=.14);s(V('road'),81.6,i=.5,px=.5);s('ending.mp4',84.85);END=S[-1]['to']
T=lambda a,b,l,at=300,s=72,c='white',x=540,**k:{'type':'tag','from':a,'to':b,'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
hud=[{'type':'hook','from':0,'to':1.85,'l1':'THE BOMB','l2':'GOES HERE','color':'yellow','s1':168,'s2':168,'y':690,'scrim':0},T(0,1.85,'IMPOSSIBLE #16',at=285,s=54),
 T(2.0,3.36,'REAL: INSIDE THE EYE',s=72),T(3.5,4.6,'REAL: SEEN FROM SPACE',s=72),T(6.7,9.9,'REAL TEST, 1952: 10 MEGATONS',s=66),
 T(13.6,16.1,'10 MEGATONS OF HEAT, EVERY 20 MINUTES',s=60,c='yellow'),T(18.1,19.9,'72 A DAY',s=130,c='yellow',at=330),T(20.1,24.0,'ALL TESTS EVER: 530 MEGATONS',s=70,c='yellow'),
 T(28.95,31.15,'MISSING AIR: 500,000,000+ TONNES',s=66,c='yellow'),T(26.7,28.9,'MISSING AIR',s=96,c='yellow',at=450),T(31.35,34.15,'REAL TEST',s=62),T(35.85,37.8,'FALLOUT',s=110,c='yellow',at=320),
 T(39.5,41.75,'PROJECT STORMFURY',s=84),T(43.3,44.65,'SILVER IODIDE: ICE FOR THE CLOUDS',s=60),T(44.8,46.7,'HURRICANE DEBBIE, 18 AUGUST 1969',s=62),
 T(46.8,47.8,'MODERN AIRCRAFT',s=58),T(41.9,43.2,'HURRICANE HUNTERS TODAY',s=62),T(48.1,50.7,'NO AIRCRAFT NEAR IT',s=72),
 T(62.6,64.4,'21,000 km³ OF WATER',s=92,c='yellow'),T(64.55,65.9,'−2 °C = −3.6 °F',s=92,c='yellow'),T(66.1,69.85,'SIMULATION',s=72),
 T(71.55,72.42,'COLD WATER',s=100,c='yellow',at=320),T(72.5,73.32,'DRY AIR',s=100,c='yellow',at=320),T(73.4,74.47,'LAND',s=100,c='yellow',at=320),
 T(82.9,END,'TOMORROW: A HOLE THROUGH THE EARTH',s=62,at=300,hold=True)]
def g(a,b,keys,l='WIND {0:,.0f} km/h = {1:,.0f} mph',**k):hud.append({'type':'gauge','from':a,'to':b,'keys':[[t,v,v/1.609344] for t,v in keys],'l1':l,'step':[2,5] if 'mph' in l else [1,1],'at':190,'s1':62,'scrim':0,'color':'white',**k})
g(3.5,44.7,[[3.5,260],[5.75,260],[5.9,238],[6.35,260],[17.9,260],[18.1,246],[18.3,260],[18.6,244],[18.9,260],[19.2,242],[19.9,260],[44.7,260]])
g(44.7,47.85,[[44.7,182],[45.0,182],[46.4,126],[47.85,126]])
g(47.85,70.0,[[47.85,260],[48.2,260],[49.2,200],[49.5,200],[50.6,260],[57.4,260],[58.1,250],[58.9,260],[66.9,260],[69.3,221],[70.0,221]])
g(70.0,74.5,[[70.0,221],[74.4,90],[74.5,90]]);g(74.5,76.3,[[74.5,260],[76.3,260]])
SP={'You are standing in a hurricane, and the sky is blue.':('You are standing in a hurricane,',1.47,1.87,'and the sky is blue.'),
 'This is the eye. So this is where you put the bomb.':('This is the eye.',4.42,4.78,'So this is where you put the bomb.'),
 'The fireball is six kilometres wide. The eye is about forty.':('The fireball is six kilometres wide.',9.93,10.48,'The eye is about forty.'),
 'And the hurricane? It gives off that much heat every twenty minutes.':('And the hurricane?',12.95,13.48,'It gives off that much heat every 20 minutes.'),
 'So you bring more bombs. Seventy-two a day, just to keep up.':('So you bring more bombs.',17.6,18.05,'72 a day, just to keep up.'),
 "After eighteen hours, that's more than all nuclear tests in history.":('After eighteen hours,',21.22,21.68,"that's more than all nuclear tests in history."),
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
o=[]
for x in json.load(open('seg_raw.json')):
    if x['text'] in SP:a,p,q,b=SP[x['text']];o+=[dict(text=a,start=x['start'],end=p),dict(text=b,start=q,end=x['end'])]
    else:o.append(x)
json.dump(o,open('seg.json','w'),indent=1)
E=dict(format='chain',title='What If We Nuked a Hurricane?',highlight='blue eye bomb megatons six forty 20 72 eighteen history wind missing billion radioactive 1969 silver iodide thirty own fuel film evaporate breeze lakes colder fifteen cold dry land live there'.split(),
 music=dict(file='../../.cache/music/13.mp3',start=round(169.5-END,2),db=-13.0),cap_y={'So the best plan is':1430,'still this one.':1430},shots=S,hud=hud,sfx=[])
json.dump(E,open('edit.json','w'),indent=1)
DR={'bomb','scale','many','cut','fallout','cool','cover'};d=sum(x['to']-x['from'] for x in S if x['src'][:-4] in DR);ge=sum(x['to']-x['from'] for x in S if x['src'] in('opener.mp4','ending.mp4'))
print(END,len(S),'shots; drawn',round(100*d/END,1),'% generated',round(100*ge/END,1),'% real',round(100*(END-d-ge)/END,1),'%; longest',max(round(x['to']-x['from'],2) for x in S))

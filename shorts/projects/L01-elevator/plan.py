import json
S=json.load(open('shots_merged.json'))
st=lambda w,l1,l2,f=2.6,c='yellow',**k:dict(type='stat',when=w,l1=l1,l2=l2,color=c,**{'for':f},**k)
tg=lambda w,l,x,y,f=2.6,s=60,c='yellow',**k:dict(type='tag',when=w,l1=l,x=x,at=y,s1=s,color=c,**{'for':f},**k)
H=[tg('1+0.3','SPACE SHUTTLE COLUMBIA, FEBRUARY 1996',960,950,3.2,58,'white'),
st('2+2.2','LENGTH OF THE CABLE','19.7 km',2.6),
st('6+1.5','A SPACE ELEVATOR NEEDS','100,000 km',2.2),
tg('11+0.2','KONSTANTIN TSIOLKOVSKY, 1895',960,950,3.4,58,'white'),
tg('13+0.6','LENINGRAD, 1960',960,950,3,58,'white'),
tg('17+3.4','36,000 km',820,470,5.4,110),tg('17+3.4','TRUE SCALE',820,660,5.4,54,'white'),
tg('19+2.4','ONE CABLE DOWN',680,450,3.6,64),tg('19+4.6','ONE CABLE OUT',1560,450,1.8,64,'blue'),
tg('20+3.2','WANTS TO FALL',680,450,2.6,64,'red'),tg('20+4.4','WANTS TO FLY OFF',1560,450,1.4,64,'blue'),
st('26+0.4','STEEL WIRE SNAPS AT','60 km',2.2,'red'),st('27+0.2','WE NEED','36,000 km',1.4),
st('30+1.2','TO HOLD THIS MUCH','1 kg',2.4),
st('31+0.9','STEEL CABLE: HEAVIER THAN','THE SUN',1.4,'red'),st('32+1.5','STEEL CABLE FOR 1 kg','100,000 SUNS',2.8,'red'),
st('34+0.9','KEVLAR CABLE FOR 1 kg','13,000,000 tonnes',2.6,'red'),st('36+0.9','ZYLON CABLE FOR 1 kg','18,000 tonnes',2.6,'orange'),
st('38+2.6','NANOTUBE CABLE FOR 1 kg','8 kg',2.2,'green'),tg('38+2.6','ONLY IN THEORY',960,520,2.2,56,'white'),
st('43+4.2','EDWARDS, 2000: A RIBBON','100,000 km',2.2),
st('47+0.2','NASA TETHER CONTEST','NO WINNER',2.6,'red'),
st('50+0.9','ONE WRONG ATOM','HALF THE STRENGTH',2.1,'red',s2=165),
st('51+1.6','LONGEST NANOTUBES','65 cm',2.4,'red'),
tg('56+0.4','2009',960,950,2.4,90,'white'),st('58+2.8','PRIZE','$900,000',2.4,'green'),
st('62+1.6','ONE WAY','7.5 DAYS',2.8),
st('66+2.6','YOUR WEIGHT AT 400 km','88 %',2.4),
tg('69+1.2','23,500 km',955,420,4.4,90),tg('69+2.8','LET GO HERE AND YOU STAY IN ORBIT',1250,680,2.8,56,'white'),
tg('71+0.6','400 km: THE SPACE STATION',1330,300,3.8,60),tg('71+0.6','TRUE SCALE',1330,390,3.8,50,'white'),
tg('79+0.9','FLIES AWAY',1250,450,2.6,70,'blue'),
st('80+5.7','ONE METRE OF THE RIBBON','8 grams',1.7),
st('84+3.6','START OF CONSTRUCTION','NOT YET',1.3,'red'),
st('89+0.7','GRAVITY ON THE MOON','1/6',2.2,'green'),
]
F=[dict(name='snap',when='3+0.45',len=.4,db=-8),dict(name='boom',when='3+0.45',len=1,db=-10),dict(name='snap',when='26+0.75',len=.4,db=-7),dict(name='boom',when='32+1.5',len=1.1,db=-10),dict(name='whoosh',when='17+0.2',len=1.6,db=-16),dict(name='snap',when='50',len=.4,db=-10),dict(name='wind',when='8+2.6',len=3.4,db=-18),dict(name='surf',when='74',len=5,db=-16),dict(name='whoosh',when='68+0.6',len=1.6,db=-13),dict(name='snap',when='79+0.7',len=.4,db=-8),dict(name='surf',when='80',len=2.6,db=-15)]
M=[dict(file='../../.cache/music/07.mp3',when='1',db=-19),dict(file='../../.cache/music/04.mp3',when='23',db=-19),dict(file='../../.cache/music/08.mp3',when='53',db=-19),dict(file='../../.cache/music/02.mp3',when='81',db=-18)]
C=[('1','The cable that snapped'),('10','An elevator with no building'),('23','What one kilogram costs'),('39','One atom'),('53','The climb'),('70','Everything in the way'),('81','Where it would work')]
json.dump(dict(music=M,chapters=[dict(at=a,title=t) for a,t in C],shots=S,hud=H,sfx=F),open('plan.json','w'),indent=1)

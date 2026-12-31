import json
S=json.load(open('shots_merged.json'))
st=lambda w,l1,l2,f=2.6,c='yellow',**k:dict(type='stat',when=w,l1=l1,l2=l2,color=c,**{'for':f},**k)
tg=lambda w,l,x,y,f=2.6,s=60,c='yellow',**k:dict(type='tag',when=w,l1=l,x=x,at=y,s1=s,color=c,**{'for':f},**k)
H=[tg('1+0.4','SPACE SHUTTLE COLUMBIA, FEBRUARY 1996',960,960,2.,72,'white'),
st('2+2.6','CABLE LET OUT','19.7 km',2.1),
st('6+1.9','SPACE ELEVATOR CABLE','100,000 km',2.),
tg('11+3.4','KONSTANTIN TSIOLKOVSKY, 1895',960,960,2.2,72,'white'),
tg('13+2.6','LENINGRAD, NOW ST PETERSBURG',960,960,1.6,72,'white'),
st('16+1.1','SPACE STATION, ONE LAP','90 MINUTES',2.6),
tg('17+0.6','35,786 km',820,450,3.8,110),tg('17+0.6','TRUE SCALE',820,660,3.8,62,'white'),
tg('18+1.5','THE DISH NEVER HAS TO MOVE',960,960,1.8,72,'white'),
tg('19+0.5','DOWN: 36,000 km',820,450,5.8,80),tg('19+3.7','OUT: 64,000 km',1580,450,2.6,80,'blue'),
tg('20+0.6','WANTS TO FALL',820,450,1.4,80,'red'),tg('20+2.6','WANTS TO FLY OFF',960,960,1.5,80,'blue'),
st('26+1.8','STEEL WIRE SNAPS AT','65 km',2.6,'red'),st('27+0.3','WE NEED','36,000 km',1.5),
tg('28+2.5','THICKER TOWARDS THE SATELLITE',1240,420,4.3,80),tg('28+2.5','WIDTH EXAGGERATED',1240,720,4.3,56,'white'),
tg('30+1.','ONLY 1 kg',1500,540,3.2,120),
st('32+1.4','STEEL CABLE FOR 1 kg','100,000 SUNS',3.,'red'),
tg('34+0.9','KEVLAR CABLE FOR 1 kg',1500,760,2.8,62,'white'),tg('34+0.9','13,000,000 tonnes',1500,875,2.8,110,'red'),tg('36+1.','ZYLON CABLE FOR 1 kg',1480,220,2.6,66,'white'),tg('36+1.','18,000 tonnes',1480,340,2.6,130,'orange'),
tg('37+2.1','NO SAFETY MARGIN',1500,540,1.4,72,'red'),
st('38+3.7','IN THEORY ONLY','8 kg',1.5,'green'),
tg('40+1.2','20 TIMES AS STRONG',960,170,2.4,84,'green'),tg('40+4.3','1/6 OF THE WEIGHT',960,170,1.35,84,'green'),
tg('42+0.5','NASA CONCEPT ART, 2000',400,980,4.5,62,'white'),
tg('43+4.6',"EDWARDS' RIBBON",460,270,2.,72,'white'),tg('43+4.6','100,000 km',460,380,2.,130),
st('47+1.3','NASA TETHER CONTEST','NO WINNER',2.4,'red'),
st('50+1.7','ONE WRONG ATOM','60 % WEAKER',1.7,'red',s2=165),
st('51+2.6','LONGEST NANOTUBES','UP TO 65 cm',1.85,'red'),
tg('56+0.2','NOVEMBER 2009 (STOCK FOOTAGE)',960,960,3.2,72,'white'),tg('56+7.','900 METRES UP',960,950,2.2,84),
st('58+3.6','PRIZE','$900,000',2.,'green'),
st('62+1.5','ONE WAY','7.5 DAYS',3.),
st('63+0.6','AFTER 2 HOURS','400 km UP',2.),
st('66+2.6','YOUR WEIGHT AT 400 km','88 %',2.6),
tg('69+0.6','23,500 km',955,420,5.1,90),tg('69+3.5','LET GO ABOVE THIS AND YOU STAY IN ORBIT',1190,680,2.3,66,'white'),
tg('71+1.','400 km: THE SPACE STATION',1330,300,3.4,70,point=[640,360]),tg('71+1.','TRUE SCALE',1330,390,3.4,58,'white'),tg('72+0.9','THE CABLE',1330,540,1.5,80),
tg('78+0.2','THE VERSION ON SCREEN',960,170,3.,70,'white'),tg('78+3.6','ONLY IF IT BREAKS FAR OUT',960,170,2.25,70),
tg('79+2.2','FLIES AWAY',1250,450,1.7,70,'blue'),
tg('80+4.9','ONE METRE OF THE RIBBON',330,855,2.4,52,'white'),tg('80+4.9','UNDER 10 grams',330,940,2.4,78),
st('84+4.2','START OF CONSTRUCTION','NOT YET',1.6,'red'),
st('89+1.','GRAVITY ON THE MOON','1/6',2.4,'green',y=850,scrim=0),
]
F=[dict(name='snap',when='1+2.8',len=.4,db=-8),dict(name='boom',when='1+2.8',len=1,db=-10),dict(name='snap',when='26+1.8',len=.4,db=-7),dict(name='boom',when='32+1.5',len=1.1,db=-10),dict(name='whoosh',when='17+0.2',len=1.6,db=-16),dict(name='boom',when='50+1.7',len=1.,db=-13),dict(name='wind',when='8+2.6',len=3.4,db=-18),dict(name='surf',when='74',len=5,db=-16),dict(name='whoosh',when='68+3.8',len=1.4,db=-13),dict(name='snap',when='79+0.75',len=.4,db=-8),dict(name='surf',when='80',len=1.9,db=-15)]
M=[dict(file='../../.cache/music/07.mp3',when='1',db=-19),dict(file='../../.cache/music/04.mp3',when='23',db=-19),dict(file='../../.cache/music/08.mp3',when='53',db=-19),dict(file='../../.cache/music/02.mp3',when='81',db=-18)]
C=[('1','The cable that snapped'),('10','An elevator with no building'),('23','What one kilogram costs'),('39','One atom'),('53','The climb'),('70','Everything in the way'),('81','Where it would work')]
json.dump(dict(music=M,chapters=[dict(at=a,title=t) for a,t in C],shots=S,hud=H,sfx=F),open('plan.json','w'),indent=1)

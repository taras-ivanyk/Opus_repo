import json
S=json.load(open('shots_merged.json'))
st=lambda w,l1,l2,f=2.6,c='yellow',**k:dict(type='stat',when=w,l1=l1,l2=l2,color=c,**{'for':f},**k)
tg=lambda w,l,x,y,f=2.6,s=60,c='yellow',**k:dict(type='tag',when=w,l1=l,x=x,at=y,s1=s,color=c,**{'for':f},**k)
H=[tg('1+0.4','SPACE SHUTTLE COLUMBIA, FEBRUARY 1996',960,960,2.,72,'white'),
tg('3+0.7','THE BURNED END',1510,766,3.2,72,'red',point=[1165,766]),
tg('4+0.9','19.7 km OF CABLE, LOST',960,860,3.6,110),tg('4+0.9','REAL PHOTO, 1996',960,970,3.6,62,'white'),
st('6+1.9','SPACE ELEVATOR CABLE','100,000 km',2.),
tg('9+4.6','THE CABLE:',240,400,1.9,72,'white'),tg('9+4.6','HEAVIER',240,515,1.9,124,'red'),tg('9+5.5','THAN THIS',240,640,1.,104,'red'),
tg('11+3.4','KONSTANTIN TSIOLKOVSKY, 1895',960,960,2.2,72,'white'),
tg('13+1.4','YURI ARTSUTANOV, LENINGRAD, 1960',960,960,2.7,72,'white'),
tg('15+0.15','TWO SMALL SATELLITES, JUST RELEASED',960,960,1.9,72,'white'),
st('16+1.1','SPACE STATION, ONE LAP','90 MINUTES',2.6),
tg('17+0.6','35,786 km',820,450,3.8,110),tg('17+0.6','TRUE SCALE',820,660,3.8,62,'white'),
tg('18+1.5','THE DISH NEVER HAS TO MOVE',960,960,1.8,72,'white'),
tg('19+0.5','DOWN: 36,000 km',820,450,5.8,80),tg('19+3.7','OUT: 64,000 km',1580,450,2.6,80,'blue'),
tg('20+0.6','WANTS TO FALL',820,450,1.4,80,'red'),tg('20+2.6','WANTS TO FLY OFF',960,960,1.5,80,'blue'),
st('27+0.3','WE NEED','36,000 km',1.5),
tg('28+2.5','THICKER TOWARDS THE SATELLITE',1240,420,4.3,80),tg('28+2.5','WIDTH EXAGGERATED',1240,720,4.3,56,'white'),
tg('30+1.','SUGAR, 1 kg',1430,640,2.7,120),
st('32+1.4','BEST STEEL ON SALE, FOR 1 kg','100,000 SUNS',3.,'red'),
tg('34+0.9','KEVLAR CABLE FOR 1 kg',1500,720,3.7,62,'white'),tg('34+0.9','13,000,000 tonnes',1500,835,3.7,104,'red'),tg('34+2.5','= ABOUT 130 AIRCRAFT CARRIERS',1500,945,2.1,66),tg('36+1.','ZYLON CABLE FOR 1 kg',1480,220,2.6,66,'white'),tg('36+1.','18,000 tonnes',1480,340,2.6,130,'orange'),
tg('37+2.1','NO SAFETY MARGIN',1500,560,1.6,84,'red'),
tg('40+0.9','NANOTUBES: 20 TIMES STRONGER THAN THIS',960,170,3.2,84,'green'),tg('40+4.3','AT 1/6 OF ITS WEIGHT',960,170,1.35,84,'green'),
tg('42+0.5','NASA CONCEPT ART, 2000',400,980,4.5,62,'white'),
st('47+1.3','NASA TETHER CONTEST','NO WINNER',2.4,'red'),
st('51+2.6','LONGEST NANOTUBES','UP TO 65 cm',1.85,'red'),
tg('56+0.2','NOVEMBER 2009 (STOCK FOOTAGE)',520,960,3.2,72,'white'),tg('56+4.1','900 m OF CABLE',700,800,1.9,100),
st('58+3.6','PRIZE','$900,000',2.,'green'),
st('62+1.5','ONE WAY','7.5 DAYS',3.),
tg('63+0.4','OBAYASHI: THE BUILDERS OF THIS TOWER',960,960,4.2,72,'white'),
st('64+0.6','AFTER 2 HOURS','400 km UP',2.),
st('67+2.6','YOUR WEIGHT AT 400 km','88 %',2.6),
tg('70+0.6','23,500 km',955,420,5.1,90),tg('70+3.5','LET GO ABOVE THIS AND YOU STAY IN ORBIT',1190,680,2.3,66,'white'),
tg('72+0.8','400 km: THE SPACE STATION',1330,250,3.6,70,'white',point=[545,345]),tg('72+0.8','HEIGHTS TO SCALE',1330,335,3.6,56,'white'),tg('73+0.7','EVERY CROSSING IS A RISK',1330,480,1.8,80,'red'),
tg('74+3.1','NASA TEST: A TINY PIECE HITS METAL',960,960,2.3,72,'white'),
tg('79+0.2','IN THE MOVIES',960,170,3.,70,'white'),tg('79+3.6','ONLY IF IT BREAKS FAR OUT',960,170,2.25,70),
tg('80+2.2','FLIES AWAY',1250,450,1.7,70,'blue'),
tg('81+4.6','ONE METRE OF THE RIBBON: UNDER 10 grams',960,95,2.9,80),
st('87+1.','GRAVITY ON THE MOON','1/6',2.4,'green',y=850,scrim=0),
st('89+1.4','ZYLON, ON THE MOON','48 kg',3.,'green'),
tg('91+0.3','ABOUT 50 YEARS',960,400,4.6,150),tg('91+2.4','AFTER EVERYBODY QUITS LAUGHING',960,560,2.5,110,'white'),tg('91+2.4','ARTHUR C. CLARKE',960,700,2.5,60,'white'),
]
F=[dict(name='snap',when='1+2.8',len=.4,db=-8),dict(name='boom',when='1+2.8',len=1,db=-10),dict(name='snap',when='26+2.1',len=.4,db=-7),dict(name='boom',when='32+1.5',len=1.1,db=-10),dict(name='whoosh',when='17+0.2',len=1.6,db=-16),dict(name='boom',when='50+1.75',len=1.,db=-13),dict(name='wind',when='8+2.6',len=3.4,db=-18),dict(name='surf',when='75',len=8,db=-17),dict(name='whoosh',when='69+3.3',len=1.4,db=-13),dict(name='snap',when='80+0.75',len=.4,db=-8),dict(name='surf',when='81',len=1.9,db=-15)]
M=[dict(file='../../.cache/music/07.mp3',when='1',db=-19),dict(file='../../.cache/music/04.mp3',when='23',db=-19),dict(file='../../.cache/music/08.mp3',when='53',db=-19),dict(file='../../.cache/music/01.mp3',when='62+3.3',db=-9),dict(file='../../.cache/music/08.mp3',when='63+0.2',start=51,db=-19),dict(file='../../.cache/music/02.mp3',when='82',db=-18)]
C=[('1','The cable that snapped'),('10','An elevator with no building'),('23','What one kilogram costs'),('39','One atom'),('53','The climb'),('71','Everything in the way'),('82','Where it would work')]
json.dump(dict(tail=5.5,music=M,chapters=[dict(at=a,title=t) for a,t in C],shots=S,hud=H,sfx=F),open('plan.json','w'),indent=1)

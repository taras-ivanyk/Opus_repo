import json
S=json.load(open('shots_merged.json'))
st=lambda w,l1,l2,f=2.6,c='yellow',**k:dict(type='stat',when=w,l1=l1,l2=l2,color=c,**{'for':f},**k)
tg=lambda w,l,x,y,f=2.6,s=60,c='yellow',**k:dict(type='tag',when=w,l1=l,x=x,at=y,s1=s,color=c,**{'for':f},**k)
H=[tg('1','A SPACE ELEVATOR',470,330,3.9,120),
tg('2+2.45','THE CABLE:',236,395,2.55,72,'white'),tg('2+3.15','HEAVIER',236,505,1.85,108,'red'),tg('2+3.9','THAN THE SUN',236,604,1.1,72,'red'),
tg('3+0.4','SPACE SHUTTLE COLUMBIA, FEBRUARY 1996',960,960,2.,72,'white'),
tg('5+0.7','THE BURNED END',1510,766,3.2,72,'red',point=[1165,766]),
tg('6+0.9','19.7 km OF CABLE, LOST',960,860,3.6,110),tg('6+0.9','REAL PHOTO, 1996',960,970,3.6,62,'white'),
st('8+1.9','SPACE ELEVATOR CABLE','100,000 km',2.),
tg('9+3.9','NO ROCKET, NO FUEL',400,300,2.1,90),
tg('7+0.5','STRAIGHT DOWN: A PLATFORM IN THE OCEAN',960,150,3.4,66,'white'),tg('12+0.4','PLAN A: A TOWER',1330,250,2.2,90,'white'),
tg('13+3.4','KONSTANTIN TSIOLKOVSKY, 1895',620,420,2.1,72,'white'),
tg('15+1.4','YURI ARTSUTANOV, LENINGRAD, 1960',960,960,2.7,72,'white'),
tg('16+3.95','PLAN B:',330,205,1.8,90,'white'),tg('16+3.95','LOWER IT',330,330,1.8,120),tg('16+3.95','FROM SPACE',330,455,1.8,120),
tg('17+0.15','TWO SMALL SATELLITES, JUST RELEASED',960,960,1.9,72,'white'),
st('18+1.1','SPACE STATION, ONE LAP','90 MINUTES',2.6),
tg('19+1.4','35,786 km',820,450,3.0,110),tg('19+1.4','TRUE SCALE',820,660,3.0,62,'white'),
tg('20+1.5','THE DISH NEVER HAS TO MOVE',960,960,1.8,72,'white'),
tg('21+0.5','DOWN: 36,000 km',820,450,5.8,80),tg('21+3.7','OUT: 64,000 km',1580,450,2.6,80,'blue'),
tg('22+0.6','WANTS TO FALL',820,450,1.4,80,'red'),tg('22+2.6','WANTS TO FLY OFF',960,960,1.5,80,'blue'),
tg('23+1.1','THE LOWER END',560,300,2.25,84),tg('23+1.1','HANGS FREE',560,392,2.25,84,point=[1135,392]),
st('29+0.3','WE NEED','36,000 km',1.5),
tg('30+2.5','THICKER TOWARDS THE SATELLITE',1240,420,4.3,80),tg('30+2.5','WIDTH EXAGGERATED',1240,800,4.3,56,'white'),
tg('32+1.','SUGAR, 1 kg',480,700,2.6,120),
st('34+1.4','BEST STEEL ON SALE, FOR 1 kg','100,000 SUNS',3.,'red'),
tg('35+1.3','KEVLAR',330,540,3.,120),tg('37+0.2','ZYLON',1590,330,3.5,140),tg('37+0.6','ITS CORDS HOLD',1590,455,3.1,66,'white'),tg('37+0.6','THIS NASA BALLOON',1590,530,3.1,66,'white'),
tg('36+0.9','KEVLAR CABLE FOR 1 kg',450,640,3.7,62,'white'),tg('36+0.9','13,000,000 tonnes',450,750,3.7,104,'red'),tg('36+2.5','= ABOUT 130 OF THE',450,865,2.1,70),tg('36+2.5','LARGEST AIRCRAFT CARRIERS',450,945,2.1,70),tg('38+1.','ZYLON CABLE FOR 1 kg',1480,220,2.6,66,'white'),tg('38+1.','18,000 tonnes',1480,340,2.6,130,'orange'),
tg('39+0.9','STILL ONLY 1 kg',960,170,2.8,90,'white'),tg('39+2.1','NO SAFETY MARGIN',960,300,1.6,84,'red'),
tg('42+0.9','NANOTUBES: 20 TIMES STRONGER THAN STEEL WIRE',960,150,3.2,84,'green'),tg('42+4.3','AT 1/6 OF THE WEIGHT',960,150,1.35,84,'green'),
tg('43+0.4','REAL CARBON NANOTUBES',1100,925,4.6,80,'white'),tg('43+0.9','PULLED INTO A THREAD, ELECTRON MICROSCOPE',1100,1000,4.1,52,'white'),
tg('44+0.5','NASA CONCEPT ART, 2000',400,980,4.5,62,'white'),
st('53+2.6','LONGEST NANOTUBES','UP TO 65 cm',1.85,'red'),
tg('55+2.2','THE CABLE',330,215,2.6,90,'white',point=[676,215]),
tg('58+0.2','NOVEMBER 2009 (STOCK FOOTAGE)',520,960,3.2,72,'white'),tg('58+4.1','900 m OF CABLE',700,800,1.9,100),
tg('59+0.2','NASA LASER STATION',1180,905,3.1,72,'white'),tg('59+0.2','(NOT THE ONE OF 2009)',1180,985,3.1,56,'white'),
tg('60+0.3','OUR PICTURE OF THE ROBOT',480,300,2.7,72,'white'),
st('60+3.6','PRIZE','$900,000',2.,'green'),
tg('63+2.95','CABIN FOR 30 PEOPLE',540,250,3.4,100),tg('63+4.6','200 km/h',540,395,1.8,150),tg('63+2.95','FOR COMPARISON: A CABLE CAR',540,980,3.4,56,'white'),
tg('64+3.15','7.5 DAYS',1500,410,2.9,70,'white'),tg('64+3.15','ONE WAY',1500,535,2.9,180),
tg('65+0.4','OBAYASHI: THE BUILDERS OF THIS TOWER',960,960,4.2,72,'white'),
st('66+0.6','AFTER 2 HOURS','400 km UP',2.),
st('69+2.6','YOUR WEIGHT AT 400 km','88 %',2.6),
tg('72+0.6','23,500 km',955,420,5.1,90),tg('72+3.5','LET GO ABOVE THIS AND YOU STAY IN ORBIT',1190,680,2.3,66,'white'),
tg('73+0.5','THE CABLE',590,250,3.,90,'white',point=[944,250]),
tg('74+0.8','400 km: THE SPACE STATION',1330,250,3.6,70,'white',point=[545,345]),tg('74+0.8','HEIGHTS TO SCALE',1330,335,3.6,56,'white'),tg('75+0.7','EVERY CROSSING IS A RISK',1330,480,1.8,80,'red'),
tg('76+3.1','NASA TEST: A TINY PIECE HITS METAL',960,960,2.3,72,'white'),
tg('77+1.6','THE CABLE',1330,190,2.9,90,'white',point=[975,190]),tg('83+2.0','BURNS UP LIKE A METEOR',960,200,2.,80),
tg('80+0.1','THE REAL BREAK, 1996',1440,640,1.35,80,'white',point=[940,640]),
tg('81+0.2','IN THE MOVIES',960,170,3.,70,'white'),tg('81+3.6','ONLY IF IT BREAKS FAR OUT',960,170,2.25,70),
tg('82+2.2','FLIES AWAY',1250,450,1.7,70,'blue'),
tg('83+4.6','ONE METRE OF THE RIBBON: UNDER 10 grams',960,95,2.9,80),
st('89+1.','GRAVITY ON THE MOON','1/6',2.4,'green',y=850,scrim=0),
st('91+1.4','ZYLON, ON THE MOON','48 kg',3.,'green'),
tg('55+0.5','THE CABLE WAS ONLY PROBLEM 1',960,880,2.6,84,'white'),tg('86+1.38','ONE PLACE IS LIGHT ENOUGH',960,640,1.36,100),
tg('92+0.3','ARTHUR C. CLARKE, SCIENCE FICTION WRITER',960,960,3.6,72,'white'),
tg('93+0.3','ABOUT 50 YEARS',960,400,4.4,150),tg('93+2.4','AFTER EVERYBODY QUITS LAUGHING',960,560,2.3,110,'white'),tg('93+2.4','ARTHUR C. CLARKE',960,700,2.3,60,'white'),
]
F=[]                                                                       # no sound effects at all
from music import P as MP,END                                              # the pieces are laid and cut by music.py
DB={'12':-13.5,'11':-11.5,'20':-14,'01':-12.7,'15':-10}
SG=json.load(open('seg.json'))
def at(t):n=max([1]+[i+1 for i,x in enumerate(SG) if x['start']<=t]);return '1' if t==0 else f"{n}+{t-SG[n-1]['start']:.3f}"
M=[dict(file=f"mus/{m['n']}/{m['id']}.wav",when=at(m['a']),db=DB[m['id']],**({'ring':m['ring']} if 'ring' in m else {})) for m in MP]
C=[('1','The cable that snapped'),('12','An elevator with no building'),('25','What one kilogram costs'),('41','One atom'),('55','The climb'),('73','Everything in the way'),('84','Where it would work')]
json.dump(dict(tail=6.5,music=M,chapters=[dict(at=a,title=t) for a,t in C],shots=S,hud=H,sfx=F),open('plan.json','w'),indent=1)

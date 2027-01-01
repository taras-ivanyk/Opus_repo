"""edit.json of the Short 'You Can't Hang a Cable From Space'.  to = last frame, 24 a second"""
import json
S=[]
def s(src,to,**k):
    a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':int(to/24*1e4+1e-6)/1e4},sound_db=None,**k))         # rounded down: a caption that ends with the cut must not stand on the next picture for one frame
s('opener.mp4',49)                                                                                                            # the cable snaps in front of real NASA film of the Earth
s('src/sat.jpg',77,dolly=[.02,.16],pan=[[-26,10],[26,-10]],zoom=[1.16,1.22],px=.62,py=.5)                                          # Syncom IV, 1984, on its way to the stationary orbit
s('view.mp4',108)                                                                                                             # the Earth from 35,786 km, GOES-16
s('down.mp4',176)
s('src/concept.jpg',207,dolly=[0,.20],pan=[[-16,0],[16,0]],zoom=[1.02,1.12],px=.5,py=.5)                                                # NASA's painting of the space elevator, 2000, above the real Earth (concept.py)
s('src/coil.jpg',230,dolly=[0,.14],pan=[[-14,0],[14,0]],zoom=[1.02,1.12],px=.5,py=.62,grade=[{'name':'cold','k':.35}])                        # steel wire rope on a reel
s('wire.mp4',309)
s('free.mp4',345)                                                                                                             # the bare lower end of our cable in front of a real sky (taper.py)
s('src/coils.jpg',385,dolly=[0,.12],pan=[[-12,0],[12,0]],zoom=[1.24,1.34],px=.02,py=.72)                                              # coils of steel wire, the left part of the photo, without the worker
s('taper.mp4',425)                                                                                                            # the cable gets thicker upwards, in front of real NASA film of the Earth (taper.py)
s('src/lead.jpg',476,zoom=[1.72,2.26],px=[.536,.528],py=[.975,.871])                                                                  # a pencil that hangs like the cable, its lead is the lower end
s('src/thick.jpg',513,dolly=[0,.14],pan=[[16,0],[-16,0]],zoom=[1.05,1.16],px=.35,py=.5,grade=[{'name':'cold','k':.35}])
s('grow.mp4',562)
s('solar.mp4',632)
s('src/micro.mp4',667,i=.3,px=.30,py=.5,zoom=[1.0,1.06])
s('src/sem.jpg',727,dolly=[0,.10],zoom=[1.0,1.14],px=[.52,.40],py=.5)
s('dive.mp4',791)
s('src/sem.jpg',837,zoom=[2.0,2.0],px=[.117,.0],py=[.507,.573])                                                                   # along a loose bright thread of the same picture, down to its tip
s('man.mp4',908)
END=S[-1]['to']
T=lambda a,b,l,x=540,at=230,s=72,c='white',**k:{'type':'tag','from':a,'to':b,'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
H=lambda a,b,l1,l2,c='yellow',**k:{'type':'stat','from':a,'to':b,'l1':l1,'l2':l2,'color':c,**k}
hud=[{'type':'hook','from':0,'to':2.0,'l1':'NOTHING ON IT.','l2':'IT SNAPS ANYWAY.','color':'yellow','s1':168,'s2':168,'y':326},
 T(0,2.0,'IMPOSSIBLE #14',at=562,s=50),
 T(3.30,4.44,'THE REAL VIEW FROM UP THERE',s=78,c='yellow',at=220),
 T(7.42,8.60,'NASA CONCEPT, 2000',s=66,at=236,x=690),
 H(14.52,16.0,'65 km OF 2 mm WIRE','1.6 TONNES',s2=170),
 T(18.42,19.80,'2 mm',s=150,c='yellow',at=880,x=262,point=[478,1062]),
 T(24.95,26.30,'SOLAR SYSTEM, OUT TO NEPTUNE',s=66,at=640,point=[540,868]),
 T(26.37,27.75,'A NEW IMPOSSIBLE THING EVERY DAY',s=56,c='yellow',at=230,scrim=.3),
 T(28.95,30.25,'REAL NANOTUBES',s=84,at=236,scrim=.3),
 H(30.98,32.90,'NEEDED','36,000 km',y=1080),
 H(35.30,END,'LONGEST NANOTUBE SO FAR','65 cm',s2=200,hold=True,y=330)]
# ---- captions: one sentence as several entries, so that a number never loses its unit; times = pauses in voice.wav (gaps.py); digits instead of 'thirty-six thousand'
CUT={'Park a satellite thirty-six thousand kilometres up.':[('Park a satellite',2.23,3.20),('36,000 kilometres up.',3.26,5.05)],
 'But hang up sixty-five kilometres of the best steel, and it snaps.':[('But hang up',8.88,9.62),('sixty-five kilometres',9.64,10.62),('of the best steel,',10.64,11.39),('and it snaps.',11.78,12.60)],
 'But thicker is heavier, so the part above must be thicker still.':[('But thicker is heavier,',19.91,21.03),('so the part above must be thicker still.',21.38,23.27)],
 "By the top, it's wider than the solar system.":[('By the top,',23.52,24.08),("it's wider than the solar system.",24.35,26.09)],
 'On paper, one material could do it.':[('On paper,',26.54,27.16),('one material',27.34,28.05),('could do it.',28.07,28.67)],
 'one material could do it.':[('one material',27.34,28.05),('could do it.',28.07,28.67)],
 'We need thirty-six thousand kilometres.':[('We need',30.44,30.94),('36,000 kilometres.',30.98,32.76)]}
g=json.load(open('seg.json'));o=[]
for x in g:o+=[dict(text=t,start=a,end=b) for t,a,b in CUT[x['text']]] if x['text'] in CUT else [x]
json.dump(o,open('seg.json','w'),indent=1)
last=json.load(open('seg.json'))[-1]['end'];MUS=dict(file='../../.cache/music/15.mp3',start=round(258.9-last-.2,2),db=-10)
E=dict(title="You Can't Hang a Cable From Space",highlight="can't cable 36,000 sixty-five snaps nothing weight thicker pencil heavier wider solar system nanotubes longest arm".split(),music=MUS,shots=S,hud=hud,sfx=[])
E['cap_y']={'Lower a steel cable':1255,'to the ground.':1255}                                                  # the end of the cable and the Earth stay free
E['cap_off']=[[30.97,32.95]]                                                                 # the label says the number, the caption would say it twice
E['shake']=[{'at':.64,'k':20,'len':.7},{'at':12.11,'k':9,'len':.45}]
json.dump(E,open('edit.json','w'),indent=1)
D={'opener.mp4','free.mp4','taper.mp4','down.mp4','wire.mp4','grow.mp4','solar.mp4'};L=lambda q:sum(x['to']-x['from'] for x in S if (x['src'] in D if q else x['src']=='src/concept.jpg'));d,n=L(1),L(0)
print(END,'s;',len(S),'shots; own drawings',round(d,2),'s =',round(100*d/END,1),'%; painting',round(100*n/END,1),'%; real photos and film',round(100*(END-d-n)/END,1),'%; music',MUS)

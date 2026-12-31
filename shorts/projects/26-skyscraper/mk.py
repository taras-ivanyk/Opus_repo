import json
S=[]
def s(src,to,**k):
    a=S[-1]['to'] if S else 0.0;S.append(dict(src=src,**{'in':k.pop('i',0)},**{'from':a,'to':round(round(to*24)/24,4)},sound_db=None,**k))
s('opener.mp4',2.125)
s('flight.mp4',4.625)
s('chute.mp4',5.54,i=.2,px=[.30,.34],zoom=1.0)
s('src/p20591230.jpg',6.625,dolly=[0,.12],pan=[[-10,0],[10,0]],px=.56,zoom=1.08)
s('press.mp4',7.71,i=.45,px=[.42,.47],zoom=[1.0,1.05])
s('ride.mp4',8.75,i=1.75,speed=1.2,px=.3,zoom=1.0)
s('src/p31786111.jpg',10.625,zoom=[1.45,1.3],px=.5,py=[.85,.12],dolly=[.1,.0])
s('src/p41115659.jpg',12.04,zoom=[1.0,1.12],px=[.4,.6],dolly=[0,.1])
s('inlift.mp4',13.54,i=.3,zoom=[1.28,1.34],px=[.25,.3],py=1.0)
s('enter.mp4',15.125,i=.2,px=[.17,.43])
s('button.mp4',15.79,i=.38,px=[.45,.45])
s('gold2.mp4',16.585,i=0,px=.5)
s('wind.mp4',18.125,i=.2,px=.5,zoom=[1.0,1.06])
s('src/p40389896.jpg',19.46,zoom=[1.5,1.62],px=.05,py=[.8,.95],dolly=[0,.12],pan=[[-26,0],[26,0]])
s('disp_stop.mp4',20.875)
s('doors.mp4',22.125)
s('ny.mp4',23.83,i=.2,zoom=[1.0,1.06],px=.5,py=.45)
s('feet.mp4',24.96,i=1.0,px=[.06,.12])
s('stairs.mp4',26.625)
s('climb.mp4',28.04,i=.3,px=[.12,.16])
s('src/p9409990.jpg',30.04,dolly=[0,.12],pan=[[-8,0],[8,0]],zoom=1.2,px=.25,py=.55)
s('floors.mp4',31.71,i=.3,px=.5,speed=1.0)
s('src/p18533100.jpg',33.42,zoom=[1.0,1.18],px=.55,py=[.5,.8],dolly=[0,.12])
s('plan1.mp4',36.75)
s('plan2.mp4',39.8334)
T=lambda a,b,l,x=540,at=230,s=72,c='white',**k:{'type':'tag','from':a,'to':b,'l1':l,'x':x,'at':at,'s1':s,'color':c,**k}
H=lambda a,b,l1,l2,c='yellow',**k:{'type':'stat','from':a,'to':b,'l1':l1,'l2':l2,'color':c,**k}
hud=[{'type':'hook','from':0,'to':2.1,'l1':'BUILD HIGHER.','l2':'GET LESS ROOM.','color':'yellow','s1':168,'s2':168,'y':326},
 T(0,2.0,'IMPOSSIBLE #12',at=558,s=50),
 H(5.1,6.58,'NEW CONCRETE','MAYBE 9 km',s2=170),
 H(9.0,10.58,'LIMIT OF ONE STEEL ROPE','ABOUT 500 m',s2=160),
 H(10.75,12.0,'OF ALL THE MOVING WEIGHT','ROPE: UP TO 70 %',s2=128),
 H(12.1,13.5,'OF ALL THE MOVING WEIGHT','PEOPLE: UNDER 10 %','white',s2=118),
 T(18.2,19.42,'ELEVATOR ROPES',s=100,c='yellow',at=300,point=[470,760]),
 H(22.25,23.79,'NEW YORK, 2019','STUCK FOR 85 MIN',s2=130),
 H(25.1,26.58,'STEPS TO THE TOP','28,000'),
 H(27.75,30.0,'OXYGEN IN EVERY BREATH','ABOUT HALF','blue',s2=170),
 T(30.1,31.62,'A NEW IMPOSSIBLE THING EVERY DAY',s=56,c='yellow',at=230),
 T(36.95,39.8334,'LEFT FOR THE BUILDING: 1 %',s=88,c='yellow',at=420,point=[540,880],hold=True)]
E=dict(title="You Can't Build a 5 km Skyscraper",highlight="five kilometres nine upstairs hundred itself again wind swing stops you New York thousand half elevators nothing no room".split(),
 music=dict(file='../../.cache/music/13.mp3',start=126.9,db=-15),shots=S,hud=hud,sfx=[])
json.dump(E,open('edit.json','w'),indent=1)
print(','.join(f"{(x['from']+x['to'])/2:.1f}" for x in S))

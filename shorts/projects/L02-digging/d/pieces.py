"""The 36 drawings of L02.   pieces.py still NAME@SECONDS ...  (preview with the editor's labels)  |  pieces.py film NAME ...  |  pieces.py list
Every piece: line, letter, word, start in the film, length of the part (the clip is 1.5 s longer), picture(t,T)"""
import sys,json,subprocess
from places import *
from earth import earth,channel,dot,RK,CMB,IC,fire,iron
PC={}
def piece(line_,part,word,start,sec,hit,shows,scale,labels=()):
    def d(fn):PC[f'{line_:02d}_{part}_{word}']=dict(line=line_,part=part,start=start,T=round(sec+1.5,2),hit=hit,shows=shows,scale=scale,labels=list(labels),fn=fn);return fn
    return d
def L(s,x,y,a,b,size=54,anchor='left',col='white'):return dict(text=s,x=x,y=y,size=size,anchor=anchor,colour=col,**{'from':a,'to':b})
YG=110
# ---- gravity by depth (PREM, as in calc.py)
def rho(r):
    x,k=r/6371e3,r/1e3
    for top,c in((1221.5,(13.0885,0,-8.8381,0)),(3480,(12.5815,-1.2638,-3.6426,-5.5281)),(5701,(7.9565,-6.4761,5.5283,-3.0807)),(5771,(5.3197,-1.4836,0,0)),(5971,(11.2494,-8.0298,0,0)),(6151,(7.1089,-3.8045,0,0)),(6346.6,(2.6910,.6924,0,0)),(6356,(2.9,0,0,0)),(6372,(2.6,0,0,0))):
        if k<=top:return 1e3*(c[0]+c[1]*x+c[2]*x*x+c[3]*x**3)
_rr=np.arange(0,6371001,1000.);_dd=np.array([rho(a) for a in _rr]);_m=np.concatenate([[0],np.cumsum(4*np.pi*((_rr[1:]+_rr[:-1])/2)**2*(_dd[1:]+_dd[:-1])/2*1000)]);_gg=np.zeros_like(_rr);_gg[1:]=6.6743e-11*_m[1:]/_rr[1:]**2
def kilos(z):return 80*np.interp(6371-z,_rr/1e3,_gg)/_gg[-1]                       # what a scale shows for 80 kg, z in km
_z,_v,_tt,FALL=0.,0.,0.,[(0.,0.)]                                                   # the fall without air
while _tt<4700 and _z<12742:
    _r=6371-_z;_a=math.copysign(np.interp(abs(_r),_rr/1e3,_gg),_r)/1e3;_v+=_a*2;_z+=_v*2;_tt+=2;FALL.append((_tt/60,_z))
    if _v<=0:break
FALL=np.array(FALL)
def plate(f,x,y,w=104,a=1.):                                                        # the bathroom scale: a thin steel plate under the feet
    m=np.clip(w/2-np.abs(xx-x)+.5,0,1)*np.clip(yy-y+.5,0,1)*np.clip(y+11-yy,0,1)*a;return over(f,steel((xx-x)*2+3000,np.clip((yy-y)/5.5-1,-1,1)*.8-.2,1.05),m)
def man(f,x,y,h,tint=(.95,1.,1.05),**k):return put(f,cut('worker',h),x,y+h*.012,tint,**k)
# =================================================================== 1 the Earth
@piece(2,'A','fall',4.82,5.2,2.3,'The Earth cut open with a hole right through it; a small light falls in and gets slower and slower, the picture ends before it lands','Layers true to scale. Width of the hole not. Depth of the falling light true: it slows down above 300 km',[L('WIDTH OF THE HOLE NOT TO SCALE',150,900,.2,1.7,44)])
def p2(t,T):
    k=ez2((t-.4)/3.3);R=440*(3200/440)**k;y0=100+90*k;hw=12*(R/440)**.9;f=earth(CX,y0+R,R,t,hole=hw);u=t-2.25;z=0 if u<0 else 285*(1-math.exp(-u/1.75))
    y=y0+z/RK*R if u>=0 else y0-150*(-u/.9)**1.3;v=285/1.75*math.exp(-max(0,u)/1.75)/RK*R;return finish(dot(f,CX,y,5.5+5.5*k,max(0,min(110,v*1.1)),ez((t-1.3)/.5)))
@piece(31,'B','scratch',218.0,4.9,2.7,'Twelve kilometres are hardly a scratch; the years run down the depth line from 19 to 10,000 at the centre','True to scale, also the 12 km (less than one pixel)',[L('19 YEARS OF DRILLING',640,100,.0,1.1,54)])
def p31(t,T):
    R=440+10*t/T;y0=100;f=finish(earth(CX+60,y0+R,R,t));u=ez2((t-.55)/2.35);z=12.262+(6371-12.262)*u;y=y0+z/RK*R;yr=19*z/12.262;s='19 years' if u<=0 else f'{round(yr,-2 if yr<5000 else -3 if yr>9500 else -2):,.0f} years'
    if u>0:f=text(f,'12 km',DL+34,y0,56,WHI,.92*ez((y-y0-60)/50),w=600)
    f=line(f,(CX+60-26,y0-1),(CX+60-5,y0-1),YEL,3,ez(t/.4));f=line(f,(CX+60+5,y0-1),(CX+60+26,y0-1),YEL,3,ez(t/.4));return depth(f,y0,y,s,col=YEL if u>=1 else WHI)
@piece(46,'A','alone',355.32,4.25,2.45,'At 12 km the drill stops; a small light leaves the line and goes down alone, far deeper','True to scale; the light itself not')
def p46(t,T):
    q=ez2((t-1.9)/3.6);R=mix(440,900,q);y0=100;f=earth(CX,y0+R,R,t);u=ez((t-2.35)/3.3);z=12+2878*u;y=y0+z/RK*R
    f=dot(f,CX,y,6,70*min(1,u*6)*(1-ez((t-4.6)/1.)),ez((t-1.5)/.5));f=finish(f)
    if u>0:f=line(f,(DL-9,y0+2),(DL+9,y0+2),YEL,4);f=text(f,'12 km',DL+34,y0,56,YEL,.95*ez((y-y0-62)/40),w=600)
    return depth(f,y0,y,f'{z:,.0f} km' if u>0 else '12 km',col=WHI if u>0 else YEL)
@piece(48,'A','border',363.95,5.9,4.5,'A man on a scale goes down to the border of rock and iron at 2,900 km; the scale climbs from 80 to 87 kilos','Layers and depth true to scale, the man not; the kilos follow the calculated curve',[L('PERSON NOT TO SCALE',150,900,.6,3.2,44)])
def p48(t,T):
    R=860;y0=190;f=finish(earth(CX+40,y0+R,R,t));u=ez((t-.5)/4.1);z=2891*u;y=y0+z/RK*R;f=plate(f,CX+40,y);f=man(f,CX+40,y,150,shadow=.45);k=kilos(z);f=depth(f,y0,y,km(round(z,-1) if u<1 else 2900));return text(f,f'{k:.0f} kg',CX+125,y-62,112,YEL)
@piece(49,'A','pull',375.14,6.9,3.5,'The man stands on the iron: little light rock above, all the iron below; one long arrow pulls him down','Layers true to scale, the man not; the arrow only shows the direction')
def p49(t,T):
    R=860+290*ez2(t/6.5);yc=580-50*ez2(t/6.5);y0=yc-(1-CMB)*R;k=ez((t-2.4)/2.);rr=np.hypot((xx-CX-40)/R/math.cos(math.radians(38)),(yy-y0-R)/R);d=(1-.58*k*ss(CMB-.004,CMB+.004,rr)+.16*k*ss(CMB+.004,CMB-.004,rr))[...,None]
    f=finish(earth(CX+40,y0+R,R,t,dim=d));f=plate(f,CX+40,yc);f=man(f,CX+40,yc,150,shadow=.45);f=depth(f,y0,yc,'2,900 km');f=text(f,'87 kg',CX+125,yc-62,112,YEL);a=ez((t-2.5)/2.6);return arrow(f,(CX+40,yc+30),(CX+40,yc+30+360*a),WHI,9,min(1,a*5),44)
@piece(53,'B','week',410.60,2.9,2.1,'The iron sinks from the surface to the core; the days count to seven','True to scale, the size of the iron not')
def p53(t,T):
    R=900;y0=100;f=earth(CX+40,y0+R,R,t);u=min(1,max(0,(t-.05)/2.1));u=u*(1-.12*(1-u));z=2891*u;y=y0+z/RK*R;x=CX+40;s=np.clip((y+6-yy)/130,0,1);w=9*np.where(s<.1,np.sqrt(np.clip(s/.1,0,1)),(1-s)**.8*1.06)*(yy>y0);m=np.clip(w-np.abs(xx-x)+.5,0,1)*(1-ez((t-2.15)/.8))*(s<1)*(s>0)*(yy>y0)
    g=gauss(x,y-28,46,80)*(1-.75*ez((t-2.15)/1.2));f=f+g[...,None]*np.array([.05,.25,.6],F4);f=over(f,fire(np.clip(.95-.35*s,0,1)),m);r=ez((t-2.1)/1.6)
    if 0<r<1:f=f+(gauss(x,y,60+320*r,26+110*r)*(1-r)*ss(y-6,y+10,yy))[...,None]*np.array([.10,.35,.6],F4)
    f=depth(finish(f),y0,y,km(round(z,-1) if u<1 else 2900));return text(f,f'DAY {min(7,1+int(u*6.999))}',x+70,y-22 if y>190 else 168,112,YEL)
@piece(56,'A','weightless',436.47,4.8,1.4,'At the centre the scale shows nothing; arrows of equal length pull the man to every side','Layers true to scale, the man not')
def p56(t,T):
    R=1500;u=ez((t+.6)/2.0);z=mix(2891,6371,u);yp=600;cy=yp-70+(6371-z)/RK*R;f=finish(earth(CX,cy,R,t));a=ez((t-2.6)/1.4);P=(CX,yp-70)
    for i in range(8):
        an=math.pi/8+i*math.pi/4;e=np.array([math.cos(an),math.sin(an)]);f=arrow(f,np.array(P)+e*128,np.array(P)+e*(128+(150+6*math.sin(t*1.5))*a),WHI,8,min(1,a*4),36)
    fl=5*math.sin(t*.9)*ez((t-1.2)/1.);f=plate(f,CX,yp+fl+12*ez((t-1.3)/2),104);f=put(f,cut('worker',150),CX,yp-72+fl,(1.,1.,1.),shadow=.35,ang=3.5*math.sin(t*.55)*ez((t-1.3)/1.5),anchor='mid');k=kilos(z)
    f=depth(f,cy-R,P[1],km(round(z,-1) if u<1 else 6371));return text(f,f'{k:.0f} kg' if u<1 else '0 kg',CX+430,P[1]-4,124,YEL)
@piece(57,'B','again',443.66,2.75,1.4,'The first drawing again: the Earth with the hole right through it','Layers true to scale, width of the hole not',[L('CALCULATION',DL,500,1.3,4.25,84,'left','yellow')])
def p57(t,T):
    R=424+12*t/T;f=earth(CX,500,R,t,hole=12);y=500-R+2*R*ez2((t-.1)/3.6);return finish(dot(f,CX,y,4.5,260*math.sin(math.pi*min(1,max(0,(t-.1)/3.6)))+3,.9*ez(t/.4)*(1-ez((t-3.6)/.5))))
@piece(59,'A','through',454.69,5.35,3.9,'A light falls right through the Earth; the clock beside it runs to 38 minutes','Layers and the speed of the fall true to scale, width of the hole not',[L('UNITED STATES',CX+60,62,.2,2.6,50),L('BOTTOM OF THE INDIAN OCEAN',CX+60,945-6,3.7,6.8,50)])
def p59(t,T):
    R=405;y0=98;f=earth(CX,y0+R,R,t,hole=12);m=38.2*min(1,max(0,(t-.45)/3.45));z=np.interp(m,FALL[:,0],FALL[:,1]);y=y0+z/RK*R;v=max(0,min(150,(np.interp(m+.8,FALL[:,0],FALL[:,1])-z)/RK*R*2.2)) if m<38 else 0
    yd=y if m<38.1 else y+10*math.sin(min(1,(t-3.9)/.9)*math.pi);f=finish(dot(f,CX,yd,6.5,v,ez(t/.3)));return depth(f,y0,y,f'{min(38,m):.0f} min',col=YEL if m>38 else WHI)
# =================================================================== 2 the well
@piece(7,'C','expected',42.95,3.7,1.6,'A shaft is being dug into white chalk by lamplight; a blue dashed line marks where water is expected, at 120 m','Depth true to scale, width of the shaft not',[L('WATER EXPECTED HERE',1180,442,1.7,5.2,58,'left','blue'),L('WIDTH NOT TO SCALE',1180,900,.5,5.2,44)])
def p7(t,T):
    p=3.2;d=18+52*ez(t/5.4);a=ez((t-1.35)/1.1);f=finish(well(t,YG,p,d,48,mark=a or None));f=depth(f,YG,YG+d*p,f'{d:.0f} m');return text(f,'120 m',DL+34,YG+120*p-38,64,BLU,ez((t-1.35)/.5))
@piece(8,'B','deeper',47.6,3.8,1.3,'The same shaft goes far past the blue line, still dry; the years run from 1858 to 1862','Depth true to scale, width of the shaft not')
def p8(t,T):
    q=ez2((t-.2)/3.9);p=mix(3.2,2.05,q);d=70+(391.6-70)*q;f=finish(well(t,YG,p,d,mix(48,44,q),mark=1.,ma=1-.45*q));y=YG+d*p;y1=YG+120*p
    f=text(f,'120 m',DL+34,y1-38,64,BLU,(1-.35*q)*min(1,max(0,(abs(y-y1+20)-58)/30)));f=depth(f,YG,y,f'{d:.0f} m');return text(f,str(min(1862,1858+int(q*4.99))),CX+110,y-34,104,YEL,ez(t/.4))
@piece(9,'B','empire',55.1,3.1,2.4,'The Empire State Building stands beside the shaft: 381 m up, 392 m down','True to scale: building and depth. Width of the shaft not. The lowest quarter of the building is continued from the photo',[L('EMPIRE STATE BUILDING',1170,330,1.9,4.6,54,'middle')])
def p9(t,T):
    q=ez2((t+.1)/2.4);p=mix(2.05,1.04,q);yg=mix(YG,520,q);f=well(t,yg,p,391.6,mix(44,34,q));h=443*p;bx=1440;e=cut('empire',int(h/2)*2);sb=(blur(np.roll(np.pad(np.ones((4,4),F4),0),0),1) is None)
    f=put(f,e,bx,yg+3,(.80,.90,1.02));f=over(f,np.array([.03,.05,.06],F4),np.exp(-((yy-yg)/(9))**2)*np.exp(-((xx-bx)/130)**2)*(yy<yg+2)*.7);f=finish(f);a=ez((t-1.9)/.6);f=depth(f,yg,yg+391.6*p,'392 m')
    yt=yg-381*p;xl=bx+118;f=line(f,(xl,yg),(xl,mix(yg,yt,a)),WHI,3.5,min(1,a*5));f=line(f,(xl-19,yt),(xl+19,yt),WHI,5,a);return text(f,'381 m',xl+34,yt+6,92,WHI,a)
@piece(11,'A','floor',64.14,3.8,1.0,'Under a thin floor of chalk there is water; it lifts the whole floor with the lamp on it','Not to scale: a close look at the bottom of the shaft')
def p11(t,T):
    f,y=bottom(t,330,.02+.25*ez((t-.35)/4.6),yf=650);return finish(f)
# =================================================================== 3 the lake
@piece(13,'D','breaks',84.1,3.3,.95,'A drill goes down from a lake and breaks through the roof of a mine; the first water falls in','Lake, depth and height of the halls true to scale; rig, pipe and shape of the salt not',[L('SALT MINE',1345,700,1.8,4.8,64)])
def p13(t,T):
    q=ez2((t-.3)/3.6);p=mix(2.,4.,q);yg=mix(910,880,q)-400*p;d=mix(338,392,ez((t+.2)/1.5));f=finish(lake(t,yg,p,drill=d,fall=min(1,max(0,(t-.95)/2.2))));return depth(f,yg,yg+400*p,'400 m')
@piece(15,'A','barges',93.09,4.95,2.75,'Mine and lake are full of water; nine barges float up to the surface, two stay below','Depth true to scale; the barges are drawn too big, the shape of the crater is simplified',[L('9 OF 11',CX,170,4.3,6.4,84,'middle','yellow')])
def p15(t,T):
    q=ez2((t-.3)/5.2);p=mix(1.8,2.45,q);YB=mix(190,300,q);f=lake(t,YB,p,flood=1,sink=1);B=[];rg=np.random.default_rng(12);S=[(-120,250,20),(60,235,-14),(-50,300,38),(95,290,-30),(-8,262,8),(40,345,52),(-38,385,-48),(20,420,-62),(-15,475,66)]
    O=[-4,3,-2,4,0,1,-1,2,-3]
    for i,((x,y,a),o) in enumerate(zip(S,O)):
        u=ez((t-2.0-.13*i)/2.2);s=ez((t-2.6-.13*i)/2.2);B.append((CX+mix(x*.8*p/1.8,o*142,s)+2*math.sin(t+i),mix(YB+(y-130)*p/1.8,YB-6,u)+2.5*math.sin(t*1.3+i*1.7)*(1-.6*u),mix(a,0,ez(u*1.1)),1))
    B+=[(CX-12+1.5*math.sin(t*.7),YB+315*p/1.8,76,1),(CX+12,YB+430*p/1.8,-83,1)];return finish(barges(f,B,t,1.+.3*q))
# =================================================================== 4 the shaft with the air
P0=YG;
def parcels(p,dm,zmax,yg=YG):return [(j,yg+6*math.log2(1+j*dm)*p) for j in range(1,2000) if 6*math.log2(1+j*dm)<zmax]
@piece(19,'B','ice',117.6,5.35,3.2,'White ice slides down a pipe into a four kilometre shaft and cools the hot rock at the bottom','Depth true to scale, width of shaft and pipe not',[L('ROCK: ABOUT 60 °C',1290,880,.3,2.6,58),L('WIDTH NOT TO SCALE',1290,250,.3,6.9,44)])
def p19(t,T):
    p=205.;yb=YG+4*p;cool=ez((t-3.0)/2.8);hot=1-.80*cool;f=air(t,YG,dens=lambda y:.20+.22*np.clip((y-YG)/820,0,1),warm=lambda y:np.clip((y-YG-380)/440,0,1)*.8*hot,bot=yb)
    l=CX-SW/2;out=np.clip(np.maximum(np.maximum(l-xx,xx-CX-SW/2),yy-yb),0,None);ht=np.exp(-((yy-yb-30)/250)**2)*np.exp(-((xx-CX)/620)**2)*((xx<l)|(xx>CX+SW/2)|(yy>yb));f=f*(1+(ht*hot)[...,None]*np.array([-.10,.35,1.45],F4)*1.35);f=f+(ht*hot*np.exp(-out/90))[...,None]*np.array([.0,.06,.20],F4);f=f*(1+(ht*cool)[...,None]*np.array([.55,.25,-.15],F4))
    x=CX-88;yf=mix(YG-40,yb-16,ez((t-.5)/2.6));f=over(f,steel(yy,(xx-x)/27,.9),np.clip(27-np.abs(xx-x)+.5,0,1)*(yy>YG-26)*(yy<yb-34));ins=np.clip(18-np.abs(xx-x)+.5,0,1)*(yy>YG-26)*(yy<yb-34);f=f*(1-.90*ins[...,None]);ic=tex('ice',(xx-x)/150.,(yy-t*330)/150.,150.,1/110.,.5,.5);ic=(ic-.8)*2.4+np.array([.96,.92,.88],F4)*(.62+.30*np.sqrt(np.clip(1-((xx-x-4)/19)**2,0,1)))[...,None]
    fm=ins*np.clip((yf-yy+10*n1(xx[0]/6.)[None])/5,0,1);f=over(f,ic,fm)
    pile=np.clip(1-((xx-x-44*cool)/(40+150*cool))**2,0,1)*(10+46*cool)*ez((t-2.9)/.8);pm=np.clip(pile+4*n1(xx[0]/9.,7)[None]*(pile>3)-(yb-yy)+.5,0,1)*np.clip(yb-yy+.5,0,1)*np.clip(xx-l-3,0,1)*np.clip(CX+SW/2-3-xx,0,1);f=over(f,tex('ice',xx/150.,yy/150.,150.,1/110.)*(.72+.35*np.clip((yy-yb+pile)/-30+1,0,1))[...,None],pm);return depth(finish(f),YG,yb,'4 km')
@piece(20,'A','squeezed',122.96,5.3,3.1,'The air in the shaft, cut into equal portions: the lower ones are pressed flatter and turn warm','Depth and squeezing true to scale for 4 km, width of the shaft not',[L('EQUAL PORTIONS OF AIR',1290,330,.5,3.2,54),L('SQUEEZED = HOT',1290,850,3.9,6.8,58,'left','yellow')])
def p20(t,T):
    p=205.;yb=YG+4*p;s=ez2((t-2.2)/2.6);y=yb;Ys=[];n=0;A=[]
    while y>YG+2 and n<30:                                                           # from the bottom up: each portion carries those above it
        fin=1.6-.6*(n/13.);h=82/mix(1,fin/1.02,s);y-=h;n+=1;Ys.append(y)
    f=air(t,YG,dens=lambda y:.24+(.12+.34*np.clip((y-YG)/820,0,1))*s,warm=lambda y:np.clip((y-YG-120)/700,0,1)**1.2*s,lines=Ys[:-1] if Ys[-1]<YG+4 else Ys,la=.95*ez((t-.1)/.6),bot=yb);f=f+(gauss(CX,yb-40,330,240)*s*.55)[...,None]*np.array([.01,.06,.18],F4);return depth(finish(f),YG,yb,'4 km')
@piece(61,'A','doubles',469.2,8.1,5.4,'The same shaft with the same air, much deeper now: every six kilometres the pressure doubles','Depth and squeezing true to scale, width of the shaft not',[L('CALCULATION',1590,900,.4,9.6,44),L('PRESSURE',CX+185,YG+6*31-74,4.3,9.6,50,'left','yellow')])
def p61(t,T):
    q=ez2((t-.5)/3.5);p=205*(31/205)**q;dm=.0473;ls=[];al=[]
    for j,y in parcels(p,dm,min(33.,(H+40-YG)/p)):
        lv=0
        while lv<4 and j%(2**(lv+1))==0:lv+=1
        sp=.4*p*2**lv/(1+j*dm);al.append(float(ss(5,20,sp)) if lv<3 else float(ss(1.5,9,sp)));ls.append(y)
    k=[i for i,a in enumerate(al) if a>.03];f=air(t,YG,dens=lambda y:.24+.66*(1-np.exp(-np.clip(y-YG,0,None)/p/13.)),lines=[ls[i] for i in k],lt=[al[i] for i in k],la=.9);f=finish(f);a=ez((t-3.2)/.8);z=mix(4,26.4,q);f=depth(f,YG,YG+z*p,'4 km' if q<=0 else None);f=text(f,'4 km',DL+34,YG+4*p,92,WHI,(1-ez((t-.5)/1.))*(q>0))
    for i in range(4):
        b=ez((t-4.15-.8*i)/.6);y=YG+6*(i+1)*p;f=line(f,(DL-9,y),(DL+9,y),WHI,3,b);f=text(f,f'{6*(i+1)} km',DL+32,y,56,WHI,b*.92,w=600);f=line(f,(CX+SW/2+6,y),(CX+SW/2+6+26*b,y),YEL,4,b);f=text(f,f'×{2**(i+1)}',CX+SW/2+48,y,100,YEL,b)
    return f
@piece(65,'A','solid',501.94,3.85,2.4,'At about 300 km the thick air turns into a white solid floor','Depth of the floor true to the depth line (the picture shows 240 to 350 km), width of the shaft not',[L('ESTIMATE',1310,690,2.3,5.4,64,'left','yellow')])
def p65(t,T):
    q=ez2(t/3.2);y=mix(660,620,q);g=ez((t-1.1)/1.7);ys=mix(H+90,y,g);f=air(t,-2000,w=360,dens=lambda Y:.80+.16*np.clip((Y-200)/700,0,1),solid=ys,grow=ez((t-2.2)/1.),sl=min(1,g*6));f=finish(f);return depth(f,-40,y,'300 km',col=YEL if g>=1 else WHI)
@piece(67,'A','landed',516.2,3.7,1.45,'A man comes down slowly and stands on the white floor in the shaft; the depth line beside him goes on to the centre','The depth line is true to scale: 300 of 6,371 km. Man and shaft are not',[L('THE CENTRE',DL+34,848,.3,5.2,44),L('FROZEN AIR',1400,800,1.9,5.2,58)])
def p67(t,T):
    y=770;u=ez((t+.3)/1.75);f=air(t,-2000,w=560,dens=lambda Y:.62+.18*np.clip((Y-200)/700,0,1),solid=y);f=f*(1+.35*gauss(CX,200,330,620)[...,None]);ym=y-12-150*(1-u);sh=np.exp(-((xx-CX-10)/(95+40*(1-u)))**2-((yy-y+10)/9)**2)*(.25+.5*u);f=f*(1-sh[...,None]);f=finish(f);f=man(f,CX,ym,360,(.92,.96,1.02));y0=100;S=(915-y0)/6371.;f=depth(f,y0,y0+6371*S,None,[(y0+6371*S,'6,371 km',1)]);yy3=y0+300*S;f=line(f,(DL-19,yy3),(DL+19,yy3),YEL,6);f=line(f,(DL,y0),(DL,yy3),YEL,6);return text(f,'300 km',DL+34,yy3+2,92,YEL)
# =================================================================== 5 the borehole
def rockhot(f,p,k=1.):return f*(1+(np.clip((yy-YG)/(12.3*p),0,1.1)**1.5*k)[...,None]*np.array([-.12,.16,.75],F4))
@piece(27,'A','heat',181.9,5.5,3.6,'The deeper the hole, the hotter: a hundred degrees were expected at the bottom, it was 180','Depth and temperature true to scale, width of the hole not',[L('EXPECTED',CX+310,775,1.2,3.4,54),L('AT LEAST',CX+506,775,4.1,7.0,54,'left','yellow')])
def p27(t,T):
    p=65.;dep=12.262;yb=YG+dep*p;f,m,u=hole(t,YG,p,dep);x0=CX+16;s=2.6;a=ez((t-.25)/1.1);b=ez((t-3.0)/.95);tp=100+80*b;f=rockhot(f,p,.35+.5*b)
    z=np.clip((yy-YG)/(yb-YG),0,1);xe=x0+tp*s*z;w=np.clip(xe-xx+.5,0,1)*np.clip(xx-x0+.5,0,1)*(yy>YG)*(yy<yb);fr=np.clip((xx-x0)/468.,0,1);f=f*(1+(w*b*(.25+fr))[...,None]*np.array([.0,.45,1.7],F4)*1.15);f=finish(f)
    f=dash(f,(x0,YG),(x0+100*s,yb),WHI,4,20,14,.95*a*(1-.25*b),a)
    if b>0:f=line(f,(x0,YG),(x0+tp*s,yb),ORA,6,min(1,b*6))
    f=line(f,(x0,yb),(x0+mix(100*s*a,tp*s,1 if b>0 else 0),yb),WHI,3,a*.8);f=depth(f,YG,yb,'12 km');f=text(f,'100 °C',x0+340 if b<=0 else x0+100*s,yb-52 if b<=0 else yb+1,92 if b<=0 else 56,WHI,(a if b<=0 else 0))
    if b>0:f=text(f,f'{tp:.0f} °C',x0+tp*s+22,yb-52,104,YEL);f=line(f,(x0+100*s,yb-12),(x0+100*s,yb+12),WHI,4,1)
    return f
@piece(28,'A','closing',189.2,5.9,3.1,'The drill is pulled up; the rock presses in; when the drill comes back it no longer gets through','A close look, simplified: the walls really broke and were pushed in, slowly',[L('SIMPLIFIED',1400,900,.5,7.4,44)])
def p28(t,T):
    k=ez((t-1.4)/3.);yb=mix(935,255,ez((t-.5)/2.1));yb=mix(yb,478,ez((t-4.7)/1.3));yb+=-5*math.sin(max(0,t-6)*7)*math.exp(-max(0,t-6)*3)*(t>6)
    g=lambda Y:113-(78*np.exp(-((Y-760)/225)**2)+10*n1(Y/50.,66))*k;f,m=bore(t,g,yb);return finish(drill(f,yb,206,turn=t*2.2 if t<4.7 else t*3))
def strings(f,x,y0,y1,w=19,k=1.,a=1.,dx=0.):
    u=(xx-x-dx)/(w/2);return over(f,steel(yy-y1+20000,u,k*1.3),np.clip(w/2-np.abs(xx-x-dx)+.5,0,1)*np.clip(yy-y0+.5,0,1)*np.clip(y1-yy+.5,0,1)*a)
@piece(29,'B','broken',199.0,7.0,.95,'At seven kilometres the pipe breaks, the lower five stay behind; a new hole starts beside them at seven','Depth true to scale, widths and the distance between the two holes not',[L('5 KM OF PIPE LOST',CX-420,720,3.0,8.5,54)])
def p29(t,T):
    p=65.;b=ez((t-.85)/.5);yb=YG+12.06*p;y7=YG+7*p;f,m,u=hole(t,YG,p,12.06,44);Y=np.arange(H,dtype=F4);n=ez((t-5.2)/3.);zn=mix(7,10.6,n)
    if n>0:
        xc=CX+120*ss(YG+6.9*p,YG+8.7*p,Y);wl=strat('rock',CX,YG,p,1/24.,(.5,.56,.6));f,_,_,_,_=shaft(f,np.where(Y>y7-14,xc-17,CX-2),xc+17,y7-14,YG+zn*p,wl,.05,.40,420.,.2,True,.40)
        s=np.clip(8-np.abs(xx-xc[:,None])+.5,0,1)*(yy>y7-16)*np.clip(YG+zn*p-3-yy,0,1);f=over(f,steel(yy,(xx-xc[:,None])/8),s)
    up=y7-46*ez((t-1.3)/1.6)*(1-ez((t-4.6)/.8))-2;f=strings(f,CX,YG-4,up);f=strings(f,CX,y7+16*b,yb-4,19,1-.5*b,1.,4*b)
    if 0<t-.85<1.2:f=f+(gauss(CX,y7+4,60)*math.exp(-(t-.85)*4.5)*.8)[...,None]*np.array([.35,.7,1.],F4)
    f=finish(f);c=ez((t-1.4)/.6);f=depth(f,YG,yb,'12 km',[(y7,'7 km',ez((t-.9)/.4))]);x=CX-62;f=line(f,(x,y7+18),(x,mix(y7+18,yb-4,c)),ORA,5,min(1,c*4));return line(line(f,(x-12,y7+18),(x+12,y7+18),ORA,5,c),(x-12,yb-4),(x+12,yb-4),ORA,5,c)
@piece(30,'A','years',206.0,6.6,3.9,'Close to the end of the hole: in five years it gets only 196 metres deeper','True to scale: a window of 600 metres, width of the hole not',[L('1984',CX-235,338,.2,8.1,76),L('1989',CX-235,705,4.3,8.1,76),L('196 M IN FIVE YEARS',CX+190,520,4.4,8.1,66,'left','yellow')])
def p30(t,T):
    p=1870.;q=min(1,max(0,(t-.5)/3.6));q=q*q*(3-2*q)*.5+q*.5;z=12.066+.196*q;ya=338;yb=ya+(z-12.066)*p;yg=ya-12.066*p;f=strat('rock',CX,ya,p,1/(p*1.3),(.86,.95,1.03))*light(1230,520,960,800,.17,1.62);wl=strat('rock',CX,ya,p,1/(p*1.3),(.5,.56,.6));f,_,_,_,_=shaft(f,CX-48,CX+48,-20,yb+2,wl,.06,.45,2200.,.2,True,.4)
    f=drill(f,yb,84,turn=t*2.5 if q<1 else 9.,k=1.35);f=finish(f);a=ez((t-3.9)/.6);f=depth(f,-40,yb,f'{z*1000:,.0f} m',col=YEL if q>=1 else WHI);f=line(f,(DL-12,ya),(DL+12,ya),WHI,4);f=text(f,'12,066 m',DL+34,ya,56,WHI,.92*ez((yb-ya-60)/40),w=600)
    f=dash(f,(CX-240,ya),(CX-60,ya),WHI,3,14,10,.8);x=CX+150;f=dash(f,(CX-240,ya+.196*p),(CX-60,ya+.196*p),WHI,3,14,10,.8*a)
    f=line(f,(x,ya),(x,mix(ya,ya+.196*p,a)),YEL,5,min(1,a*5));return line(line(f,(x-14,ya),(x+14,ya),YEL,5,a),(x-14,ya+.196*p),(x+14,ya+.196*p),YEL,5,a)
@piece(33,'A','telescope',230.3,5.9,3.4,'Steel pipe inside steel pipe: each new one is narrower and goes deeper','Simplified: depth 9.1 km and the widths at top and bottom (71 and 17 cm) true to each other, the steps between not',[L('71 CM',CX+250,160,.6,7.2,64),L('17 CM',CX+110,880,4.9,7.2,64,'left','yellow'),L('KTB, GERMANY. SIMPLIFIED',1290,300,.5,7.2,44)])
def p33(t,T):
    p=86.;S=[(71,1.7),(54,3.7),(40,5.8),(28,7.6),(17,9.1)];c=4.5;f=strat('rock',CX,YG,p,1/24.,(.86,.95,1.03),ox=.5,oy=.45)*light(1230,520,960,800,.17,1.62);Y=np.arange(H,dtype=F4);hw=np.zeros(H);zz=(Y-YG)/p;dn=[]
    for i,(w,z) in enumerate(S):dn.append(ez((t-.1-1.02*i)/1.05))
    for i in range(4,-1,-1):
        w,z=S[i];z0=S[i-1][1] if i else 0;
        if t<-.15+1.02*i and i:continue
        d=mix(z0,z,ez((t-.1-1.02*i+.25)/.95)) if i else z;hw=np.where(zz<d,np.maximum(hw,w*c/2+7),hw)
    hw=np.where(zz<0,0,hw);wl=strat('rock',CX,YG,p,1/24.,(.42,.48,.52));f,m,_,_,_=shaft(f,CX-hw,CX+hw,YG-2,YG+min(9.12,float(zz[hw>1].max()) if (hw>1).any() else 0)*p,wl,.05,.40,900.,0,False,.4)
    for i in range(4,-1,-1):                                                         # the narrow long ones are inside, the wide short ones in front
        w,z=S[i];y1=YG+z*p*dn[i];q=w*c/2;u=(xx-CX)/q;ry=q*.10
        if dn[i]<=0:continue
        e=ry*np.sqrt(np.clip(1-u*u,0,1));b=np.clip(q-np.abs(xx-CX)+.5,0,1)*np.clip(yy-YG+4,0,1)*np.clip(y1+e-yy+.5,0,1);sh=1.-.55*np.exp(-np.clip(yy-(YG+(S[i-1][1]*p*dn[i-1] if i else -400)),0,None)/46.) if i else np.ones_like(u)
        f=f*(1-(np.exp(-np.clip(np.abs(xx-CX)-q,0,None)/12)*(yy>YG)*(yy<y1)*.35)[...,None]);f=over(f,steel(yy-y1+20000+900*i,u,1.5-.05*i)*sh[...,None],b);l=np.exp(-((yy-y1-e+3)/2.6)**2)*(np.abs(u)<1);f=f+l[...,None]*.20*np.clip(1.1-np.abs(u-.3),0,1)[...,None]
    f=sky(f,YG) if False else f;f=finish(f);yb=YG+9.1*p;f=depth(f,YG,yb,'9.1 km');a=ez((t-.3)/.5);q=71*c/2;f=line(f,(CX-q,YG-34),(CX+q,YG-34),WHI,4,a);f=line(line(f,(CX-q,YG-46),(CX-q,YG-22),WHI,4,a),(CX+q,YG-46),(CX+q,YG-22),WHI,4,a);a=ez((t-4.9)/.5);q=17*c/2;f=line(f,(CX-q,yb+24),(CX+q,yb+24),YEL,4,a);return line(line(f,(CX-q,yb+12),(CX-q,yb+36),YEL,4,a),(CX+q,yb+12),(CX+q,yb+36),YEL,4,a)
@piece(34,'C','bars',244.4,5.7,4.0,'Two lengths of drill pipe as time: the first 10 km took nine months, the last 0.9 km took longer','Both bars and both parts of the depth line true to scale',[L('FIRST 10 KM',620,405,.1,7.2,60),L('LAST 0.9 KM',620,805,2.5,7.2,60,'left','yellow')])
def p34(t,T):
    p=73.3;y1=YG+10*p;y2=YG+10.91*p;f=strat('rock',CX,YG,p,1/24.,(.86,.95,1.03),ox=.5,oy=.45)*light(1200,560,1000,800,.14,1.05);a=ez2((t-.1)/1.5);b=ez((t-2.6)/2.1);x0=620;s=2.9;V=[]
    for y,n in((476,270*a),(877,304*b)):
        x1=x0+n*s;h=36;m=np.clip(xx-x0+.5,0,1)*np.clip(x1-xx+.5,0,1)*np.clip(h-np.abs(yy-y)+.5,0,1);f=f*(1-(np.exp(-((yy-y-h-8)/16)**2)*(xx>x0)*(xx<x1+6)*(n>1)*.55)[...,None]);c=steel((xx-x1)*1.0+20000,-(yy-y)/h,1.0);f=over(f,c,m)
        if n>1:el=np.clip(1-np.hypot((xx-x1)/11,(yy-y)/h),0,1);f=over(f,np.array([.30,.32,.33],F4),np.clip(el*30,0,1));f=over(f,np.array([.03,.03,.035],F4),np.clip((1-np.hypot((xx-x1)/8.5,(yy-y)/(h-8)))*30,0,1))
    f=finish(f);f=text(f,f'{270*a:.0f} days',x0+270*s*a+34,476,92,WHI,ez(t/.4));f=text(f,f'{min(300,300*b):.0f}+ days' if b>.99 else f'{300*b:.0f} days',x0+304*s*b+34,877,92,YEL,ez((t-2.6)/.3));f=depth(f,YG,y1,None);f=line(f,(DL-19,y1),(DL+19,y1),WHI,5);f=text(f,'10 km',DL+34,y1-6,92,WHI)
    if b>0:f=line(f,(DL,y1),(DL,mix(y1,y2,min(1,b*2.5))),YEL,8);f=line(f,(DL-19,y2),(DL+19,y2),YEL,5,ez((b-.3)*5))
    return f
@piece(36,'B','limit',259.4,9.15,.9,'Twelve kilometres were reached, fifteen or twenty may be possible; then the picture draws back and the line goes on to the centre, 6,371 km','True to scale before and after the draw back, width of the hole not',[L('ESTIMATE',640,690,.9,4.6,60,'left','yellow')])
def p36(t,T):
    a=ez((t-.35)/.8);b=ez((t-2.5)/.7);q=ez2((t-4.7)/3.7);lp=mix(math.log(38.),math.log(.1287),q);p=math.exp(lp);yg=YG;k=float(ss(math.log(9.),math.log(3.6),lp));f=None
    if k<1:
        f,m,_=hole(t,yg,p,12.262,max(3.,26*min(1,p/12)),base=1/24.)
        if p<3:f=f*1.0
    if k>0:e=earth(CX,yg+RK*p,RK*p,t);f=e if f is None else f*(1-k)+e*k
    f=finish(f);yb=yg+12.262*p;n=1-ez((t-4.6)/.8);f=dash(f,(CX,yb+8),(CX,yg+15*p),YEL,6,16,12,n,a);f=dash(f,(CX,yg+15*p),(CX,yg+20*p),YEL,6,16,12,n,b)
    ye=yg+6371*p;yl=min(H+30,ye);z=12.262+(15-12.262)*a+5*b
    f=line(f,(DL,yg),(DL,mix(yb,yl,1 if q>0 else 0)),WHI,3.5);f=line(f,(DL-15,yg),(DL+15,yg),WHI,3.5)
    if q<=0:f=dash(f,(DL,yb),(DL,yg+z*p),YEL,4,16,12,a)
    f=line(f,(DL-19,yb),(DL+19,yb),WHI,5,n);f=text(f,'12 km',DL+34,yb-4,92,WHI,n)
    for v,c in((15,a),(20,b)):f=line(f,(DL-12,yg+v*p),(DL+12,yg+v*p),YEL,4,c*n);f=text(f,f'{v} km',DL+34,yg+v*p+(8 if v==15 else 0),76,YEL,c*n)
    f=text(f,'20 km',DL+34,yg,56,YEL,ez((t-6.6)/.8),w=600);g=ez((ye<H+40) and (t-7.)/.9 or 0);f=line(f,(DL-19,ye),(DL+19,ye),WHI,5,g);return text(f,'6,371 km',DL+34,ye-4,92,WHI,g)
@piece(58,'B','glow',449.2,5.5,4.3,'Cut through the wall of the perfect shaft: cool inside; then the rock outside begins to glow','Not to scale',[L('20 °C',CX,420,.5,7.0,110,'middle'),L('IN REALITY',1440,905,4.5,7.0,60,'left','yellow')])
def p58(t,T):
    g=ez((t-3.1)/2.);w=520;l=CX-w/2;r=CX+w/2;V=(yy-t*26)/300.;f=tex('rock',(xx-CX)/300.,V,300.,1/200.,.5,.45);lm=f.mean(2);f=f*np.array([.90,1.,1.06],F4)*light(1150,520,1050,820,.22,1.55);d=np.maximum(l-xx,xx-r)
    wb=tex('web',(xx-CX)/300.,V,300.,1/260.,.35,.5).max(2);lg=blur(lm,9);h=np.clip(.05+.55*lg+.95*lm**1.25+.34*wb,0,.90)*(.62+.38*ss(0,560,d));fl=fire(h*(.96+.04*np.sin(t*1.1+xx/300)));f=f*(1-g)+fl*g
    wl=tex('basalt',(xx-CX)/300.,(yy-t*26)/300.,300.,1/300.,.3,.3);wl=(wl*.45+.17)*np.array([1.35,1.20,1.05],F4);Y=np.arange(H);f,m,u,c,_=shaft(f,l,r,-50,H+50,wl,.20,.62,4000.,0,False,.5)
    f=f+(m*(.10+.10*c))[...,None]*np.array([.60,.42,.25],F4);ed=np.exp(-((np.abs(xx-CX)-w/2-5)/5.)**2);f=over(f,np.array([.62,.60,.56],F4),ed*.85);f=f+(blur((ss(0,90,d)*g).astype(F4),30)*np.exp(-np.clip(d,0,None)/260)*(d>0)*.22)[...,None]*np.array([.05,.35,.9],F4);return finish(f)
# =================================================================== 6 the sea
@piece(38,'A','crust',272.31,7.2,6.0,'The crust: 40 kilometres under the land, only six or seven under the sea; below it green rock','Depths true to scale, the slope between land and sea simplified',[L('OCEAN',1500,92,3.9,8.7,54,'middle'),L('CRUST',CX-330,470,1.0,8.7,54)])
def p38(t,T):
    p=14.;ys=170;zf=lambda X:4.2*ss(-5,11,X)-.0*X;zm=lambda X:40-(40-10.7)*ss(-17,15,X);f,a,b=sea(t,ys,p,zf,zm,land=1.);f=finish(f);u=ez((t-.5)/1.6);f=depth(f,ys-9,ys-9+(40*p+9)*u,f'{40*u:.0f} km');v=ez((t-4.3)/1.);x=1560;y0=float(a[x]);y1=float(b[x]);f=line(f,(x,y0),(x,mix(y0,y1,v)),YEL,5,min(1,v*5));f=line(line(f,(x-17,y0),(x+17,y0),YEL,5,v),(x-17,y1),(x+17,y1),YEL,5,ez((v-.7)*4));return text(f,'6–7 km',x+34,(y0+y1)/2,92,YEL,ez((t-5.)/.6))
def ship(f,x,y,w=150,k=.42):s=cut('ship',w*_sr);return put(f,s,x,y,(k,k*.95,k*.92))
_s=cv2.imread(f'{D}/tex/ship.png',-1);_sr=_s.shape[0]/_s.shape[1]
def seabed(t,holes,p=74.,ys=YG):
    f,a,b=sea(t,ys,p,lambda X:3.56+0*X,lambda X:10.06+0*X)
    for x,z,tgt in holes:
        y0=ys+3.56*p;y1=y0+z*p
        f=f*(1-.55*(np.exp(-np.clip(np.abs(xx-x)-5,0,None)/4)*(yy>y0)*(yy<y1+2))[...,None]);f=over(f,np.array([.02,.02,.02],F4),np.clip(5.5-np.abs(xx-x),0,1)*(yy>y0)*(yy<y1+1.5))
    return f,a,b
@piece(41,'A','pinprick',301.3,4.25,.5,'A ship drills through deep water: 183 metres into the sea floor, and the lower edge of the crust is still far below','True to scale; the ship and the width of the hole are not',[L('SEA FLOOR',640,420,.2,5.75,50),L('END OF THE CRUST',640,805,2.2,5.75,54)])
def p41(t,T):
    q=ez((t-.2)/1.3);z=.183*q;x=CX+90;p=74.;f,a,b=seabed(t,[(x,z,0)]);f=line(f,(x,YG),(x,YG+(3.56+z)*p),(.82,.87,.90),2.6,1,.3);f=ship(f,x,YG+5);f=finish(f);yf=YG+3.56*p;ym=YG+10.06*p;f=dash(f,(DL,ym),(1750,ym),WHI,3,22,15,.75*ez((t-1.9)/.7),ez((t-1.9)/1.2));f=depth(f,YG,yf,'3.6 km');f=line(f,(x+14,yf),(x+14,yf+z*p),YEL,6);return text(f,f'{z*1000:.0f} m',x+44,yf+40,100,YEL)
@piece(42,'B','built',316.0,13.0,10.9,'The same drawing with a second ship: it is built to reach 11 kilometres below the waves, down through the crust; its first hole goes 865 metres into the floor','True to scale; ships and widths are not',[L('BUILT FOR THIS',1290,924,1.9,8.4,58),L('END OF THE CRUST',560,800,.3,14.5,44)])
def p42(t,T):
    p=74.;x1=CX-250;x2=CX+150;q=ez((t-9.5)/1.9);z=.865*q;a=ez2((t-.5)/1.7);f,_,_=seabed(t,[(x1,.183,0),(x2,z,0)]);yf=YG+3.56*p;ym=YG+10.06*p
    f=line(f,(x1,YG),(x1,yf+.183*p),(.82,.87,.90),2.4,.8,.3);f=line(f,(x2,YG),(x2,yf+z*p),(.82,.87,.90),2.6,1,.3);f=ship(f,x2,YG+5,170);f=finish(f);f=dash(f,(DL+330,ym),(1750,ym),WHI,3,22,15,.55)
    c=ez((t-8.6)/.8);f=dash(f,(x2,yf+z*p+4),(x2,YG+11*p),YEL,5,18,12,.95-.45*c,a);f=line(f,(x1+13,yf),(x1+13,yf+.183*p),WHI,6);f=text(f,'183 m',x1+34,yf+34,64,WHI,.95)
    zz=mix(3.56,11,a);f=depth(f,YG,YG+zz*p,f'{zz:.0f} km' if a>0 else '4 km',col=YEL if a>=1 and c<.5 else WHI)
    if q>0:f=line(f,(x2+14,yf),(x2+14,yf+z*p),YEL,7);f=text(f,f'{z*1000:.0f} m',x2+44,yf+38,104,YEL,ez((t-9.5)/.4))
    return f
# =================================================================== 7 the iron
@piece(52,'A','sinks',399.99,7.0,2.4,'Glowing iron sinks through solid rock: the rock splits below it and closes again above it','Not to scale: a close look')
def p52(t,T):
    u=t/T;k=u*.82+.18*ez(u);return finish(sinking(t,mix(150,930,k),L=560,wm=52,scroll=150*k))
@piece(54,'B','whole',417.3,2.8,1.1,'The same iron, seen from further away: the rock above it is whole again, no open hole anywhere, and it still sinks','Not to scale',[L('NO OPEN HOLE',CX+150,260,1.1,4.3,60)])
def p54(t,T):
    u=t/T;return finish(sinking(t+8,mix(700,850,u),L=400,wm=36,scroll=400+30*u,z=.55,seam=1-.6*u))
# =================================================================== 8 the signs
@piece(16,'A','water',98.05,3.77,1.05,'First sign: a round hole cut open; water rises in it until it is full','Not to scale: a sign')
def p16(t,T):return finish(sign(t,'water',ez((t-.5)/2.6)*.999))
@piece(37,'A','rock',268.55,3.76,1.05,'Second sign: the same hole; the rock presses it shut','Not to scale: a sign')
def p37(t,T):return finish(sign(t,'rock',ez((t-.5)/2.7)))
@piece(68,'A','three',519.89,8.45,3.9,'All three signs side by side: closed by water, closed by rock, closed by solid air','Not to scale: signs',[L('WATER',430,235,4.0,9.9,64,'middle'),L('ROCK',960,235,5.4,9.9,64,'middle'),L('AIR',1490,235,7.4,9.9,64,'middle')])
def p68(t,T):
    f=None
    for cx,k,a,b in((430,'water',3.0,1.7),(960,'rock',4.5,1.5),(1490,'air',6.1,1.7)):
        g=sign(t,k,ez((t-a)/b)*(.999 if k!='rock' else 1.),cx=cx,R=180.,yt=340.,a=2,win=262);f=g if f is None else np.where((np.abs(xx-cx)<265)[...,None],g,f)
    return finish(f)
# =================================================================== run
def lab(f,P,t):
    for l in P['labels']:
        c={'white':WHI,'yellow':YEL,'blue':BLU}[l['colour']];a=min(1,max(0,(t-l['from'])/.3))*min(1,max(0,(l['to']-t)/.3));f=text(f,l['text'],l['x'],l['y'],l['size'],c,a,'l' if l['anchor']=='left' else 'm',w=600 if l['size']<58 else 800)
    return f
def still(j):
    n,t=j;n=[k for k in PC if k.startswith(n)][0];P=PC[n];f=lab(P['fn'](float(t),P['T']).astype(F4),P,float(t));o=f'{OUT}/s_{n}_{float(t):04.1f}.png';cv2.imwrite(o,grain(f,0));return o
def film(j):
    n,a,b=j;P=PC[n];o=f'{OUT}/part_{n}_{a:04d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-threads','1','-crf','14','-preset','fast','-g','24','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(grain(P['fn'](i/24,P['T']).astype(F4),i).tobytes())
    p.stdin.close();p.wait();return n,a
OUT=__import__('os').environ.get('OUT','/tmp/dig_draw/out')                             # parts of films and previews
if __name__=='__main__':
    import os,time;from concurrent.futures import ProcessPoolExecutor,as_completed
    os.makedirs(OUT,exist_ok=True);m,A=sys.argv[1],sys.argv[2:]
    if m=='list':
        for n,P in PC.items():print(n,P['start'],P['T'],P['hit'])
        print(len(PC),sum(P['T'] for P in PC.values()))
    if m=='still':
        with ProcessPoolExecutor(3) as p:S=list(p.map(still,[x.split('@') for x in A]))
        C=3 if len(S)>4 else 2;w=640 if C==3 else 960;I=[cv2.resize(cv2.imread(s),(w,w*9//16),interpolation=cv2.INTER_AREA) for s in S]
        while len(I)%C:I.append(I[0]*0)
        cv2.imwrite(OUT+'/../st.jpg',np.vstack([np.hstack(I[i:i+C]) for i in range(0,len(I),C)]),[1,90])
    if m=='film':
        A=[k for a in A for k in PC if k.startswith(a)] or list(PC);J=[]
        for n in A:
            N=round(PC[n]['T']*24);J+=[(n,a,min(N,a+48)) for a in range(0,N,48)]
        t0=time.time();left={n:sum(j[0]==n for j in J) for n in A}
        with ProcessPoolExecutor(3) as p:
            for r in as_completed([p.submit(film,j) for j in J]):
                n,a=r.result();left[n]-=1
                if not left[n]:
                    L_=sorted(x for x in os.listdir(OUT) if x.startswith(f'part_{n}_'));open(f'{OUT}/{n}.txt','w').write(''.join(f"file '{OUT}/{x}'\n" for x in L_));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{OUT}/{n}.txt','-c','copy',f'{D}/{n}.mp4'],check=True);[os.remove(f'{OUT}/{x}') for x in L_];print(n,round(time.time()-t0),'s',flush=True)

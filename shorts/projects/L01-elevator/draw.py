"""The drawings of repair 1, one look: black sky, white cable, yellow numbers, orange satellites, red for what breaks.  1920x1080, 24 fps.
draw.py SCENE SECONDS [preview seconds ...]   ->  d_SCENE.mp4, or t_SCENE_1.jpg ... with preview seconds.   Moments of the words (seconds in the clip) stand in CUE."""
import sys,cv2,numpy as np,subprocess,math
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080;SC,LEN=sys.argv[1],float(sys.argv[2])
YEL,ORA,RED,WHI,GRE,GRY=(64,214,255),(40,150,255),(64,86,255),(255,255,255),(130,230,140),(150,146,140)   # BGR
ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)));yy,xx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);rg=np.random.default_rng(4)
S0=[(rn.integers(-300,W+900),rn.integers(-300,H+300),rn.uniform(70,235)*rn.random()**1.6,rn.uniform(.6,1.4)) for _ in range(1300)]
VIG=(1-.28*(((xx-W/2)/W)**2+((yy-H/2)/H)**2))[...,None];_f={}
CUE=dict(wire=dict(snap=6.8),formula=dict(a=-.2,b=.4,c=.75),contest=dict(y=.05,t=.55,w=3.85,shut=4.9),**{'pass':dict(by=1.6,you=2.95)},ride=dict(go=.3,end=2.45),list=dict(k=1.2,last=4.15),bars=dict(st=.3,zy=1.1,need=3.0,nt=6.2),bars2=dict(fall=.55),whole=dict(num=.9),flaws=dict(a=1.5),moon=dict(a=.9,b=2.2,c=4.7),result=dict(bag=.0,st=1.35,q=2.75,b=4.15),drop=dict(go=2.3),ask=dict(q=.9),ship=dict(sat=.15,go=1.45,hit=3.95))
for a in sys.argv[3:]:
    if '=' in a:k,v=a.split('=');CUE[SC][k]=float(v)
C=CUE.get(SC,{})
def font(s,w=800):
    if (s,w) not in _f:_f[s,w]=ImageFont.truetype(f'../../.cache/fonts/BarlowCondensed-{w}.ttf',s)
    return _f[s,w]
_t={}
def text(f,s,x,y,size,col=WHI,a=1.,anchor='mm',w=800):
    if a<=0:return
    k=(s,size,w)
    if k not in _t:
        F=font(size,w);b=F.getbbox(s);im=Image.new('L',(int(b[2]+20),int(size*1.35)),0);ImageDraw.Draw(im).text((10,size*.08),s,255,font=F);_t[k]=np.asarray(im).astype('f4')/255
    m=_t[k];h,q=m.shape;x0=int(x-(q/2 if anchor=='mm' else 10 if anchor=='lm' else q-10));y0=int(y-h/2);a0,b0=max(0,x0),max(0,y0);a1,b1=min(W,x0+q),min(H,y0+h)
    if a1<=a0 or b1<=b0:return
    m=m[b0-y0:b1-y0,a0-x0:a1-x0,None]*a;r=f[b0:b1,a0:a1];r[:]=r*(1-m)+m*np.array(col,'f4')
_b=None
def band():                                                                 # a faint Milky Way behind the drawings that are only text, so that no frame is black
    global _b
    if _b is None:
        r=np.random.default_rng(9);z=sum(cv2.resize(r.random((n*9//16+2,n)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*.55**i for i,n in enumerate((6,12,24,48,96)));z=(z-z.min())/(z.max()-z.min());d=(yy-H*.62+(xx-W/2)*.32)/230;_b=(np.exp(-d*d)*(20+34*z))[...,None]*np.array([1.25,.95,.85],'f4')
    return _b
def sky(t,k=1.):
    f=np.zeros((H,W,3),'f4')
    for x,y,b,s in S0:cv2.circle(f,(int((x-t*14)*16),int(y*16)),int(s*16),(b*1.5*k,b*1.5*k,b*1.42*k),-1,cv2.LINE_AA,4)
    return cv2.GaussianBlur(f,(0,0),.7)
def poly(f,P,col=(235,235,235),w=3,glow=1.4,gcol=(150,120,80),a=1.):
    P=[p for p in P if np.isfinite(p[0]+p[1])]
    if len(P)<2:return
    l=np.zeros((H,W),'f4');cv2.polylines(l,[np.int32(np.clip(np.array(P),-3000,5000)*16)],False,1.,int(round(w)),cv2.LINE_AA,4);l*=a;f[:]=f*(1-l[...,None])+l[...,None]*np.array(col,'f4')
    if glow:f+=cv2.GaussianBlur(l,(0,0),8)[...,None]*np.array(gcol,'f4')*glow
def dash(f,p,q,col,w=5,n=26,gap=18,u=1.):
    p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);e=(q-p)/L;i=0
    while i<L*u:
        a=p+e*i;b=p+e*min(i+n,L*u);cv2.line(f,tuple(int(v*16) for v in a),tuple(int(v*16) for v in b),tuple(map(float,col)),w,cv2.LINE_AA,4);i+=n+gap
def dot(f,x,y,s=5.,c=(255,255,255)):
    r=int(s*5)+2;x0,x1,y0,y1=max(0,int(x)-r),min(W,int(x)+r),max(0,int(y)-r),min(H,int(y)+r)
    if x1>x0 and y1>y0:f[y0:y1,x0:x1]+=(np.exp(-((xx[y0:y1,x0:x1]-x)**2+(yy[y0:y1,x0:x1]-y)**2)/(2*s*s))*1.3)[...,None]*np.array(c,'f4')
def sat(f,x,y,vx,vy,k=1.,col=ORA):                                      # an orange satellite with a short tail
    n=math.hypot(vx,vy)+1e-6;e=(vx/n,vy/n)
    for i in range(14):
        q=i/14;cv2.circle(f,(int((x-e[0]*q*70*k)*16),int((y-e[1]*q*70*k)*16)),int(6.5*k*(1-q)*16)+8,tuple(float(c*(1-q)**1.6*.9) for c in col) if i else tuple(map(float,col)),-1,cv2.LINE_AA,4) if i else None
    dot(f,x,y,6.5*k,col);cv2.circle(f,(int(x*16),int(y*16)),int(5*k*16),tuple(map(float,(120,200,255))),-1,cv2.LINE_AA,4)
def disc(path,crop=None,thr=14):
    G=cv2.imread(path)
    if crop:G=G[crop[1]:crop[3],crop[0]:crop[2]]
    g=cv2.cvtColor(G,6);y,x=np.where(cv2.medianBlur(g,9)>thr);return G.astype('f4'),(x.min()+x.max())/2,(y.min()+y.max())/2,(x.max()-x.min())/2-3
_e=None
def earth(f,X,Y,D,glow=1.,rot=0):                                         # rot: degrees, another edge of the disc on top
    global _e
    if _e is None:
        G=cv2.imread('GSFC_20171208_Archive_e002012_orig.jpg');G[:60,:900]=0;g=cv2.cvtColor(G,6);y,x=np.where(cv2.medianBlur(g,9)>14);_e=(np.clip(G.astype('f4')*1.12,0,255),(x.min()+x.max())/2,(y.min()+y.max())/2,(x.max()-x.min())/2-3)
    G,cx,cy,r=_e;k=D/(2*r);R=D/2;s=max(.01,.45/k);key=round(D);B=_t.setdefault(('E',round(s)),None)
    if B is None:B=_t['E',round(s)]=cv2.GaussianBlur(G,(0,0),s)
    q=math.radians(rot);C_,S_=k*math.cos(q),k*math.sin(q);e=cv2.warpAffine(B,np.float32([[C_,-S_,X-cx*C_+cy*S_],[S_,C_,Y-cx*S_-cy*C_]]),(W,H),flags=cv2.INTER_LINEAR);d=np.hypot(xx-X,yy-Y);a=np.clip((R-d)/1.5+.5,0,1)[...,None];f[:]=f*(1-a)+e*a;f+=np.exp(-np.clip(d-R,0,None)/max(3,R*.05))[...,None]*(1-a)*np.array([90,56,22],'f4')*glow
_m=None
def moon(f,X,Y,D):
    global _m
    if _m is None:
        cap=cv2.VideoCapture('c07.mp4');cap.set(1,100);G=cap.read()[1];g=cv2.medianBlur(cv2.cvtColor(G,6),9);y,x=np.where(g>40);r=(x.max()-x.min())/2;_m=(G.astype('f4'),(x.min()+x.max())/2,y.min()+r,r)
    G,cx,cy,r=_m;k=D/(2*r);R=D/2;B=cv2.GaussianBlur(G,(0,0),max(.01,.45/k)) if k<.9 else G;e=cv2.warpAffine(B,np.float32([[k,0,X-cx*k],[0,k,Y-cy*k]]),(W,H));d=np.hypot(xx-X,yy-Y);a=np.clip((R-d)/1.5+.5,0,1)[...,None];f[:]=f*(1-a)+e*a
A=lambda t,a,d=.25:ez((t-a)/d)                                          # fade in at a
# ---------------------------------------------------------------- scenes
def s_wire(t):
    """A steel wire, let down from 80 km; everything to scale: 11.5 pixels are one kilometre"""
    px=11.5;G=1000.;top=G-80*px;f=sky(t*.4,.8);h=(G-yy)/px;f+=np.exp(-np.clip(h,0,None)/7.)[...,None]*np.array([150,84,30],'f4')*(h>0)[...,None]
    r=np.random.default_rng(3);x=np.arange(0,W+1);n=len(x)
    def ridge(peak,hgt,wid,rough,sd):
        q=np.random.default_rng(sd);z=np.zeros(n)
        for o in range(7):z+=np.interp(x,np.linspace(0,W,3*2**o+2),q.random(3*2**o+2))*.55**o
        z=(z-z.min())/(z.max()-z.min());return hgt*np.exp(-np.abs(x-peak)/wid)*(1-rough)+rough*hgt*z*.55
    z=np.maximum(ridge(1380,8.8,150,.32,2),0);z*=8.849/z.max();P=np.concatenate([np.stack([x,G-z*px],1),[[W,H+9],[0,H+9]]]);m=np.zeros((H,W),'f4');cv2.fillPoly(m,[np.int32(P*16)],1.,cv2.LINE_AA,4);zz=np.interp(xx[0],x,z)
    c=np.array([52,44,38],'f4')+(np.clip((h-4.6)/2.6,0,1)*(.55+.45*(np.sin(xx*.11+yy*.23)>-.3)))[...,None]*np.array([150,146,140],'f4');f=f*(1-m[...,None])+c*m[...,None]
    a=C['snap'];u=min(1,max(0,(t-.2)/(a-.2)));u=u*(2-u)*.25+u*.75;km=65*u;X=760;fall=max(0,t-a);d=px*(16*fall**2*.9);y0=top+d;y1=min(G,top+km*px+d)
    if fall:poly(f,[(X,top),(X,top+16)],w=5);y1=min(G,top+65*px+d)
    if y0<G:
        wob=lambda y:X+(18*fall*math.sin((y-y0)/70+fall*5)*max(0,1-(y-y0)/420) if fall else 0);poly(f,[(wob(y),y) for y in np.linspace(y0,y1,120)],w=5,glow=1.6)
    cv2.rectangle(f,(X-70,int(top-14)),(X+70,int(top)),(190.,190.,190.),-1)
    if fall and fall<.5:dot(f,X,top+16,26*(1-fall*1.7)+2,(150,210,255))
    col=RED if fall else YEL;yt=min(G-150,top+65*px) if fall else max(top+70,min(G-150,top+km*px));text(f,f'{int(round(km))} km',X-60,yt-10,170 if fall else 130,col,anchor='rm')
    if fall:text(f,'BREAKS UNDER ITS OWN WEIGHT',X+70,top+58,76,RED,A(t,a+.35),'lm')
    text(f,'MOUNT EVEREST',1380,G-8.85*px-46,56,WHI,A(t,.3));text(f,'STEEL WIRE',X+60,top+150,64,WHI,A(t,.3)*(1-A(t,a,.1)),'lm');text(f,'TRUE HEIGHTS',1770,60,48,GRY,A(t,.3));return f
def s_formula(t):
    """the three numbers that go into the calculation (the formula itself stands in the description)"""
    f=sky(t,.6)+band();text(f,'WHAT GOES INTO THE CALCULATION',960,190,72,GRY,A(t,-.2));R=[('STEEL WIRE','5 GPa   ·   7,900 kg/m³',C['a']),('HEIGHT OF THE SATELLITE','35,786 km',C['b']),('WEIGHT AT THE BOTTOM','1 kg',C['c'])]
    for i,(l,v,a) in enumerate(R):text(f,l,900,400+i*170,76,WHI,A(t,a),'rm',600);text(f,v,970,400+i*170,106,YEL,A(t,a),'lm')
    return f
def s_contest(t):
    """NASA's Strong Tether Challenge: nasa.gov centennial-challenges/winners; arxiv.org/pdf/1810.03426"""
    f=sky(t,.6)+band();h='NASA CONTEST FOR A STRONGER CABLE';text(f,h,960,170,84,GRY,A(t,-.2));q=A(t,C['shut'],.45)
    if q>0:w=font(84,800).getlength(h);cv2.line(f,(int(960-w/2-24),174),(int(960-w/2-24+(w+48)*q),174),tuple(map(float,RED)),9,cv2.LINE_AA)
    rows(f,[('YEARS','2005 TO 2011',WHI,C['y']),('TEAMS','MORE THAN 10',WHI,C['t']),('WINNERS','0',RED,C['w'])],400,1520,410,190,132,t);return f
def rows(f,R,x0,x1,y,dy,s=104,t=0):
    for i,(l,v,c,a) in enumerate(R):
        q=A(t,a);text(f,l,x0,y+i*dy,s-14,WHI,q,'lm',600);text(f,v,x1,y+i*dy,s+8,c,q,'rm')
        if i:cv2.line(f,(x0,int(y+i*dy-dy/2)),(int(x0+(x1-x0)*A(t,a-.05,.4)),int(y+i*dy-dy/2)),(70.,66.,62.),2,cv2.LINE_AA)
def s_list(t):
    f=sky(t,.6)+band();text(f,'CABLE TO HOLD 1 kg',960,150,72,GRY,A(t,0));k=C['k'];rows(f,[('STEEL','100,000 SUNS',RED,.15),('KEVLAR','13,000,000 tonnes',RED,.55),('ZYLON','18,000 tonnes',ORA,.95),('ONE MORE','8 kg',GRE,C['last'])],330,1590,330,165,112,t)
    q=A(t,k)*(1-A(t,C['last'],.1));text(f,'ONE MORE',330,825,98,WHI,q,'lm',600);text(f,'?',1590,825,120,GRE,q*(.65+.35*math.sin(t*7)),'rm');return f
def bars(f,B,need,t,na,inside=False):
    x0,x1=560,1640;K=(x1-x0)/100.;y=290
    for i,(l,v,c,a,ghost,lab) in enumerate(B):
        yc=y+i*205;q=A(t,a,.6);text(f,l,x0-40,yc,72,WHI,A(t,a),'rm',600);w=int(x0+v*K*q)
        if ghost:
            if q>0:cv2.rectangle(f,(x0,yc-46),(max(x0+4,w),yc+46),tuple(c_*.22 for c_ in c),-1);[dash(f,p,r,c,4,18,12) for p,r in(((x0,yc-46),(w,yc-46)),((x0,yc+46),(w,yc+46)),((w,yc-46),(w,yc+46))) if w>x0+30]
        elif q>0:cv2.rectangle(f,(x0,yc-46),(max(x0+4,w),yc+46),tuple(map(float,c)),-1)
        if inside and i==2:text(f,lab,w-22,yc,88,(20.,20.,24.),1,'rm')
        else:text(f,lab,w+28,yc,96,c,A(t,a+.2),'lm')
    cv2.line(f,(x0,190),(x0,800),(120.,116.,110.),3,cv2.LINE_AA);X=int(x0+need*K);q=A(t,na,.5)
    if q>0:dash(f,(X,195),(X,800),YEL,7,30,16,q);text(f,'NEEDED: AT LEAST 50',X,855,84,YEL,q)
def s_bars(t):
    f=sky(t,.6)+band();text(f,'PULLING STRENGTH, IN GIGAPASCALS',960,95,60,GRY,A(t,0));bars(f,[('STEEL',5,WHI,C['st'],0,'5'),('ZYLON',5.8,ORA,C['zy'],0,'5.8'),('NANOTUBE',100,GRE,C['nt'],1,'100')],50,t,C['need']);text(f,'ON PAPER',520,290+410+62,50,GRE,A(t,C['nt']),'rm',600);return f
def s_bars2(t):
    f=sky(t,.6)+band();text(f,'PULLING STRENGTH, IN GIGAPASCALS',960,95,60,GRY);u=ez((t-C['fall'])/.55);v=100-60*u;c=tuple(GRE[i]*(1-u)+RED[i]*u for i in range(3))
    bars(f,[('STEEL',5,WHI,-9,0,'5'),('ZYLON',5.8,ORA,-9,0,'5.8'),('NANOTUBE',v,c,-9,u==0,str(int(round(v))))],50,t,-9,u>0)
    text(f,'60 % WEAKER',1385,700,84,RED,A(t,C['fall']+.4))
    x=int(560+1000*1.08)
    if u>0:[dash(f,p,r,(90,150,96),4,18,12) for p,r in(((560+int(v*10.8),700-46),(x,654)),((560+int(v*10.8),746),(x,746)),((x,654),(x,746)))]
    text(f,'ONE WRONG ATOM' if u>0 else 'ON PAPER',520,762,50,c,1,'rm',600);return f
def wholeview(t,z):
    """z 1: the view of the other drawings, z 0: all of the 100,000 km"""
    px=.0149*(1-z)+.02354*z;D=12742*px;X=150+(250-150)*z;return px,D,X
def s_whole(t,flaws=False):
    z=0 if flaws else 1-ez((t-.05)/.95);px,D,X=wholeview(t,z);Y=560;f=sky(t*(1+0),1.);earth(f,X,Y,D);top=X+D/2;end=top+100000*px;S=top+35786*px;poly(f,[(top-2,Y),(min(end,W+60),Y)]);dot(f,S,Y,6)
    if end<W+30:cv2.rectangle(f,(int(end-13),int(Y-26)),(int(end+13),int(Y+26)),(200.,200.,205.),-1)
    if flaws:
        r=np.random.default_rng(12);P=sorted(r.random(17));T=C['a']+np.linspace(0,1.7,17)[r.permutation(17)]
        for p,q in zip(P,T):
            if t>q:x=top+20+p*(end-top-60);b=1+2.2*max(0,1-(t-q)/.3);dot(f,x,Y,8*b**.5,RED);cv2.circle(f,(int(x),Y),6,tuple(map(float,RED)),-1,cv2.LINE_AA)
        text(f,'EVERY RED DOT: ONE MISTAKE',(top+end)/2,Y+130,72,RED,A(t,C['a']+.9))
    else:
        q=A(t,C.get('num',1.3));text(f,'100,000 km',(top+end)/2,Y-130,190,YEL,q)
        if q>0:cv2.line(f,(int(top+4),Y+70),(int(top+4+(end-top-8)*q),Y+70),tuple(map(float,YEL)),4,cv2.LINE_AA);[cv2.line(f,(int(x),Y+52),(int(x),Y+88),tuple(map(float,YEL)),4,cv2.LINE_AA) for x in((top+4,end-4) if q>.98 else(top+4,))]
        text(f,'TRUE SCALE',(top+end)/2,Y+140,56,WHI,q)
    return f
def s_layer(t):
    """Low orbits seen from the side: every satellite crosses the line of the cable, twice on every lap"""
    u=ez(t/LEN);D,X,Y=900+260*u,120-40*u,640.;R=D/2;px=D/12742.;f=sky(t);earth(f,X,Y,D);top=X+R;N=15;q=np.random.default_rng(21);h=np.sort(q.uniform(400,1750,N))[q.permutation(N)];h[0]=400;ph=q.uniform(-1.6,1.6,N)-np.linspace(0,3.4,N);sg=np.where(np.arange(N)%2,1,-1);w=.42*(6778/(6378+h))**1.5*1.15;hit=0
    ring=np.exp(-((np.hypot(xx-X,yy-Y)-R-400*px)/1.4)**2)*A(t,.4)*(1-A(t,5.)*.6);f+=ring[...,None]*np.array(GRY,'f4')*.8
    a=ph*sg+sg*w*t*1.;flash=0;pts=[]
    for i in range(N):
        an=(sg[i]*(w[i]*2.1*t)+ph[i]*2+math.pi)%(2*math.pi)-math.pi;r=R+h[i]*px;x,y=X+r*math.cos(an),Y+r*math.sin(an);dt=an/(w[i]*2.1)*sg[i]                # seconds since the crossing
        if 0<=dt<.45:flash=max(flash,1-dt/.45);hit=x if flash==1-dt/.45 else hit
        pts.append((x,y,-math.sin(an)*sg[i],math.cos(an)*sg[i],h[i]))
    c=np.array((235,235,235),'f4')*(1-flash)+np.array(RED,'f4')*flash;poly(f,[(top-2,Y),(W+60,Y)],tuple(c),4+4*flash,1.4+1.2*flash,tuple(np.array((150,120,80))*(1-flash)+np.array((60,60,230))*flash))
    if flash:dot(f,hit,Y,20*flash+2,(70,110,255))
    for x,y,vx,vy,_ in pts:sat(f,x,y,vx,vy,1.15)
    return f
def s_ship(t):
    """The ship pulls the lower end aside, the bend runs up the cable, the satellite passes where the cable was.  Not to scale"""
    G=900.;f=sky(t*.4,.9);h=G-yy;f+=(np.exp(-np.clip(h,0,None)/170)*(h>0))[...,None]*np.array([120,70,28],'f4');m=(h<=0)[...,None];w=np.sin(xx*.012+t*1.1+yy*.05)*np.sin(xx*.031-t*.8+yy*.11);f=f*(1-m)+m*(np.array([92,62,30],'f4')*(1-.45*np.clip(-h/180,0,1))[...,None]+(np.clip(w,0,1)**3*26)[...,None])
    g=C['go'];X0=1160.;sh=lambda q:-450*ez((q-g)/2.5);v=620.;Yg=G-120
    P=[(X0+sh(t-(Yg-y)/v*.95),y) for y in np.linspace(Yg,-20,90)];xs=X0+sh(t);old=A(t,g+.5,.6)
    if old>0:
        for y in range(-10,int(Yg),44):cv2.line(f,(int(X0),y),(int(X0),y+22),(110.*old+20,106.*old+20,100.*old+20),3,cv2.LINE_AA)
    poly(f,P,w=6,glow=1.6);s=C['sat'];p=C['hit']                                               # on a collision course the bearing stays the same and only the size grows
    if s<t<p:q=(t-s)/(p-s);k=.35+1.1*q**3;dot(f,X0,330,7*k,ORA);cv2.circle(f,(int(X0),330),int(6*k*16)//16+1,tuple(map(float,(120,200,255))),-1,cv2.LINE_AA)
    elif t>=p:u=t-p;sat(f,X0+1500*u**1.15,330-760*u**1.15,.89,-.45,1.45+5*u)
    ri=A(t,s-.1,.3)*(1-A(t,p+.05,.3))
    if ri>0:
        rr=int(46+7*math.sin(t*9));l=np.zeros((H,W),'f4');cv2.circle(l,(int(X0),330),rr,1.,6,cv2.LINE_AA);f[:]=f*(1-l[...,None]*ri)+l[...,None]*ri*np.array(ORA,'f4');text(f,'SATELLITE COMING',X0+85,330,76,ORA,ri,'lm')
    x=xs;hull=np.array([(-230,0),(210,0),(262,-62),(120,-62),(120,-50),(-236,-50)])+[x,G+16];cv2.fillPoly(f,[np.int32(hull*16)],(70.,60.,150.),cv2.LINE_AA,4);cv2.rectangle(f,(int(x-205),int(G-126)),(int(x-105),int(G-34)),(228.,230.,232.),-1);cv2.rectangle(f,(int(x-190),int(G-158)),(int(x-125),int(G-126)),(205.,208.,212.),-1)
    for i in range(4):cv2.rectangle(f,(int(x-197+i*23),int(G-112)),(int(x-183+i*23),int(G-98)),(70.,56.,40.),-1)
    cv2.rectangle(f,(int(x-34),int(G-62)),(int(x+34),int(G-34)),(180.,184.,190.),-1);cv2.fillPoly(f,[np.int32((np.array([(-26,-62),(26,-62),(5,-122),(-5,-122)])+[x,G])*16)],(200.,204.,210.),cv2.LINE_AA,4)
    text(f,'NOT TO SCALE',1770,60,48,GRY,A(t,.3));return f
def s_moon(t):
    px=1650/384400.;Xe,Y=130.,560.;Xm=Xe+384400*px;De,Dm=12742*px,3474.8*px;f=sky(t)+band();earth(f,Xe,Y,De,.8);moon(f,Xm,Y,Dm);e=Xe+42164*px;b=C['b'];u=ez((t-b)/(max(.6,C['c']-b-.2)));x1=Xm-Dm/2
    if t>b:poly(f,[(x1-(x1-e)*u,Y),(x1,Y)],w=4);dot(f,x1-(x1-e)*u,Y,7,(255,255,255))
    text(f,'EARTH',Xe,Y+80,64,WHI,A(t,.1));text(f,'MOON',Xm,Y+80,64,WHI,A(t,.1));q=A(t,C['a']);text(f,'FIXED TO THE MOON',1880,Y-150,76,YEL,q,'rm')
    if q>0:poly(f,[(Xm,Y-105),(Xm,Y-105+82*q)],YEL,5,0);cv2.fillPoly(f,[np.int32([(Xm-15,Y-42),(Xm+15,Y-42),(Xm,Y-16)])],tuple(map(float,YEL)),cv2.LINE_AA) if q>.95 else None
    q=A(t,C['c'])
    if q>0:
        poly(f,[(e,Y+190),(e,Y+190-165*q)],ORA,5,0);cv2.fillPoly(f,[np.int32([(e-15,Y+42),(e+15,Y+42),(e,Y+16)])],tuple(map(float,ORA)),cv2.LINE_AA);text(f,'A ROCKET REACHES THIS END',e-20,Y+240,80,ORA,q,'lm')
    text(f,'TRUE SCALE',960,Y+400,56,WHI,A(t,.3));return f
ROT=235
def bag(f,X,yb,s=1.):
    P=np.array([(-92,0),(92,0),(100,-215),(-100,-215)])*s+[X,yb];cv2.fillPoly(f,[np.int32(P*16)],(120.,168.,206.),cv2.LINE_AA,4);cv2.rectangle(f,(int(X-104*s),int(yb-250*s)),(int(X+104*s),int(yb-205*s)),(96.,142.,180.),-1);text(f,'SUGAR',X,yb-125*s,round(62*s),(40,52,70));text(f,'1 kg',X,yb-60*s,round(84*s),(40,52,70))
def horn(f,X,y1,w0,w1,p=2.6,glow=1.):
    """a steel cable that gets wider upwards; w0 below at y1, w1 at the upper edge of the frame"""
    u=np.clip((y1-yy)/y1,0,1);hw=(w0+(w1-w0)*u**p)/2;s=(xx-X)/hw;c=(np.clip(hw-np.abs(xx-X)+.5,0,1)*(yy<y1))[...,None];v=(120+118*np.clip(np.cos(np.arcsin(np.clip(s,-1,1))+.6),0,1))[...,None]*np.array([1.,1.,.985],'f4')
    f+=cv2.GaussianBlur(c[...,0],(0,0),9)[...,None]*np.array((150,120,80),'f4')*.55*glow;f[:]=f*(1-c)+v*c
def s_result(t):
    """the same bag of sugar on the same steel cable, on the Earth and on the Moon; Earth and Moon in their true sizes to each other"""
    f=sky(t,.75);G,R=808.,1500.;L,Q=250.,1670.;a=f.copy();earth(a,L,G+R,2*R,.8,ROT);b=f.copy();moon(b,Q,G+R*.2727,2*R*.2727);k=1-.5*ez((t-C['q'])/.5)+.38*ez((t-C['b']-.25)/.5);d=260*(1-ez((t-C['bag'])/.95))
    yb=G-62-d
    for g,X,w in((a,L,104.),(b,Q,15.)):horn(g,X,yb-248,6.,w);bag(g,X,yb)
    f=np.where((xx<960)[...,None],a*k,b);cv2.line(f,(960,110),(960,770),(74.,70.,66.),2,cv2.LINE_AA);text(f,'NOT TO SCALE',960,60,48,GRY,1);q=A(t,C['st'])
    text(f,'STEEL CABLE',L+74,150,64,(225*k,225*k,225*k),q,'lm',600);text(f,'STEEL CABLE',Q-34,150,64,(225,225,225),q,'rm',600)
    text(f,'ON EARTH',664,400,88,tuple(255*k for _ in range(3)),A(t,.15));text(f,'100,000 SUNS',664,526,100,tuple(c*(.45+.55*(k*2-1)) for c in RED),A(t,.5));text(f,'ON THE MOON',1256,400,88,WHI,A(t,.15))
    text(f,'?',1256,540,170,GRE,A(t,C['q'])*(1-A(t,C['b'],.12))*(.7+.3*math.sin(t*7)));text(f,'8 tonnes',1256,540,164,GRE,A(t,C['b'],.2));return f
def s_stars(t):return sky(t,1.)+band()
def s_ask(t):
    """One kilogram of sugar at the end of the cable, the satellite above.  Not to scale"""
    f=sky(t*.4,1.);G=1010.;h=G-yy;f+=(np.exp(-np.clip(h,0,None)/150)*(h>0))[...,None]*np.array([120,70,28],'f4');m=(h<=0)[...,None];f=f*(1-m)+m*np.array([70,56,38],'f4')
    X=620.;poly(f,[(X,120),(X,640)],w=7,glow=1.6);cv2.rectangle(f,(int(X-34),86),(int(X+34),134),(205.,208.,212.),-1)
    for d in(-1,1):cv2.rectangle(f,(int(X+d*92-50),92),(int(X+d*92+50),128),(150.,96.,52.),-1)
    text(f,'SATELLITE',X+190,110,64,WHI,1,'lm',600)
    bag=np.array([(-92,0),(92,0),(100,-215),(-100,-215)])+[X,G-90];cv2.fillPoly(f,[np.int32(bag*16)],(120.,168.,206.),cv2.LINE_AA,4);cv2.rectangle(f,(int(X-104),int(G-90-250)),(int(X+104),int(G-90-205)),(96.,142.,180.),-1);poly(f,[(X,640),(X,G-90-250)],(200,204,210),7,0)
    text(f,'SUGAR',X,G-90-125,62,(40,52,70));text(f,'1 kg',X,G-90-60,84,(40,52,70))
    q=A(t,C['q'],.3);text(f,'HOW HEAVY MUST',1290,470,120,YEL,q);text(f,'THIS CABLE BE?',1290,600,120,YEL,q)
    if q>0:poly(f,[(890,535),(890-(890-X-40)*q,535)],YEL,6,0);cv2.fillPoly(f,[np.int32([(X+52,517),(X+52,553),(X+22,535)])],tuple(map(float,YEL)),cv2.LINE_AA) if q>.95 else None
    text(f,'NOT TO SCALE',1770,60,48,GRY,1);return f
def s_drop(t):
    """400 km up: the station flies past and stays up, what is let go at the cable falls.  Heights to scale"""
    R=3400.;px=R/6371.;X=960.;Y=790+R;hh=400*px;f=sky(t,.9);earth(f,X,Y,2*R,1.);mm=np.clip((R-np.hypot(xx-X,yy-Y))/3,0,1)[...,None];f*=1-.38*mm;yc=Y-R-hh;an=lambda u:(t-1.6)*.17+u
    ring=np.exp(-((np.hypot(xx-X,yy-Y)-R-hh)/1.5)**2)*.55;f+=ring[...,None]*np.array(ORA,'f4');poly(f,[(X,-20),(X,Y-R+4)],w=6,glow=1.4)
    b=an(0);x,y=X+(R+hh)*math.sin(b),Y-(R+hh)*math.cos(b);sat(f,x,y,math.cos(b),math.sin(b),2.2);text(f,'SPACE STATION: FLIES, STAYS UP',1390,yc-120,64,ORA,A(t,.5))
    cv2.rectangle(f,(int(X-26),int(yc-34)),(int(X+26),int(yc+30)),(235.,235.,235.),-1);cv2.rectangle(f,(int(X-15),int(yc-22)),(int(X+15),int(yc+2)),(120.,84.,40.),-1)
    u=max(0,t-C['go']);d=min(hh-6,115*u*u*.62);x=X-62
    if u>0:
        for i in range(12):q=max(0,d-i*9);cv2.circle(f,(int(x*16),int((yc+q)*16)),int((8-i*.55)*16),tuple(c*(1-i/12)**1.4 for c in RED),-1,cv2.LINE_AA,4) if d>i*9 else None
        cv2.circle(f,(int(x*16),int((yc+d)*16)),int(11*16),tuple(map(float,RED)),-1,cv2.LINE_AA,4)
    text(f,'YOU: STRAIGHT DOWN',840,yc+70,76,RED,A(t,C['go']+.2),'rm');text(f,'400 km UP, TRUE SCALE',200,1010,52,WHI,1.,'lm',600);return f
def s_pass(t):
    """400 km up: the station flies past at 28,000 km/h and that keeps it up, the cabin on the cable only stands there.  Heights to scale, the real Earth"""
    R=3400.;px=R/6371.;X=960.;Y=790+R;hh=400*px;f=sky(t,.9);earth(f,X,Y,2*R,1.,300);mm=np.clip((R-np.hypot(xx-X,yy-Y))/3,0,1)[...,None];f*=1-.2*mm;yc=Y-R-hh;b=(t-C['by'])*.17
    ring=np.exp(-((np.hypot(xx-X,yy-Y)-R-hh)/1.5)**2)*.55;f+=ring[...,None]*np.array(ORA,'f4');poly(f,[(X,-20),(X,Y-R+4)],w=6,glow=1.4);x,y=X+(R+hh)*math.sin(b),Y-(R+hh)*math.cos(b);sat(f,x,y,math.cos(b),math.sin(b),2.6)
    text(f,'SPACE STATION',1420,yc-205,72,ORA,A(t,.1));text(f,'28,000 km/h',1420,yc-105,118,ORA,A(t,.1))
    cv2.rectangle(f,(int(X-28),int(yc-40)),(int(X+28),int(yc+40)),(235.,235.,235.),-1);cv2.rectangle(f,(int(X-28),int(yc-22)),(int(X+28),int(yc+4)),(64.,48.,36.),-1)
    text(f,'YOU',850,yc-40,118,YEL,A(t,C['you']),'rm');text(f,'JUST VERY HIGH UP',850,yc+62,72,YEL,A(t,C['you']),'rm');text(f,'400 km UP, TRUE SCALE',110,1010,52,WHI,1.,'lm',600);return f
def s_ride(t):
    """200 km/h: seven and a half days from the ground to the station; distances to scale"""
    px,D,X,Y=.02354,300.,250.,640.;f=sky(t);earth(f,X,Y,D);top=X+D/2;S=top+35786*px;u=min(1.,max(0.,(t-C['go'])/(C['end']-C['go'])));x=top+34+(S-34-44-top)*u;poly(f,[(top-2,Y),(W+60,Y)]);poly(f,[(top,Y),(x,Y)],YEL,7,1.,(30,110,150))
    for d in range(1,8):
        q=top+(S-top)*d/7.5;g=x>q-4;cv2.line(f,(int(q),int(Y+26)),(int(q),int(Y+52)),tuple(map(float,YEL if g else (110,106,100))),4,cv2.LINE_AA);text(f,str(d),q,Y+92,64,YEL if g else (130,126,120),1,w=600)
    for d in(-1,1):cv2.rectangle(f,(int(S-20),int(Y+d*64-42)),(int(S+20),int(Y+d*64+42)),(150.,96.,52.),-1)
    cv2.rectangle(f,(int(S-22),int(Y-24)),(int(S+22),int(Y+24)),(215.,218.,222.),-1);text(f,'STATION',S+44,Y-66,64,WHI,1,'lm')
    cv2.ellipse(f,(int(x-22),int(Y)),(20,19),0,90,270,(240.,240.,240.),-1,cv2.LINE_AA);cv2.ellipse(f,(int(x+22),int(Y)),(20,19),0,-90,90,(240.,240.,240.),-1,cv2.LINE_AA);cv2.rectangle(f,(int(x-22),int(Y-19)),(int(x+22),int(Y+19)),(240.,240.,240.),-1);cv2.rectangle(f,(int(x-6),int(Y-19)),(int(x+16),int(Y+19)),(60.,46.,36.),-1)
    text(f,f'{7.5*u:.1f} DAYS',(top+S)/2,Y-235,210,YEL);text(f,'AT 200 km/h, TRUE SCALE',(top+S)/2,Y+210,56,WHI,1,w=600);return f
SCN={'flaws':lambda t:s_whole(t,True)};fn=SCN.get(SC) or globals()['s_'+SC]
def frame(t):return np.clip(fn(t)*VIG+4+rg.normal(0,3.4,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None],0,255).astype('u1')
T=[a for a in sys.argv[3:] if '=' not in a]
if T:
    for i,a in enumerate(T):cv2.imwrite(f'/tmp/claude-0/s/550954152888/scratchpad/t_{SC}_{i+1}.jpg',frame(float(a)))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f'd_{SC}.mp4'],stdin=subprocess.PIPE)
    for i in range(int(LEN*24)+6):p.stdin.write(frame(i/24).tobytes())
    p.stdin.close();p.wait()

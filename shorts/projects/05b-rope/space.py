"""The drawings of this film, all true to scale, on a real picture of the Earth (GOES-16, disc.py).   space.py SCENE SECONDS [preview seconds ...]
down : Earth, satellite and the 36,000 km between them; the cable is let down          (thickness of the line and size of the satellite not to scale)
wire : a steel wire hung up 65 km above the ground, Mount Everest beside it, true heights
grow : width of the cable against the Earth while the height runs from 4,500 to 5,700 km     (calc.py: 2 mm at the ground)
solar: width of the cable against the orbits of the planets, 18,800 to 36,000 km"""
import sys,cv2,numpy as np,subprocess,math;sys.path.insert(0,'../../tools')
import compose as C0,calc
from ropelib import *
SC,LEN=sys.argv[1],float(sys.argv[2]);PRE=[float(x) for x in sys.argv[3:]];W,H=1080,1920;yy,xx=np.mgrid[0:H,0:W].astype('f4')
ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)));YEL,WHI,RED,GRY=(255,214,64),(255,255,255),(255,86,64),(196,202,212)
rn=np.random.default_rng(5);ST=[(rn.uniform(-60,W+60),rn.uniform(-60,H+60),rn.uniform(60,235)*rn.random()**1.7,rn.uniform(.6,1.5)) for _ in range(620)]
def stars(t,k=1.):
    f=np.zeros((H,W,3),'f4')
    for x,y,b,s in ST:cv2.circle(f,(int((x-t*5)*16),int(y*16)),int(s*16),(b*1.5*k,b*1.5*k,b*1.42*k),-1,cv2.LINE_AA,4)
    return cv2.GaussianBlur(f,(0,0),.7)
def txt(f,s,x,y,size,col,a=1.,w=900,wt=800):
    if a>0:C0.paste(f,C0.text_layer(((s,col),),size,wt,w),x,y,1,a)
_D=cv2.imread('disc/full.png');_r=5424/2-9;_c={}
def earth(f,X,Y,D,rot=0,glow=1.,bri=1.1):
    """the real disc; rot in degrees against the clock"""
    k=D/(2*_r);key=round(math.log2(max(1,1/k)))
    if key not in _c:_c[key]=cv2.resize(_D,None,fx=.5**key,fy=.5**key,interpolation=cv2.INTER_AREA).astype('f4')*bri if key else _D.astype('f4')*bri
    B=_c[key];q=k*2**key;h=B.shape[0]/2;a=math.radians(-rot);c,s=q*math.cos(a),q*math.sin(a);e=cv2.warpAffine(B,np.float32([[c,-s,X-h*c+h*s],[s,c,Y-h*s-h*c]]),(W,H),flags=cv2.INTER_LINEAR);R=D/2
    d=np.hypot(xx-X,yy-Y);m=np.clip((R-d)/1.5+.5,0,1)[...,None];f[:]=f*(1-m)+np.minimum(e,255)*m;f+=np.exp(-np.clip(d-R,0,None)/max(2.5,R*.045))[...,None]*(1-m)*np.array([104,64,24],'f4')*glow
def line(f,x0,y0,x1,y1,w=5,col=(238,238,238),glow=1.3):
    l=np.zeros((H,W),'f4');cv2.line(l,(int(x0*16),int(y0*16)),(int(x1*16),int(y1*16)),1.,w,cv2.LINE_AA,4);f[:]=f*(1-l[...,None])+l[...,None]*np.array(col,'f4');f+=cv2.GaussianBlur(l,(0,0),9)[...,None]*np.array([150,120,80],'f4')*glow
def spot(f,x,y,s,c):f+=(np.exp(-((xx-x)**2+(yy-y)**2)/(2*s*s))*1.3)[...,None]*np.array(c,'f4')
def satellite(f,x,y,k=1.):
    """a small satellite: gold body, two blue wings, a dish that looks at the Earth"""
    q=4;n=int(340*k);w,h=n*q,int(n*.62)*q;im=np.zeros((h,w,4),'f4');u=w/340.;cx,cy=w/2,h*.42
    def box(x0,y0,x1,y1,c,t=-1):cv2.rectangle(im,(int(cx+x0*u),int(cy+y0*u)),(int(cx+x1*u),int(cy+y1*u)),(*map(float,c),255.),t if t<0 else max(1,int(t*u)),cv2.LINE_AA)
    for s in(-1,1):
        a,b=sorted((s*38,s*156));box(min(s*22,s*38),-3,max(s*22,s*38),3,(190,196,200));box(a,-27,b,27,(150,84,30));box(a,-27,b,-4,(176,104,42))
        for i in range(1,6):xg=a+(b-a)*i/6;box(xg-1,-27,xg+1,27,(214,190,160))
        box(a,-1,b,1,(214,190,160));box(a,-27,b,27,(220,214,206),2)
    box(-23,-36,23,36,(70,170,226));box(-23,-36,-6,36,(120,208,250));box(8,-36,23,36,(40,118,176));box(-23,-36,23,36,(150,214,240),1.5);cv2.ellipse(im,(int(cx),int(cy+46*u)),(int(26*u),int(11*u)),0,180,360,(228.,232.,236.,255.),-1,cv2.LINE_AA);box(-2,36,2,58,(220,224,228))
    im[...,:3]*=im[...,3:]/255;s=cv2.resize(im,(w//q,h//q),interpolation=cv2.INTER_AREA);X,Y=int(x-s.shape[1]/2),int(y-s.shape[0]*.42);r=f[Y:Y+s.shape[0],X:X+s.shape[1]];r[:]=r*(1-s[...,3:]/255)+s[...,:3]
# ------------------------------------------------------------------ one cable, width w, seen from the side
WI=[]
for ring,nn in((0,1),(2,6),(4,12),(6,18)):WI+=[(ring/7,a*2*np.pi/nn,(0 if nn==1 else 1+.0*ring),.985/7) for a in range(nn)]
WI=[w for w in WI if w[0]>.5]
def cable(f,X,w,scroll,light=(-.66,-.16,.73,2.3,.42,.50,1.25),q=2,dark=None):
    """6 strands of 37 wires; scroll in pixels: the camera rises and the cable runs down through the picture"""
    d=w*q;rs=d/6*.985;LR=6.5*d;LW=.55*LR;m=max(60,int(H*q/(d*.035)));m=min(m,420);y=np.linspace(-.02*H*q,1.02*H*q,m);s=(y-scroll*q);L=[]
    for k in range(6):
        ph=2*np.pi*s/LR+k*np.pi/3;cx,cz=d/3*np.cos(ph),d/3*np.sin(ph)
        R=np.array([a[0] for a in WI])[:,None]*rs;A=np.array([a[1] for a in WI])[:,None];ps=-2*np.pi*s[None]/LW+A+ph;x=cx+R*np.cos(ps);z=cz+R*np.sin(ps)
        rad=np.hypot(x,z)/(d/2);loc=np.array([a[0] for a in WI])[:,None];ao=np.clip((rad-.50)/.40,.06,1)**1.1*np.clip((loc-.35)/.5,.1,1)
        L.append(segs(X*q+x,np.broadcast_to(y,x.shape),z,np.array([a[3] for a in WI])[:,None]*rs,ao,k*31+np.arange(len(WI)),s[None]))
    L=np.concatenate(L);keep=np.minimum(L[:,2],L[:,6])<d*.3;o=small(draw(L[keep],W*q,H*q,light),q);u=np.clip((xx-X)/(w/2),-1,1);lam=np.clip(.30+.85*np.clip(np.cos(np.arcsin(u)+.55),0,1),0,1.1)[...,None]                       # the whole cable is round: bright on the left, dark on the right
    f[:]=f*(1-o[...,3:])+o[...,:3]*255*lam*(1 if dark is None else dark)
def ring(f,X,Y,a,til,col,w,al=1.):
    l=np.zeros((H,W),'f4');cv2.ellipse(l,(int(X*16),int(Y*16)),(int(a*16),int(a*til*16)),0,0,360,1.,w,cv2.LINE_AA,4);f+=(l*al)[...,None]*np.array(col,'f4')+cv2.GaussianBlur(l,(0,0),6)[...,None]*np.array(col,'f4')*.55*al
# ------------------------------------------------------------------ scenes
def s_down(t):
    px=.0330;X=640.;top=1412.;D=12742*px;y0=top-35786*px;f=stars(t,.9);earth(f,X,top+D/2,D,90);u=.5*min(1,max(0,(t-.06)/2.45))+.5*ez((t-.06)/2.45);y=y0+36+(top-y0-34)*u;line(f,X,y0+30,X,y,5);spot(f,X,y,7,(255,235,200));satellite(f,X,y0,.92)
    a=ez((t-.05)/.25);x=X-205
    for v in(y0+8,top-2):cv2.line(f,(int(x-22),int(v)),(int(x+22),int(v)),tuple(float(c)*a for c in YEL[::-1]),4,cv2.LINE_AA)
    cv2.line(f,(int(x),int(y0+8)),(int(x),int(top-2)),tuple(float(c)*a for c in YEL[::-1]),3,cv2.LINE_AA);b=ez((t-.60)/.2);txt(f,'36,000 km',x-178,770,104,YEL,b,330);txt(f,'TRUE SCALE',x-178,858,58,WHI,b,330,600);return f
SNAP=2.527                                                                   # 12.11 s in the film, the shot begins at 9.583
PK=772.
def s_wire(t):
    px=15.4;G=1240.;top=G-65*px;f=stars(t*.5,.9);h=(G-yy)/px
    f+=(np.exp(-np.clip(h,0,None)/6.5)*(h>-1))[...,None]*np.array([214,158,96],'f4')+(np.exp(-np.clip(h,0,None)/17.)*(h>-1))[...,None]*np.array([104,44,10],'f4')
    x=np.arange(W+1);n=len(x)
    def ridge(sd,hg,o0=3,rough=.56):
        q=np.random.default_rng(sd);z=sum(np.interp(x,np.linspace(0,W,o0*2**o+2),q.random(o0*2**o+2))*rough**o for o in range(8));z=(z-z.min())/(z.max()-z.min());return z*hg
    for base,hg,sd,c0 in((0,4.6,11,(128,104,80)),(0,0,2,(92,78,66))):
        z=ridge(sd,hg)+1.2
        if not hg:
            pk=PK;z=ridge(4,2.6)+2.2;q=np.clip(1-np.abs(x-pk)/np.where(x<pk,205,235),0,1);z=np.maximum(z,0)+q**1.25*6.2+ridge(21,.9,9)*q**.5;z*=8.849/z.max()
        P=np.concatenate([np.stack([x,G-z*px],1),[[W,H+9],[0,H+9]]]);m=np.zeros((H,W),'f4');cv2.fillPoly(m,[np.int32(P*16)],1.,cv2.LINE_AA,4);c=np.ones((H,W,1),'f4')*np.array(c0,'f4');zz=np.interp(xx[0],x,z)
        if not hg:
            sl=np.gradient(np.convolve(np.pad(zz,12,mode='edge'),np.hanning(25)/np.hanning(25).sum(),'same')[12:-12])*px;q2=np.sin((xx-PK)*.10*np.sign(PK-xx)+(yy-G)*.16+1.7*np.sin(yy*.045+xx*.02));lit=np.clip(.62+sl*.5,.35,1.15)[None,:,None];lit=lit+(.62-lit)*np.clip((3.2-h)/2.6,0,1)[...,None];tex=cv2.GaussianBlur(np.random.default_rng(3).random((H,W)).astype('f4'),(0,0),1.6);tex=(tex-tex.mean())/tex.std();snow=np.clip((h-5.1+.16*cv2.GaussianBlur(tex,(0,0),1.2)*3+.45*q2)/.5,0,1)[...,None]
            dep=np.clip((zz[None]-h)/7,0,1)[...,None];c=c*lit*(1+.07*tex[...,None]+.10*q2[...,None]*np.clip((h-3.)/3,0,1)[...,None]);c=c*(1-snow)+snow*np.array([252,246,238],'f4')*np.clip(.62+sl*.55,.46,1.08)[None,:,None];c=c*(1-.25*dep);hz=np.exp(-np.clip(h,0,None)/1.6)[...,None]*.45;c=c*(1-hz)+hz*np.array([196,150,104],'f4')
        g=np.clip((yy-G)/260,0,1)[...,None];c=c*(1-g)+g*np.array([34,26,20],'f4');f=f*(1-m[...,None])+c*m[...,None]
    for i,(yb,hg,sd) in enumerate(((1330,70,31),(1420,90,33),(1530,110,35),(1660,130,38))):                    # dark hills in front, one layer behind the other
        z=ridge(sd,hg,2,.5);P=np.concatenate([np.stack([x,yb-z],1),[[W,H+9],[0,H+9]]]);m=np.zeros((H,W),'f4');cv2.fillPoly(m,[np.int32(P*16)],1.,cv2.LINE_AA,4);k=1-i*.24;yr=np.interp(xx[0],x,yb-z)[None];c=np.array([92,66,44],'f4')*k*(.62+.55*np.clip((yy-yr)/190,0,1))[...,None];f=f*(1-m[...,None])+c*m[...,None]
    a=SNAP;u=min(1,max(0,(t-.02)/(a-.10)));u=u*(2-u)*.45+u*.55;km=65*u;X=560.;fall=max(0,t-a);d=px*(6*fall+36*fall**2);y0=top+d;y1=min(G,top+km*px+d)
    B=(206,210,214);cv2.rectangle(f,(int(X-62),int(top-22)),(int(X+62),int(top-2)),tuple(map(float,B)),-1,cv2.LINE_AA);cv2.rectangle(f,(int(X-62),int(top-9)),(int(X+62),int(top-2)),(150.,154.,158.),-1)
    if fall:line(f,X,top-2,X,top+17,6)
    if y0<G:
        q=np.linspace(y0,y1,140);wob=(26*min(1,fall*7)*np.sin((q-y0)/58+fall*16)*np.clip(1-(q-y0)/620,0,1)) if fall else 0*q;l=np.zeros((H,W),'f4');cv2.polylines(l,[np.int32(np.stack([X+wob,q],1)*16)],False,1.,6,cv2.LINE_AA,4);f=f*(1-l[...,None])+l[...,None]*np.array((240,240,240),'f4');f+=cv2.GaussianBlur(l,(0,0),8)[...,None]*np.array([150,120,80],'f4')*1.2
    if fall and fall<.4:spot(f,X,top+16,30*(1-fall*1.9)+3,(130,190,255))
    col=RED if fall else YEL;k=1+.16*max(0,1-fall/.18) if fall else 1;yt=min(G-190,max(top+110,top+km*px-30));C0.paste(f,C0.text_layer(((f'{int(round(km))} km',col),),190 if fall else 150,800,480),290,yt,k)
    [txt(f,w,PK+6,G-8.85*px-q,58,WHI,ez((t-.1)/.25),420) for w,q in(('MOUNT',112),('EVEREST',58))];txt(f,'STEEL WIRE',745,top+128,58,WHI,ez((t-.1)/.25)*(1-ez(fall/.1)),330);return f
NEP=2*30.07*1.495979e11
def s_grow(t):
    h=4520+1160*(lambda v:v**.92)(ez((t-.02)/(LEN-.72)) if t<LEN-.72 else 1);r=calc.widen(h*1e3)*.002/1.2742e7;D=620.;w=D*r;f=stars(t*.5,1.);X,Y=540.,905.;cable(f,X,w,t*300+w*.9);sh=np.exp(-np.clip(np.hypot(xx-X-26,yy-Y-34)-D/2,0,None)/46)[...,None];f*=1-.62*sh;earth(f,X,Y,D,0,.9,1.16)
    txt(f,f'{int(round(h/20)*20):,} km UP',540,236,120,YEL);a=ez((t-GW)/.16);txt(f,'WIDER THAN THE EARTH',540,352,96,WHI,a);return f
GW=0.
def _gw():
    for i in range(400):
        t=i/100;h=4520+1160*(ez((t-.02)/(LEN-.72)) if t<LEN-.72 else 1)**.92
        if calc.widen(h*1e3)*.002>1.2742e7:return t+.06
    return 9
AUS=(('#',.387,(170,170,175),2.4),('#',.723,(150,205,235),3.0),('#',1.,(235,170,110),3.1),('#',1.524,(90,120,225),2.7),('#',5.203,(150,190,225),6.4),('#',9.537,(150,205,232),5.6),('#',19.19,(226,214,160),4.4),('#',30.07,(232,140,80),4.4))
def s_solar(t):                                                                  # the cable passes the orbit of Neptune at t = 1.78, on the word "solar"
    u=min(1,.045*min(1,t/1.78)+.955*min(1,t/2.65)**9);h=18800+(35786-18800)*u;r=calc.widen(h*1e3)*.002/NEP;w=660+300*ez((t-1.45)/1.1);N=w/r;X,Y=540.,905.;f=stars(t*.5,1.);sun=np.hypot(xx-X,yy-Y);dark=(.74+.70*np.exp(-(sun/max(90,N*.55))**1.3))[...,None]*np.array([.94,.97,1.0],'f4')
    cable(f,X,w,t*420+u*700,dark=dark);g=1-(.45*ez((N-300)/500)+.55*(1-ez((N-110)/260)))*np.exp(-np.clip(np.hypot(xx-X,(yy-Y)/.55)-N/2,0,None)/(28+.03*N));f*=g[...,None];k=N/2/30.07;til=.40
    for i,(_,a,c,s) in enumerate(AUS):
        if a*k>3.2:ring(f,X,Y,a*k,til,(235,205,170) if i<7 else (255,190,120),3 if i==7 or N>500 else 2,.62 if i<7 else 1.)
    for i,(_,a,c,s) in enumerate(AUS):
        if a*k>7:an=.9+i*2.1+.35*t/(a**.5);x,y=X+a*k*math.cos(an),Y+a*k*til*math.sin(an);z=s*(.55+.45*min(1,N/900))*1.5;cv2.circle(f,(int(x*16),int(y*16)),int(z*16),tuple(map(float,c)),-1,cv2.LINE_AA,4)
    q=max(3.6,N*.011);spot(f,X,Y,q,(190,232,255));spot(f,X,Y,q*3.2,(30,62,96));txt(f,f'{int(round(h/100)*100) if u<1 else 36000:,} km UP',540,236,120,YEL);return f
SCN=dict(down=s_down,wire=s_wire,grow=s_grow,solar=s_solar)
if SC=='grow':GW=_gw()
VIG=(1-.22*(((xx-W/2)/W)**2+((yy-H/2)/H)**2))[...,None];gr=np.random.default_rng(4)
def frame(t):return np.clip(SCN[SC](t)*VIG+gr.normal(0,2.4,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None],0,255).astype('u1')
if __name__=='__main__':
    if PRE:cv2.imwrite(f't_{SC}.jpg',np.hstack([cv2.resize(frame(t),(540,960),interpolation=cv2.INTER_AREA) for t in PRE]),[1,88])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',f'{SC}.mp4'],stdin=subprocess.PIPE)
        for n in range(round(LEN*24)+4):p.stdin.write(frame(n/24).tobytes())
        p.stdin.close();p.wait();print(SC,'done')

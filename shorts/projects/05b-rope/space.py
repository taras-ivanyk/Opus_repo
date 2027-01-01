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
    """the real Syncom IV (src/syncom.png, cutout.py); the middle of its drum at y, the end of its mast at x; gives back where the mast ends"""
    im=cv2.imread('src/syncom.png',-1).astype('f4');h,w=im.shape[:2];q=290*k/h;X,Y=x-310*q,y-.24*h*q;A=im[...,3:]/255;im=np.concatenate([im[...,:3]*A,A],2)
    if q<.5:im=cv2.GaussianBlur(im,(0,0),.42/q)
    o=cv2.warpAffine(im,np.float32([[q,0,X],[0,q,Y]]),(f.shape[1],f.shape[0]),flags=cv2.INTER_LINEAR);f[:]=f*(1-o[...,3:])+o[...,:3];return Y+h*q-3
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
    px=.0330;X=640.;top=1412.;D=12742*px;y0=top-35786*px;f=stars(t,.9);earth(f,X,top+D/2,D,90);u=.5*min(1,max(0,(t-.06)/2.45))+.5*ez((t-.06)/2.45);ym=satellite(f,X,y0,.92);y=ym+(top+2-ym)*u;line(f,X,ym-72,X,y,5);spot(f,X,y,7,(255,235,200))
    a=ez((t-.05)/.25);x=X-205
    for v in(y0+8,top-2):cv2.line(f,(int(x-22),int(v)),(int(x+22),int(v)),tuple(float(c)*a for c in YEL[::-1]),4,cv2.LINE_AA)
    cv2.line(f,(int(x),int(y0+8)),(int(x),int(top-2)),tuple(float(c)*a for c in YEL[::-1]),3,cv2.LINE_AA);b=ez((t-.60)/.2);txt(f,'36,000 km',x-178,770,104,YEL,b,330);txt(f,'TRUE SCALE',x-178,858,58,WHI,b,330,600);return f
SNAP=3.387                                                                   # 12.97 s in the film, on "snaps"; the shot begins at 9.583
PK=772.;PX,GR=15.4,1240.;TOP=GR-65*PX;XW=560.
def _land():
    """everything but the stars, premultiplied, and how much of the sky it covers: mountains at true height, drawn once"""
    x=np.arange(W+1)
    def ridge(sd,hg,o0=3,rough=.56):
        q=np.random.default_rng(sd);z=sum(np.interp(x,np.linspace(0,W,o0*2**o+2),q.random(o0*2**o+2))*rough**o for o in range(8));z=(z-z.min())/(z.max()-z.min());return z*hg
    h=(GR-yy)/PX;C=np.zeros((H,W,3),'f4');A=np.zeros((H,W,1),'f4')
    def over(c,m):nonlocal C,A;C=C*(1-m)+c*m;A=A*(1-m)+m
    def hill(top):P=np.concatenate([np.stack([x,top],1),[[W,H+9],[0,H+9]]]);m=np.zeros((H,W),'f4');cv2.fillPoly(m,[np.int32(P*16)],1.,cv2.LINE_AA,4);return m[...,None]
    fog=np.array([112,84,58],'f4')
    b=cv2.imread('src/peak.png',-1).astype('f4');k=.0123*PX;m=b[...,3:]/255;e=np.clip(np.minimum(np.arange(1600)-60,1585-np.arange(1600))/260.,0,1);m=m*(e*e*(3-2*e))[None,:,None]                       # Mount Everest: 0.0123 km a pixel (west shoulder 7,268 m, summit 8,849 m)
    g=b[...,:3]@np.array([.114,.587,.299],'f4');g=(np.clip(g-36,0,None)/120)[...,None]**1.12*120;c=(g*np.array([1.22,1.06,.90],'f4')*.74+np.clip(b[...,:3]-36,0,None)*.26)*1.8+np.array([44,29,17],'f4');v=np.clip((np.arange(b.shape[0])-325)/95.,0,1)[:,None,None];c=c*(1-v)+fog*v
    o=cv2.warpAffine(cv2.GaussianBlur(np.concatenate([c*m,m],2),(0,0),.40/k),np.float32([[k,0,PK-937*k],[0,k,GR-8.849*PX-65*k]]),(W,H),flags=cv2.INTER_LINEAR);a=o[...,3:];C=C*(1-a)+o[...,:3];A=A*(1-a)+a
    z=ridge(11,1.5,4,.6)+3.7;a=np.exp(-((x-PK+14)/215.)**4);z=z*(1-a)+a*(4.95+ridge(7,.55,6))+.95*np.exp(-((x-PK+158)/52.)**2)+.85*np.exp(-((x-PK-118)/46.)**2);yr=np.interp(xx[0],x,GR-z*PX)[None];over(fog*(.50+.50*np.clip((yy-yr)/60,0,1))[...,None],hill(GR-z*PX))                                                          # the plateau in front of it
    g=np.clip((yy-GR)/260,0,1)[...,None]*A;C=C*(1-g)+g*np.array([34,26,20],'f4')
    for i,(yb,hg,sd) in enumerate(((1330,70,31),(1420,90,33),(1530,110,35),(1660,130,38))):                    # dark hills in front, one layer behind the other
        z=ridge(sd,hg,2,.5);yr=np.interp(xx[0],x,yb-z)[None];over(np.array([92,66,44],'f4')*(1-i*.24)*(.62+.55*np.clip((yy-yr)/190,0,1))[...,None],hill(yb-z))
    G=(np.exp(-np.clip(h,0,None)/6.5)*(h>-1))[...,None]*np.array([214,158,96],'f4')+(np.exp(-np.clip(h,0,None)/17.)*(h>-1))[...,None]*np.array([104,44,10],'f4');return G*(1-A)+C,A
_lw=None;_rs=np.random.default_rng(12);SPK=[(_rs.uniform(-1,1),_rs.uniform(-.45,1),_rs.uniform(.25,1)**1.3,_rs.uniform(.16,.42)) for _ in range(64)]
def s_wire(t):
    """the wire grows to 65 km, the camera goes up to the plate, the wire tears there, the camera goes back while the wire falls"""
    global _lw
    if _lw is None:_lw=_land()
    a=SNAP;fall=max(0.,t-a);q=ez((t-a+.24)/.27)*(1-ez((t-a-.34)/.38));z=3.6**q;cx,cy=XW+66*q,TOP+(480-TOP)*q;SX=lambda v:(v-XW)*z+cx;SY=lambda v:(v-TOP)*z+cy                        # one move in, one move out
    f=np.zeros((H,W,3),'f4')
    for x,y,b,s in ST:cv2.circle(f,(int(SX(x-t*2.5)*16),int(SY(y)*16)),int(s*z**.5*16),(b*1.35,b*1.35,b*1.28),-1,cv2.LINE_AA,4)
    f=cv2.GaussianBlur(f,(0,0),.7);C,A=_lw
    if z>1.001:M=np.float32([[z,0,SX(0)],[0,z,SY(0)]]);C,A=[cv2.warpAffine(v,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(H,W,-1) for v in(C,A)]
    f=f*(1-A)+C;u=min(1,max(0,(t-.02)/(a-.46)));u=u*(2-u)*.45+u*.55;km=65*u;d=PX*(5*fall+36*fall**2);y0=TOP+d;y1=min(GR,TOP+km*PX+d)
    def rod(px_,py_,hw):                                                                               # a round wire: points in the scene, half width; bright in the middle, dark at the sides
        p=np.stack([SX(np.asarray(px_)),SY(np.asarray(py_))],1);n=np.gradient(p,axis=0);n=n/np.maximum(1e-6,np.linalg.norm(n,axis=1))[:,None];n=np.stack([-n[:,1],n[:,0]],1);L=np.zeros((H,W),'f4')
        for o,r,c in((0,1,(84,80,78)),(-.08,.86,(128,123,120)),(-.15,.68,(172,168,165)),(-.22,.48,(214,211,208)),(-.27,.24,(252,252,252))) if z>1.15 else ((0,1,(240,240,240)),):
            l=np.zeros((H,W),'f4');w=np.asarray(hw)[:,None]*z;cv2.fillPoly(l,[np.int32(np.concatenate([p+n*w*(o+r),(p+n*w*(o-r))[::-1]])*16)],1.,cv2.LINE_AA,4);L=np.maximum(L,l);f[:]=f*(1-l[...,None])+l[...,None]*np.array(c,'f4')
        f[:]+=cv2.GaussianBlur(L,(0,0),8)[...,None]*np.array([150,120,80],'f4')*(1.2-1.02*q)
    if fall:
        s=np.linspace(0,1,24);rod(XW+2.2*s**2*min(1,fall*9),TOP-2+17*s,3*np.where(s<.55,1,1-.72*(np.clip(s-.55,0,1)/.45)**1.4))
        if y0<GR:y=np.linspace(y0+15,y1+15,220);e=y-y[0];rod(XW+26*(1-.5*q)*min(1,fall*7)*np.sin(e/58+fall*16)*np.clip(1-e/620,0,1),y,3*np.clip(.28+e/9,0,1)**.8)
    else:y=np.linspace(TOP-2,y1,60);rod(XW+0*y,y,3+0*y)
    def box(x0,y0_,x1,y1_,c):cv2.rectangle(f,(int(SX(x0)*16),int(SY(y0_)*16)),(int(SX(x1)*16),int(SY(y1_)*16)),tuple(map(float,c)),-1,cv2.LINE_AA,4)
    for i in range(10):v=214-i*6.5;box(XW-62,TOP-22+2*i,XW+62,TOP-20+2*i,(v*.99,v,v*1.01))                          # the plate that holds the wire
    box(XW-62,TOP-22,XW+62,TOP-20.6,(240,240,238));box(XW-9,TOP-4,XW+9,TOP+1,(120,122,126));box(XW-9,TOP-4,XW+9,TOP-3,(196,198,200))
    for v in(-46,-28,28,46):
        for r,c in((3.4,(96,98,102)),(2.6,(186,188,190))):cv2.circle(f,(int(SX(XW+v)*16),int(SY(TOP-12)*16)),int(r*z*16),tuple(map(float,c)),-1,cv2.LINE_AA,4)
    if fall or t>a-.03:
        b=math.exp(-fall/.16);X,Y=SX(XW),SY(TOP+15);r=np.hypot(xx-X,yy-Y);z2=1+1.5*(z-1)
        f+=(np.exp(-(r/(15*z2))**2)*420*b+np.exp(-r/(38*z2))*190*b)[...,None]*np.array([.62,.84,1.],'f4')
        l=np.zeros((H,W),'f4')
        for vx,vy,v,life in SPK:
            if fall<life:
                P=[(SX(XW+vx*v*620*g*(1-.9*g)),SY(TOP+15+vy*v*430*g*(1-.9*g)+420*g*g)) for g in(max(0,fall-.03),fall+.01)];cv2.line(l,*[(int(p*16),int(o*16)) for p,o in P],float(1-fall/life)**.6,max(2,round(1.5*z**.8)),cv2.LINE_AA,4)
        f+=l[...,None]*np.array([150,215,255],'f4')+cv2.GaussianBlur(l,(0,0),5)[...,None]*np.array([40,120,230],'f4')*1.6
    col=RED if fall else YEL;k=1+.16*max(0,1-fall/.18) if fall else 1;yt=min(GR-190,max(TOP+110,TOP+km*PX-30));C0.paste(f,C0.text_layer(((f'{int(round(km))} km',col),),190 if fall else 150,800,480),290,yt,k)             # the number stays where it is
    al=ez((t-.1)/.25);[txt(f,w,PK+6,GR-8.85*PX-v,58,WHI,al*max(0,1-4*q),420) for w,v in(('MOUNT',112),('EVEREST',58))];txt(f,'STEEL WIRE',745,TOP+128,58,WHI,al*(1-ez((t-a+.34)/.12)),330);return f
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
def _climb(t):                                                                   # 36,000 km are reached 0.7 s before the cut and held
    g=lambda t:.045*t/1.78+.955*(t/2.65)**9
    if t<=1.78:return g(t)
    u0=g(1.78);L=.42;v=min(1,(t-1.78)/L);m=(g(1.78)-g(1.77))/.01*L;return u0*(2*v**3-3*v**2+1)+m*(v**3-2*v**2+v)+(3*v**2-2*v**3)
def s_solar(t):                                                                  # the cable passes the orbit of Neptune at t = 1.78, on the word "solar"
    u=_climb(t);h=18800+(35786-18800)*u;r=calc.widen(h*1e3)*.002/NEP;w=660+300*ez((t-1.45)/1.1);N=w/r;X,Y=540.,905.;f=stars(t*.5,1.);sun=np.hypot(xx-X,yy-Y);dark=(.74+.70*np.exp(-(sun/max(90,N*.55))**1.3))[...,None]*np.array([.94,.97,1.0],'f4')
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

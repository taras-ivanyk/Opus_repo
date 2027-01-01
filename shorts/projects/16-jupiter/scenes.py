"""Own composed scenes of Short 16: a real heart balloon (Pexels) and real pictures of Jupiter (NASA).  scenes.py NAME [second,second]  -> NAME.mp4, or with seconds -> sheets/s_NAME.jpg"""
import sys,cv2,numpy as np,subprocess,glob
cv2.setNumThreads(2);W,H,F=1080,1920,24
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
rd=lambda n:cv2.imread(glob.glob(f'nasa/{n}*')[0])
yy,xx=np.mgrid[0:H,0:W].astype('f4')
# ---- Jupiter as a globe from the Cassini map PIA07782
M=None
def globe(cx,cy,R,lon,lat=0,sun=(-.45,-.35),roll=0,bg=None):
    """lon, lat: degrees in the middle of the disc; planet-fixed map, longitude grows to the right"""
    global M
    if M is None:
        m=rd('PIA07782').astype('f4');g=cv2.GaussianBlur(m,(0,0),2.2);M=np.clip(m+(m-g)*.9,0,255);M=np.clip((M-128)*1.18+128,0,255);M=M*np.array([.90,.98,1.05],'f4');M=np.hstack([M,M[:,:40]])
    u=(xx-cx)/R;v=(yy-cy)/R/.935;q=u*u+v*v;ins=q<1;r=np.deg2rad(roll);u,v=u*np.cos(r)+v*np.sin(r),-u*np.sin(r)+v*np.cos(r)
    z=np.sqrt(np.clip(1-q,0,1));a=np.deg2rad(lat);y2=v*np.cos(a)-z*np.sin(a);z2=v*np.sin(a)+z*np.cos(a)
    la=np.arcsin(np.clip(y2,-1,1));lo=np.arctan2(u,z2);px=(((np.rad2deg(lo)+lon)%360)/360*3601).astype('f4');py=((np.rad2deg(la)+90)/180*1800).astype('f4')
    o=cv2.remap(M.clip(0,255),px,py,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    light=np.clip(.62+.55*(z*.75+u*sun[0]+v*sun[1]),.04,1.12)*np.clip(z*2.6,0,1)**.55
    e=np.clip((1-np.sqrt(q))*R/1.5,0,1)[...,None];b=np.zeros((H,W,3),'f4') if bg is None else bg
    return b*(1-e)+np.where(ins[...,None],o,0)*light[...,None]*e
_st=np.zeros((H,W),'f4');_r=np.random.default_rng(4)
for _ in range(260):cv2.circle(_st,(int(_r.integers(W)),int(_r.integers(H))),int(_r.random()>.93)+0,float(_r.random()**3*200+25),-1,cv2.LINE_AA)
STARS=np.repeat(cv2.GaussianBlur(_st,(0,0),.7)[...,None],3,2)
# ---- the balloon and the hand: clean cut-outs of cut16.py (src/cut_*.png)
def prem(n,box=None):
    q=cv2.imread(f'src/cut_{n}.png',-1).astype('f4')
    if box:y,Y,x,X=box;q=q[y:Y,x:X]
    q[...,:3]*=q[...,3:]/255;return q
_h=[]
def heart():
    """the balloon alone, square 1200, BGRA premultiplied; 1144, 1424 is its middle in the clip, the tip at 1160, 1965"""
    if not _h:_h.append(prem('heart',(824,2024,544,1744)))
    return _h[0]
_r2=np.random.default_rng(21);VEIL=sum(cv2.resize(_r2.random((5*2**o,4*2**o)).astype('f4'),(W,H*3//2),interpolation=cv2.INTER_CUBIC)*.55**o for o in range(6));VEIL=(VEIL-VEIL.min())/np.ptp(VEIL);VEIL=np.clip((VEIL-.40)/.25,0,1)
def put(img,x,y,size,ang,tint=None,haze=0,squash=1.,blur=0,light=1.,prev=None,cast=0,veil=0,t=0.):
    """balloon with its middle at x, y; cast 0..1 lights it in the colour `tint`, haze lets it sink into that colour, veil: wisps of cloud pass in front; prev=(x,y,size) a frame earlier: motion blur"""
    L=[(x,y,size)] if prev is None else [(prev[0]+(x-prev[0])*k,prev[1]+(y-prev[1])*k,prev[2]+(size-prev[2])*k) for k in (.5,.66,.83,1)];A=0;Q=1200*.905
    src=heart();n=cv2.GaussianBlur(src,(0,0),max(.1,.42*Q/max(size,8)))
    for X,Y,S in L:
        k=S/Q;c,s=np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang));m=np.array([[k*c*squash,-k*s,0],[k*s*squash,k*c,0]],'f4');m[:,2]=np.array([X,Y])-m[:,:2]@np.array([600,600]);A=A+cv2.warpAffine(n,m,(W,H),flags=cv2.INTER_LINEAR)
    A=A/len(L)
    if blur:A=cv2.GaussianBlur(A,(0,0),blur)
    if veil:
        o=int(t*150)%(H//2);A=A*(1-veil*VEIL[o:o+H])[...,None]
    a=A[...,3:]/255;c=A[...,:3]*light
    if cast:w=np.array(tint,'f4');c=c*(1-cast+cast*w/w.max())
    if haze:c=c*(1-haze)+np.array(tint,'f4')*a*haze
    return img*(1-a)+c
def fitp(im,cx,cy,w,ang=0,bd=cv2.BORDER_REFLECT_101):
    """window of photo: middle cx, cy (0..1), w photo pixels wide, turned"""
    h0,w0=im.shape[:2];k=W/w;c,s=np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang));m=np.array([[k*c,-k*s,0],[k*s,k*c,0]],'f4');m[:,2]=np.array([W/2,H/2])-m[:,:2]@np.array([cx*w0,cy*h0])
    return cv2.warpAffine(im,m,(W,H),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA,borderMode=bd).astype('f4')
def punch(im,c=1.15,s=1.15):
    g=im.mean(2,keepdims=True);return np.clip(((g+(im-g)*s)-118)*c+118,0,255)
# ---- scenes: function(t, length) -> picture
_hd=[]
GO=.42                                                              # the fingers open
def opener(t,T):
    """line 1a: the hand lets go, the heart falls over Jupiter: full size until it is out of the fingers, then straight down and away"""
    b=globe(560,1660,1000,112+t*1.5,-6,sun=(-.35,-.5),roll=-14,bg=STARS.copy());k=545/1091.
    if not _hd:_hd.append(prem('hand'))
    sw=5*np.sin(t*5);X0=588+sw;Y0=908-sw*.6;q=max(0,t-GO);P=lambda q:(588+5*np.sin(GO*5)*(q>0)+(sw if not q else 0),(908-3*np.sin(GO*5) if q else Y0)+(1000*q*q if q<.7 else 490+175*(1-np.exp(-(q-.7)*8))),545*(1 if q<.30 else 1/(1+2.3*(q-.30)**1.15)))
    p=P(q);light=1.0;o=put(b,*p,-3*np.sin(min(t,GO)*5)+26*q*q,prev=P(max(1e-4,q-1/24)) if q>0 else None,light=light)
    w=ease((q-.06)/.55);m=np.array([[k,0,X0+w*620-k*1144],[0,k,Y0-w*40-k*1424]],'f4');A=cv2.warpAffine(cv2.GaussianBlur(_hd[0],(0,0),.5),m,(W,H),flags=cv2.INTER_AREA);a=A[...,3:]/255;return o*(1-a)+A[...,:3]*np.array([.86,.95,1.03],'f4')
def away(t,T):
    """line 1b: from above, the heart gets small over the clouds"""
    b=punch(fitp(rd_('PIA24972'),.42,.5,1180-70*t,8+2*t),1.2,1.25);u=t/T;S=lambda u:(520-70*u+26*np.sin(u*4),760+330*u,400*(1-u)**1.4+52)
    return put(b,*S(u),30+80*u,haze=.04+.30*u,cast=.25+.2*u,veil=.55*u,t=t,tint=(120,165,205),prev=S(max(0,u-1/24/T)))
_rd={}
def rd_(n):
    if n not in _rd:_rd[n]=rd(n)
    return _rd[n]
def turn(t,T):return globe(540,930,500+14*t,60+t*17,-3,bg=STARS.copy())
def approach(t,T):
    """the real probe model from the wind tunnel, small, in front of the growing planet"""
    u=t/T;b=globe(540+30*u,980,560*(1+1.1*u*u),150+6*t,-4,bg=STARS.copy());a=probe();s=250*(1-.45*u);k=s/a.shape[1];h=a.shape[0]*k;m=np.array([[k,0,540-s/2+30*u],[0,k,760-h/2+150*u]],'f4');L=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.5/k),m,(W,H));al=L[...,3:]/255;return b*(1-al)+L[...,:3]
_p=[]
def probe():
    if not _p:
        im=rd('ARC-1984');q=im[int(.15*3072):int(.415*3072),int(.155*2048):int(.50*2048)];g=cv2.imread('src/probe.png',-1).astype('f4') if glob.glob('src/probe.png') else None
        g[...,:3]*=g[...,3:]/255;_p.append(g)
    return _p[0]
def dive(t,T):
    """line 3: one fall, from the whole planet down into Juno's picture of the clouds"""
    u=t/T;R=900*np.exp(1.9*min(u,.5)*2);a=globe(540,960+R*.05,R,222,-8) if u<.5 else 0
    k=ease((u-.28)/.2)
    if k>0:
        im=rd_('PIA24972');w=2100*np.exp(-2.5*max(0,u-.28));z=[punch(fitp(im,.45,.47,w*(1-j*.018),10+14*u),1.2,1.25) for j in range(3)];b=np.mean(z,0);a=a*(1-k)+b*k
    c=a if isinstance(a,np.ndarray) else b
    return np.mean([cv2.warpAffine(c.astype('f4'),np.array([[q,0,540*(1-q)],[0,q,960*(1-q)]],'f4'),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for q in 1+np.arange(9)*(.004+.011*u)],0)          # streaks towards the middle: speed
def europe(t,T):
    """line 4: London to Paris, real photo from the space station"""
    im=rd_('iss028');L,P=np.array([.832*4256,.342*2832]),np.array([.437*4256,.588*2832]);mid=(L+P)/2;ang=np.degrees(np.arctan2(*(P-L)[::-1]));turn_=68-ang
    w=2080-60*t;c,q_=np.cos(np.deg2rad(turn_)),np.sin(np.deg2rad(turn_));mid=mid+np.array([[c,q_],[-q_,c]])@np.array([0,190.])*w/W;o=fitp(im,mid[0]/4256,mid[1]/2832,w,turn_);o=np.clip(o*1.45+6,0,255);k=W/w;c,s=np.cos(np.deg2rad(turn_)),np.sin(np.deg2rad(turn_));R=np.array([[c,-s],[s,c]])*k;a=R@(L-mid)+[540,960];b=R@(P-mid)+[540,960]
    q=ease((t-.15)/1.35);e=a+(b-a)*q;g=np.zeros((H,W),'f4');cv2.line(g,tuple(int(v) for v in a),tuple(int(v) for v in e),1,7,cv2.LINE_AA);cv2.circle(g,tuple(int(v) for v in e),13,1,-1,cv2.LINE_AA);gl=cv2.GaussianBlur(g,(0,0),14)*2.4
    europe.pts=(a,b);o=o+gl[...,None]*np.array([255,190,110],'f4');return o*(1-g[...,None])+g[...,None]*255
def site(t,T):
    """line 9b: Hubble picture with the real entry site"""
    im=rd('PIA01259')[10:414,10:410].copy();im[:3]=im[-3:]=0;im[:,:3]=im[:,-3:]=0;im=cv2.resize(im,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);k=1+.5*ease(t/T);cx,cy=.5+(.27-.5)*ease(t/T)*.8,.5;o=fitp(im,cx,cy,1060/k,0,cv2.BORDER_CONSTANT);return o
def heavy(t,T):
    """line 15b: large, the heart sinks through the picture"""
    u=t/T;b=punch(fitp(rd_('PIA24972'),.27,.50,1130-60*u,-4),1.1,1.15);S=lambda u:(540+40*np.sin(u*3),560+560*u,540);return put(b,*S(u),-12+24*u,prev=S(max(0,u-1/24/T)),tint=(135,178,215),cast=.35,haze=.06,veil=.28,t=t+2)
def below(t,T):
    """line 16: small, far below"""
    u=t/T;b=punch(fitp(rd_('PIA24972'),.60,.47,1000-70*u,-5),1.15,1.2);S=lambda u:(590-70*u+22*np.sin(u*5),800+170*u,190*(1-u)**1.2+44);return put(b,*S(u),40+90*u,haze=.10+.28*u,cast=.45,veil=.3+.35*u,t=t+1,tint=(120,165,205))
def dusk(t,T):
    """lines 31, 32: other light, the heart gets smaller until it is a dot and gone"""
    u=t/T;im=rd_('PIA21984');b=punch(fitp(im,.56,.5,800-60*u,0),1.1,1.15)*np.array([1.0,.97,.97],'f4');b*=(1.0-.25*u);s=300*max(0,1-u)**1.35+15;c=(560-60*u+20*np.sin(u*6),740+190*u)
    return put(b,*c,max(s,1),-20+150*u,light=1.0,cast=.3,tint=(190,175,170),haze=.10*u,veil=.35*min(1,2*u)*(1-u),t=t)
def signal(t,T):
    """line 25: the last signal on a screen, it goes flat"""
    b=np.zeros((H,W,3),'f4');b[:]=(14,22,12);b+=(np.exp(-(((xx-540)/620)**2+((yy-900)/760)**2))*22)[...,None]*np.array([.7,1,.6],'f4')
    for x in range(0,W,135):cv2.line(b,(x,0),(x,H),(34,58,32),2)
    for y in range(60,H,135):cv2.line(b,(0,y),(W,y),(34,58,32),2)
    r=np.random.default_rng(int(t*24));X=np.arange(0,W,3);dead=1.12;edge=(t-dead)/.42*W            # the flat line runs in from the left
    amp=np.where(X<edge,2,215*(.75+.25*np.sin(X*.011+t*3)));n=cv2.GaussianBlur(r.normal(0,1,(1,len(X))).astype('f4'),(0,0),1.3)[0]*.9;Y=880+amp*(.62*np.sin(X*.045+t*21)*np.sin(X*.0071+t*5)+.55*n)
    g=np.zeros((H,W),'f4');cv2.polylines(g,[np.stack([X,Y],1).astype('i4')],False,1,7,cv2.LINE_AA);b=b+cv2.GaussianBlur(g,(0,0),16)[...,None]*np.array([120,255,110],'f4')*1.7;b=b*(1-g[...,None])+g[...,None]*np.array([190,255,185],'f4');b*=(.93+.07*np.sin(yy*2.1))[...,None];return b
def chim(n):
    if n not in _rd:_rd[n]=cv2.imread(f'src/{n}.png')
    return _rd[n]
def nofloor(t,T):
    """line 13b: down past the legs of the chair, the red heart falls by"""
    u=ease((t-1.35)/(T-1.5));im=chim('chair1');h0,w0=im.shape[:2];w=w0*(.52-.02*t/T);cy=.57+.27*u;b=fitp(im,.50,cy,w);d=np.clip((yy/H-.35)*1.1,0,1)[...,None]*u;b=b*(1-.45*d);v=max(0,t-1.5)/(T-1.5);S=lambda v:(330+120*v,-260+1750*v**1.25,330-150*v);return put(b,*S(v),-30+110*v,haze=.05+.12*v,cast=.55,tint=(95,150,195),prev=S(max(0,v-1/24/T)))
_hf={}
def frame(f,n):
    if f not in _hf:
        v=cv2.VideoCapture(f'src/{f}.mp4');_hf[f]=[]
        while 1:
            ok,q=v.read()
            if not ok:break
            _hf[f].append(cv2.resize(q,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
    return _hf[f][min(n,len(_hf[f])-1)]
def nosurf(t,T):
    """line 29b: one long way down from the clouds into the liquid, without a line anywhere"""
    u=ease(t/T)*.9+.1*t/T;Y=u*2300;a=rd_('PIA24972');o=punch(cv2.warpAffine(a,np.array([[1080/1100.,0,-900],[0,1080/1100.,-Y*.75]],'f4'),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype('f4'),1.2,1.25)
    q=frame('honey',int(150+t*25));g=cv2.resize(q,None,fx=H/q.shape[0]*1.25,fy=H/q.shape[0]*1.25,interpolation=cv2.INTER_CUBIC)[300:300+H,-W-1:-1].astype('f4')*np.array([.9,.72,.95],'f4')*.8
    k=np.clip((yy+Y-1250)/1700,0,1);k=(k*k*(3-2*k))[...,None];return o*(1-k)+g*k
_m={}
def melt(t,T):
    """line 27a: dark red depth; the skin of the silver balloon shrivels and runs, the chair drops out of the picture"""
    if not _m:
        _m['s']=prem('silver');_m['c']=prem('chair');f=pim('36540558').astype('f4');_m['f']=cv2.GaussianBlur(f,(0,0),1.2)
        r=np.random.default_rng(5);th=np.linspace(-np.pi,np.pi,1441).astype('f4');n=sum(r.uniform(.5,1)*np.cos(k*th+r.uniform(0,6.3))/k**.7 for k in range(2,15));_m['n']=(n/np.abs(n).max()).astype('f4');n2=sum(r.uniform(.5,1)*np.cos(k*th+r.uniform(0,6.3)) for k in range(7,24));_m['d']=(np.clip(n2/np.abs(n2).max(),0,1)**1.5).astype('f4');nn=sum(cv2.resize(r.random((6*2**o,4*2**o)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*.6**o for o in range(5));_m['w']=(nn-nn.mean())/nn.std()
    u=.10+.90*min(1,t/T)**.9;b=tinted('smoke',t,55,1.1,1.5,T,gain=1.5,k=.8)*np.array([.34,.42,.95],'f4')*.62;cx,cy=540,625+60*u;R=365.
    # the chair, its cables go slack and it falls
    f=max(0,t-.22);Y=1135+900*f+1500*f*f;c=_m['c'];k=.62;a0=f*35;cs,sn=k*np.cos(np.deg2rad(a0)),k*np.sin(np.deg2rad(a0));m=np.array([[cs,-sn,0],[sn,cs,0]],'f4');m[:,2]=np.array([555+60*f,Y])-m[:,:2]@np.array([c.shape[1]/2,c.shape[0]/2]);A=cv2.warpAffine(cv2.GaussianBlur(c,(0,0),.6),m,(W,H))
    for dx,ex in((-190,-75),(-120,-70),(150,70),(215,75)):
        p=np.linspace(0,1,24);xs=cx+dx*(1-.4*u)+(555+60*f-cx+ex-dx*(1-.4*u))*p+f*70*np.sin(p*7+dx);ys=(cy+300)+(Y-95-cy-300)*p
        if f<.5:cv2.polylines(b,[np.stack([xs,ys],1).astype('i4')],False,(14,22,40),3,cv2.LINE_AA)
    a=A[...,3:]/255;b=b*(1-a)+A[...,:3]*np.array([.5,.68,1.0],'f4')
    # the skin: outline pinched in, lower edge runs down in drops, folds of real foil
    dx,dy=xx-cx,yy-cy;v=np.clip(dy/R,-1.3,1.9);n=np.interp(v*1.6,np.linspace(-np.pi,np.pi,1441),_m['n']).astype('f4');cx2=90*u*u*np.interp(v*1.1+1,np.linspace(-np.pi,np.pi,1441),_m['n'])
    x1=(dx-cx2+30*u*_m['w']);hx=x1/R;dr=np.interp(hx*2.3,np.linspace(-np.pi,np.pi,1441),_m['d']).astype('f4')
    sxw=1-.52*u*u-.20*u*n-.10*u*np.exp(-((v-.35)/.3)**2);top=-1+.62*u**1.3+.16*u*np.interp(hx*1.7+.6,np.linspace(-np.pi,np.pi,1441),_m['n']);bot=1+u*u*(.10+1.15*dr);vv=-1+2*(dy/R-top)/(bot-top)
    ux=hx/np.maximum(sxw,.15);uy=vv+.05*u*_m['w'];sx=776+ux*608;sy=747+uy*635;q=cv2.remap(_m['s'],sx.astype('f4'),sy.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    F=_m['f'];fo=cv2.remap(F,(F.shape[1]*.5+ux*620+60*u*_m['w']).astype('f4'),(F.shape[0]*.5+uy*560).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);rr=np.hypot(ux,uy)*R
    a=q[...,3:]/255;e=np.clip(1-rr/R,0,1);shade=np.clip(.35+e*3.2,0,1)[...,None];w=.8*ease(u*1.35);col=q[...,:3]*(1-w)+a*fo*w*shade;hot=np.array([.34,.55,1.05],'f4');col=col*(hot*w+(1-w)*np.array([.55,.72,1.0],'f4'))
    hole=np.clip((_m['w'][::-1]-3.3+2.4*u)*5,0,1)*(u>.35);a=a*(1-hole[...,None]);col=col*(1-hole[...,None])
    return b*(1-a)+col
BR=np.array([[8,14,26],[40,78,128],[95,150,200],[190,222,242]],'f4')
def brown(g,k=1.):
    """grey cloud -> the colours of Jupiter's clouds"""
    x=np.clip(g,0,255)/85;i=np.minimum(x.astype('i4'),2);f=(x-i)[...,None];return (BR[i]*(1-f)+BR[i+1]*f)*k
def tinted(f,t,i0,z0,z1,T,up=0,k=1.,gain=1.,off=0,px=.5):
    q=frame(f,int(i0+t*30)).mean(2);h0,w0=q.shape;u=t/T;return brown(np.clip(fitp(q[...,None].astype('f4').repeat(3,2),px,.5+up*(u-.5),H and min(w0,h0*W/H)/(z0+(z1-z0)*u),0)[...,0]*gain+off,0,255),k)
def sink(t,T):return tinted('above',t,0,1.15,1.6,T,up=.12,gain=1.0,off=-35)
def deeper(t,T):
    """line 24a: clouds of shot 18, other part, deep orange"""
    return cv2.flip(np.clip(tinted('above',t,62,1.5,1.9,T,up=.10,gain=1.35,off=-95).astype('f4'),0,255),1)*np.array([.30,.44,.80],'f4')
def fog(t,T):
    """line 28a: orange fog that gets thicker and thicker until nothing is left to see"""
    u=ease(t/T);a=cv2.GaussianBlur(cv2.flip(tinted('above',t,20,1.25,2.1,T,up=.3,gain=1.35,off=-85).astype('f4'),1),(0,0),.8+22*u*u)*np.array([.25,.40,.84],'f4')
    sv=lambda V,o,z:cv2.GaussianBlur(cv2.warpAffine(V,np.array([[z,0,-W*(z-1)/2],[0,z*.55,-o]],'f4'),(W,H),borderMode=cv2.BORDER_REFLECT_101),(0,0),26);v=sv(VEIL,30+t*260,1.5);v2=sv(VEIL[::-1],60+t*420,2.1);d=np.clip(.10+.92*u*(.62+.38*v)+.35*u*(1-u)*v2,0,.97)[...,None]
    c=np.array([10,31,84],'f4')*(1.15-.6*yy/H)[...,None]*(.80+.35*v)[...,None];return a*(1-d)+c*d
def sea(t,T):
    """line 28b: a real sea, dark orange, its horizon is lost in the fog"""
    im=pim('12294063').astype('f4');h0,w0=im.shape[:2];g=fitp(im,.5,.63,w0*(.62-.03*t/T)).mean(2);hz=800+20*t
    w=np.clip(g*1.9+10,0,255)*.95;f=118-.030*np.abs(yy-hz);d=1/(1+np.exp((yy-hz-150)/75));x=w*(1-d)+f*d
    return x[...,None]*np.array([.13,.37,.98],'f4')
def whole(t,T):
    """line 29a: the whole of Jupiter"""
    return globe(540,800,455+30*t,232+t*15,-7,sun=(.55,-.25),roll=9,bg=STARS.copy()[:,::-1])
def splash(t,T):
    """line 30: the heart sinks into the fog, no impact"""
    u=t/T;b=brown(np.clip(tinted('above',t,90,1.3,1.5,T,up=.05).mean(2)*.62+22,0,255))*np.array([.27,.42,.84],'f4');k=np.clip((yy-620)/900,0,1);k=(k*k*(3-2*k))[...,None];f=np.array([10,30,80],'f4');S=lambda u:(560-50*u+18*np.sin(u*5),560+760*u,330-130*u)
    o=b*(1-.75*k)+f*.75*k;L=put(o,*S(u),-20+60*u,cast=.6,tint=(70,130,225),haze=.08,prev=S(max(0,u-1/24/T)));d=np.clip((yy-700+60*(VEIL[int(t*120):][:H]-.5))/430,0,1);d=(d*d*(3-2*d))[...,None];g=b*(1-.75*k)+f*.75*k;return L*(1-d)+g*d
def abyss(t,T):
    r=np.hypot((xx-540)/620,(yy-960)/900);return tinted('smoke',t,55,1.1,2.0,T,gain=1.5,k=.8)*np.array([.5,.62,.95],'f4')*np.clip(.08+.95*r,0,1.1)[...,None]
def reactor(t,T):
    im=pim('triga');return fitp(im,.5,.5,min(im.shape[1],im.shape[0]*W/H)*(.99-.12*t/T))*(1+.05*np.sin(t*9))*min(1.0,.5+t*2.2)*np.clip(.45+.8*yy/H,0,1)[...,None]
def dead(t,T):
    im=pim('triga');o=fitp(im,.5,.5,min(im.shape[1],im.shape[0]*W/H)*.80);k=np.clip((.55-t)/.3,0,1);return o*(.24+.76*k)*np.clip(.45+.8*yy/H,0,1)[...,None]
def pim(n):
    if n not in _rd:_rd[n]=cv2.imread(f'pho/{n}.jpg')
    return _rd[n]
def evening(t,T):
    """line 31: the heart is still falling, low light"""
    u=t/T;b=punch(fitp(rd_('PIA25691'),.5,.5,600-30*u,3),1.15,1.5)*np.array([.62,.80,1.12],'f4');S=lambda u:(380+170*u,520+430*u,260-70*u);return put(b,*S(u),-30+70*u,prev=S(max(0,u-1/24/T)),cast=.55,haze=.06,veil=.3,t=t,tint=(85,140,215),light=.9)
LEN=dict(fog=2.3,sea=1.3,whole=1.6,splash=1.85,opener=1.75,away=1.34,turn=1.35,approach=1.55,dive=2.75,europe=2.34,site=1.4,heavy=1.7,below=1.6,dusk=2.6,signal=2.4,melt=1.4,sink=1.6,deeper=2.1,abyss=1.4,reactor=2.65,dead=.95,evening=2.15,nofloor=3.6,nosurf=2.3)
if __name__=='__main__':
    for a in sys.argv[1].split(','):
        T=LEN[a];f=globals()[a]
        if len(sys.argv)>2:cv2.imwrite(f'sheets/s_{a}.jpg',np.hstack([cv2.resize(f(T*float(q),T).clip(0,255).astype('u1'),(270,480),interpolation=cv2.INTER_AREA) for q in sys.argv[2].split(',')]));continue
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',a+'.mp4'],stdin=subprocess.PIPE);rng=np.random.default_rng(1)
        for i in range(int(np.ceil(T*24))+3):p.stdin.write((f(min(i/24,T),T)+rng.normal(0,1.2,(H,W,1))).clip(0,255).astype('u1').tobytes())
        p.stdin.close();p.wait();print(a,flush=True)

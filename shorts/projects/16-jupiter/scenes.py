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
# ---- the balloon and the hand, cut out of the Pexels clip by colour (grey wall behind)
_c=[];
def clip():
    if not _c:
        v=cv2.VideoCapture('src/hand.mp4')
        while 1:
            ok,f=v.read()
            if not ok:break
            _c.append(cv2.resize(f,(1080,int(f.shape[0]*1080/f.shape[1])),interpolation=cv2.INTER_AREA))
    return _c
def key(f):
    """-> red balloon alpha, hand alpha"""
    g=f.astype('f4');b,gr,r=cv2.split(g);red=np.clip((r-np.maximum(b,gr)-62)/30,0,1);n,l,s,_=cv2.connectedComponentsWithStats((red>.4).astype('u1'));k=1+np.argmax(s[1:,4]);m=(l==k).astype('u1')
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((31,31),'u1'));c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m[:]=0;cv2.drawContours(m,[max(c,key=cv2.contourArea)],-1,1,-1)
    h=np.clip((r-b-10)/12,0,1)*(1-cv2.dilate(m,np.ones((9,9),'u1')))
    return cv2.GaussianBlur(cv2.erode(m,np.ones((7,7),'u1')).astype('f4'),(0,0),1.2),h
_h={}
def heart(i=int(4.55*25)):
    """the balloon alone, square 900, BGRA premultiplied"""
    if i not in _h:
        f=clip()[i];a,_=key(f);ys,xs=np.where(a>.5);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();cx,cy,s=(x0+x1)//2,(y0+y1)//2,int(max(x1-x0,y1-y0)*.56)
        p=s+4;f=cv2.copyMakeBorder(f,p,p,p,p,cv2.BORDER_REPLICATE).astype('f4');a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT);q=np.dstack([f*a[...,None],a*255])[cy+p-s:cy+p+s,cx+p-s:cx+p+s]
        q[...,:3]*=np.array([1.15,.8,1.06],'f4');_h[i]=cv2.resize(q,(900,900),interpolation=cv2.INTER_CUBIC)
    return _h[i]
def put(img,x,y,size,ang,i=int(4.55*25),tint=None,haze=0,squash=1.,blur=0,light=1.,prev=None):
    """balloon with its middle at x, y; haze 0..1 lets it sink into the colour `tint`; prev=(x,y,size) a frame earlier: motion blur"""
    L=[(x,y,size)] if prev is None else [(prev[0]+(x-prev[0])*k,prev[1]+(y-prev[1])*k,prev[2]+(size-prev[2])*k) for k in (.5,.66,.83,1)];A=0
    src=heart(i);n=cv2.GaussianBlur(src,(0,0),max(.1,.45*900/max(size,8))) if size<560 else src
    for X,Y,S in L:
        k=S/900;c,s=np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang));m=np.array([[k*c*squash,-k*s,0],[k*s*squash,k*c,0]],'f4');m[:,2]=np.array([X,Y])-m[:,:2]@np.array([450,450]);A=A+cv2.warpAffine(n,m,(W,H),flags=cv2.INTER_LINEAR)
    A=A/len(L)
    if blur:A=cv2.GaussianBlur(A,(0,0),blur)
    a=A[...,3:]/255;c=A[...,:3]*light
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
def opener(t,T):
    """line 1a: the hand lets go, the heart falls over Jupiter"""
    b=globe(560,1560,1010,112+t*1.5,-6,sun=(-.35,-.5),roll=-14,bg=STARS.copy());i0=int(4.55*25)
    if not _hd:
        f=clip()[i0];r,h=key(f);ys,xs=np.where(r>.5);bx,by,bs=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,max(np.ptp(xs),np.ptp(ys))*1.12
        n,l,st,_=cv2.connectedComponentsWithStats((h>.3).astype('u1'));o=[q for q in range(1,n) if st[q,4]>400 and st[q,1]>by];m=np.isin(l,o).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),'u1'))
        m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1')).astype('f4'),(0,0),1.2);_hd.extend([f,m,bx,by,bs])
    f,h,bx,by,bs=_hd;k=660/bs;g0=.20;q=max(0,t-g0);c0=max(455,1100-k*(1080-bx));dx,dy=c0-k*bx+26*min(1,q*3),800-k*by-16*min(1,q*4)+6*np.sin(t*3);m=np.array([[k,0,dx],[0,k,dy]],'f4')
    fh=f.astype('f4')*h[...,None]*np.array([.92,1.,1.06],'f4');fh=cv2.warpAffine(fh,m,(W,H),flags=cv2.INTER_CUBIC);ah=cv2.warpAffine(h,m,(W,H))[...,None];b=b*(1-ah)+fh
    P=lambda u:(c0-60*min(u,1.6),800+80*u+330*u*u,660/(1+.5*u+.9*u*u))
    p=P(q);return put(b,*p,-4*np.sin(t*6)*(q==0)+q*62,prev=P(max(0,q-1/24)) if q else None)
def away(t,T):
    """line 1b: from above, the heart gets small over the clouds"""
    b=punch(fitp(rd_('PIA24972'),.42,.5,1180-70*t,8+2*t),1.2,1.25);u=t/T;S=lambda u:(560-90*u,900+120*u,430*(1-u)**1.5+46)
    sh=S(u);return put(b,*sh,40+110*u,haze=.28*u,tint=(120,165,205),prev=S(max(0,u-1/24/T)))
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
    u=t/T;b=punch(fitp(rd_('PIA21974') if 0 else rd_('PIA24972'),.27,.50,1130-60*u,-4),1.1,1.15);S=lambda u:(540+40*np.sin(u*3),520+620*u,560);return put(b,*S(u),-12+24*u,prev=S(max(0,u-1/24/T)))
def below(t,T):
    """line 16: tiny, far below"""
    u=t/T;b=punch(fitp(rd_('PIA24972'),.62,.5,1080-70*u,-5),1.15,1.2);return put(b,540-30*u,820+150*u,150*(1-u)**1.2+34,60+120*u,haze=.3*u,tint=(120,165,205))
def dusk(t,T):
    """lines 31, 32: other light, the heart gets smaller until it is a dot and gone"""
    u=t/T;im=rd_('PIA21984');b=punch(fitp(im,.56,.5,800-60*u,0),1.1,1.15)*np.array([1.0,.97,.97],'f4');b*=(1.0-.25*u);s=300*max(0,1-u)**1.35+9;c=(560-60*u,740+190*u)
    return put(b,*c,max(s,1),-20+200*u,light=.95) if s>3 else b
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
    u=ease((t-1.35)/(T-1.5));im=chim('chair1');h0,w0=im.shape[:2];w=w0*(.52-.02*t/T);cy=.57+.27*u;b=fitp(im,.50,cy,w);d=np.clip((yy/H-.35)*1.1,0,1)[...,None]*u;b=b*(1-.45*d);v=max(0,t-1.5)/(T-1.5);S=lambda v:(330+120*v,-260+1750*v**1.25,330-150*v);return put(b,*S(v),-30+150*v,haze=.22+.2*v,tint=(95,150,195),prev=S(max(0,v-1/24/T)))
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
def melt(t,T):
    """line 27a: the silver balloon gets holes in the heat and sags"""
    u=t/T;im=chim('chair2');b=fitp(im,.505,.466,im.shape[1]*.91);r=np.random.default_rng(8);n=sum(cv2.resize(r.random((5*2**o,3*2**o)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*.55**o for o in range(6));n=(n-n.min())/(n.max()-n.min())
    k=W/(im.shape[1]*.91);cx,cy=540,960+(.281-.466)*im.shape[0]*k;R=.396*im.shape[1]*k;d=np.hypot((xx-cx),(yy-cy)/1.04)/R;ins=np.clip((1-d)*40,0,1)
    sag=90*u*u*np.clip(1-d,0,1)+14*u*np.sin(xx/38+n*9)*ins;b=cv2.remap(b,(xx+.4*sag).astype('f4'),(yy-sag).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    th=.16+.46*u;q=n+.10*np.abs(d-.45);hole=np.clip((th-q)*34,0,1)*ins;rim=np.clip(1-np.abs(q-th-.012)*36,0,1)*ins
    sky=cv2.GaussianBlur(fitp(im,.5,.62,im.shape[1]*.9),(0,0),30)
    b=b*(1-rim[...,None]*.75)+np.array([20,70,170],'f4')*rim[...,None]*.75;b=b*(1-hole[...,None])+sky*hole[...,None];return b*np.array([.72,.88,1.08],'f4')
BR=np.array([[8,14,26],[40,78,128],[95,150,200],[190,222,242]],'f4')
def brown(g,k=1.):
    """grey cloud -> the colours of Jupiter's clouds"""
    x=np.clip(g,0,255)/85;i=np.minimum(x.astype('i4'),2);f=(x-i)[...,None];return (BR[i]*(1-f)+BR[i+1]*f)*k
def tinted(f,t,i0,z0,z1,T,up=0,k=1.,gain=1.,off=0,px=.5):
    q=frame(f,int(i0+t*30)).mean(2);h0,w0=q.shape;u=t/T;return brown(np.clip(fitp(q[...,None].astype('f4').repeat(3,2),px,.5+up*(u-.5),H and min(w0,h0*W/H)/(z0+(z1-z0)*u),0)[...,0]*gain+off,0,255),k)
def sink(t,T):return tinted('above',t,0,1.15,1.6,T,up=.12,gain=1.0,off=-35)
def deeper(t,T):return tinted('smoke2',t,10,1.0,1.5,T,gain=1.5,off=18,k=.9)*np.array([.6,.72,1.05],'f4')
def abyss(t,T):
    r=np.hypot((xx-540)/620,(yy-960)/900);return tinted('smoke',t,55,1.1,2.0,T,gain=1.5,k=.8)*np.array([.5,.62,.95],'f4')*np.clip(.08+.95*r,0,1.1)[...,None]
def wind(t,T):
    """line 21a: the real motion of the clouds, Cassini, in the colours of the planet"""
    q=frame('hot2',int(74+t*30)).mean(2);h0,w0=q.shape;q=q[int(h0*.235):int(h0*.66)];o=fitp(q[...,None].astype('f4').repeat(3,2),.42+.16*t/T,.5,q.shape[0]*W/H*.98)[...,0];return brown(np.clip((o-60)*1.35,0,255))
def reactor(t,T):
    im=pim('triga');return fitp(im,.5,.5,min(im.shape[1],im.shape[0]*W/H)*(.99-.12*t/T))*(1+.05*np.sin(t*9))*min(1.0,.5+t*2.2)*np.clip(.45+.8*yy/H,0,1)[...,None]
def dead(t,T):
    im=pim('triga');o=fitp(im,.5,.5,min(im.shape[1],im.shape[0]*W/H)*.80);k=np.clip((.55-t)/.3,0,1);return o*(.24+.76*k)*np.clip(.45+.8*yy/H,0,1)[...,None]
def pim(n):
    if n not in _rd:_rd[n]=cv2.imread(f'pho/{n}.jpg')
    return _rd[n]
def evening(t,T):
    """line 31: the heart is still falling, low light"""
    u=t/T;b=punch(fitp(rd_('PIA25691'),.5,.5,600-30*u,3),1.15,1.5)*np.array([.62,.80,1.12],'f4');S=lambda u:(380+170*u,520+430*u,260-70*u);return put(b,*S(u),-30+70*u,prev=S(max(0,u-1/24/T)),light=.95)
LEN=dict(opener=1.75,away=1.34,turn=1.35,approach=1.55,dive=2.75,europe=2.34,site=1.4,heavy=1.7,below=1.6,dusk=2.6,signal=2.4,melt=1.4,sink=1.6,deeper=2.1,abyss=1.4,wind=2.9,reactor=2.65,dead=.95,evening=2.15,nofloor=3.6,nosurf=2.2)
if __name__=='__main__':
    for a in sys.argv[1].split(','):
        T=LEN[a];f=globals()[a]
        if len(sys.argv)>2:cv2.imwrite(f'sheets/s_{a}.jpg',np.hstack([cv2.resize(f(T*float(q),T).clip(0,255).astype('u1'),(270,480),interpolation=cv2.INTER_AREA) for q in sys.argv[2].split(',')]));continue
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',a+'.mp4'],stdin=subprocess.PIPE);rng=np.random.default_rng(1)
        for i in range(int(np.ceil(T*24))+3):p.stdin.write((f(min(i/24,T),T)+rng.normal(0,1.2,(H,W,1))).clip(0,255).astype('u1').tobytes())
        p.stdin.close();p.wait();print(a,flush=True)

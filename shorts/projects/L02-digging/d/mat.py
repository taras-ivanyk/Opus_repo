"""The material world of the drawings: real photographs as stone, water, air and fire, one light from the upper right, thin clean lines on top.  1920x1080 or SIZE=1080x1920, colours BGR 0..1"""
import os,cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H=map(int,os.environ.get('SIZE','1920x1080').split('x'));UPR=H>W;D=os.path.dirname(os.path.abspath(__file__));F4='f4'
yy,xx=np.mgrid[0:H,0:W].astype(F4);YEL,BLU,WHI,ORA,GRY=(.25,.84,1.),(1.,.80,.45),(1.,1.,1.),(.25,.60,1.),(.78,.80,.82)
CX=1080 if not UPR else W*.58                                                  # the middle of every shaft; SIZE=1080x1920 makes the same places upright
DL=230 if not UPR else 80                                                                        # x of the depth line, the same in every picture
def ez(u):u=min(1.,max(0.,u));return u*u*(3-2*u)
def ez2(u):u=min(1.,max(0.,u));return u*u*u*(u*(6*u-15)+10)
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def mix(a,b,k):return a+(b-a)*k
# ---------------------------------------------------------------- photographs
_t={}
def mip(n,l=0):
    if (n,0) not in _t:_t[n,0]=cv2.imread(f'{D}/tex/{n}.jpg').astype(F4)/255
    for i in range(1,l+1):
        if (n,i) not in _t:a=_t[n,i-1];_t[n,i]=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
    return _t[n,l]
def tex(n,U,V,p,base=1.,ox=.5,oy=.5):
    """photograph n on the plane (U,V world units), p: screen pixels per unit, base: world size rule. Scale free: when the camera zooms, two sizes are blended, the grain stays alike"""
    e=math.log2(p*base);i=math.floor(e);f=e-i;f=f*f*(3-2*f);o=None
    for j,w in((i,1-f),(i+1,f)):
        if w<.01:continue
        q=2.**j/base;a=mip(n,0);l=0;
        while q/p>1.45 and l<4:q/=2;l+=1                                    # q texture pixels per unit
        a=mip(n,l);h,wd=a.shape[:2];k=2.**l
        s=cv2.remap(a,(U*q*1.+wd*ox).astype(F4),(V*q+h*oy).astype(F4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);o=s*w if o is None else o+s*w
    return o
def mantle(U,V,p,base=1.,ox=.5,oy=.5,deep=0.):                                 # the dark green-brown stone under the crust
    g=tex('green',U,V,p,base,ox,oy);b=tex('basalt',U,V,p,base,.5,.5).mean(2,keepdims=True)*1.35;l=g.mean(2,keepdims=True);g=(l+(g-l)*.52)**.86*.84
    return mix((g*.80+b*.32)*np.array([.72,.95,.96],F4),(b*.72+l*.42)*np.array([.56,.80,1.12],F4),deep)
_r=np.random.default_rng(7);_N=[_r.standard_normal(4096).astype(F4) for _ in range(6)]
def n1(z,k=0,o=5):                                                            # soft noise along one line, about -1..1
    z=np.asarray(z,F4);s=0;a=1.;t=0
    for i in range(o):
        q=z*2**i+k*37.7+i*11.3;b=np.floor(q);f=q-b;f=f*f*(3-2*f);b=b.astype(int);r=_N[(i+k)%6];s=s+a*(r[b%4096]*(1-f)+r[(b+1)%4096]*f);t+=a;a*=.55
    return s/t
_bl=[cv2.resize(_r.standard_normal((9*2**i,16*2**i)).astype(F4),(W,H),interpolation=cv2.INTER_CUBIC) for i in range(5)]
cloud=sum(b*.55**i for i,b in enumerate(_bl));cloud=(cloud-cloud.mean())/cloud.std()
def blur(a,s):
    if s>6:
        k=4 if s>14 else 2;q=cv2.resize(a,(a.shape[1]//k,a.shape[0]//k),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(a,(0,0),s)
def gauss(x,y,sx,sy=None):return np.exp(-((xx-x)/sx)**2-((yy-y)/(sy or sx))**2)
def light(cx=1180,cy=430,rx=980,ry=760,lo=.16,hi=1.12):cx,cy,ry=(cx,cy,ry) if not UPR else (CX+(cx-1080)*.5,cy*H/1080,ry*H/1080);return (lo+(hi-lo)*np.exp(-((xx-cx)/rx)**2-((yy-cy)/ry)**2))[...,None]
def over(f,c,m):
    m=m[...,None] if m.ndim==2 else m;return f*(1-m)+np.asarray(c,F4)*m
# ---------------------------------------------------------------- a round shaft cut open
def shaft(f,xl,xr,yt,yb,wall,amb=.20,key=.62,reach=900.,tilt=.15,round_=True,rim=.30):
    """xl,xr: edges for every screen row; wall: the stone at the back; returns picture, mask, u (-1..1 across), y of the back of the floor"""
    xl=np.broadcast_to(np.asarray(xl,F4),(H,))[:,None];xr=np.broadcast_to(np.asarray(xr,F4),(H,))[:,None];w=np.maximum(xr-xl,1.)
    u=np.clip(2*(xx-xl)/w-1,-1,1);c=np.sqrt(1-u*u);e=w*tilt*c if round_ else 0.
    m=np.clip(xx-xl+.5,0,1)*np.clip(xr-xx+.5,0,1)*np.clip(yy-yt+.5,0,1)*np.clip(yb-yy+.5,0,1)
    s=amb+key*np.clip(-.72*u+.42*c,0,1)**1.1;s=s*(.30+.95*np.exp(-np.clip(yy-yt,0,None)/reach))
    b=wall*s[...,None]
    d=np.maximum(xl-xx,xx-xr)                                                      # outside: the edge of the cut, a little dark around, bright where it meets the light
    yin=(yy>yt-1)&(yy<yb+1);ao=np.where(d>0,np.exp(-d/np.minimum(14,np.maximum(w*.25,3))),0)*yin*.34;f=f*(1-ao[...,None])
    hl=np.exp(-((xx-xl+1.2)/1.5)**2)*yin*rim;f=f+hl[...,None]*np.array([.75,.9,1.],F4)*np.clip(f.mean(2,keepdims=True)*2.2,0,1)
    return over(f,b,m),m,u,c,(yb-e)
# ---------------------------------------------------------------- lines and words
_f={};_w={}
def font(s,w=800):
    if (s,w) not in _f:_f[s,w]=ImageFont.truetype(f'{D}/../../../.cache/fonts/BarlowCondensed-{w}.ttf',s)
    return _f[s,w]
def text(f,s,x,y,size,col=WHI,a=1.,anchor='l',w=800):
    if a<=.004 or not s:return f
    k=(s,size,w)
    if k not in _w:
        F=font(size,w);b=F.getbbox(s);P=26;im=Image.new('L',(int(b[2]+2*P),int(size*1.0+2*P)),0);ImageDraw.Draw(im).text((P,P-size*.12),s,255,font=F);q=np.asarray(im).astype(F4)/255;_w[k]=(q,np.clip(cv2.GaussianBlur(q,(0,0),size*.11)*1.25,0,.72))
    q,sh=_w[k];h,wd=q.shape;x0=x-26 if anchor=='l' else x-wd/2 if anchor=='m' else x-wd+26;y0=y-h/2
    M=np.float32([[1,0,x0-math.floor(x0)],[0,1,y0-math.floor(y0)]]);x0,y0=math.floor(x0),math.floor(y0)
    if M[0,2] or M[1,2]:q,sh=[cv2.warpAffine(i,M,(wd+1,h+1)) for i in(q,sh)];h,wd=q.shape
    a0,b0=max(0,x0),max(0,y0);a1,b1=min(W,x0+wd),min(H,y0+h)
    if a1<=a0 or b1<=b0:return f
    q,sh=[i[b0-y0:b1-y0,a0-x0:a1-x0,None]*a for i in(q,sh)];r=f[b0:b1,a0:a1];r=r*(1-sh);f[b0:b1,a0:a1]=r*(1-q)+np.array(col,F4)*q;return f
def width(s,size,w=800):return font(size,w).getbbox(s)[2]
def line(f,p,q,col=WHI,w=3.,a=1.,shadow=.45):
    """one clean line between two points, any direction, soft ends"""
    if a<=0:return f
    (x0,y0),(x1,y1)=p,q;P=int(w*4+10);a0,a1=max(0,int(min(x0,x1))-P),min(W,int(max(x0,x1))+P);b0,b1=max(0,int(min(y0,y1))-P),min(H,int(max(y0,y1))+P)
    if a1<=a0 or b1<=b0:return f
    X,Y=xx[b0:b1,a0:a1],yy[b0:b1,a0:a1];dx,dy=x1-x0,y1-y0;L=dx*dx+dy*dy+1e-6;t=np.clip(((X-x0)*dx+(Y-y0)*dy)/L,0,1);d=np.hypot(X-x0-t*dx,Y-y0-t*dy)
    m=np.clip(w/2+.5-d,0,1)[...,None]*a;s=(np.exp(-(d/(w*1.6+2))**2)*shadow*a)[...,None];r=f[b0:b1,a0:a1]*(1-s);f[b0:b1,a0:a1]=r*(1-m)+np.array(col,F4)*m;return f
def dash(f,p,q,col=WHI,w=3.,n=22,g=15,a=1.,u=1.):
    p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);e=(q-p)/max(L,1e-6);i=0.
    while i<L*u:f=line(f,p+e*i,p+e*min(i+n,L*u),col,w,a,.3);i+=n+g
    return f
def arrow(f,p,q,col=WHI,w=5.,a=1.,h=22):
    p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p)
    if L<4 or a<=0:return f
    e=(q-p)/L;n=np.array([-e[1],e[0]]);h=min(h,L*.6);f=line(f,p,q-e*w*.4,col,w,a);f=line(f,q,q-e*h+n*h*.62,col,w,a);return line(f,q,q-e*h-n*h*.62,col,w,a)
def depth(f,y0,y1,num=None,ticks=(),col=WHI,a=1.,x=DL,size=92,ya=None):
    """the thread of the film: a thin line down from the surface, a short bar at its end, the number beside it. ticks: (y, text, alpha[, colour])"""
    if a<=0:return f
    f=line(f,(x,y0),(x,max(y0+1,y1)),WHI,3.5,a);f=line(f,(x-15,y0),(x+15,y0),WHI,3.5,a)
    for t in ticks:f=line(f,(x-9,t[0]),(x+9,t[0]),t[3] if len(t)>3 else WHI,3.,a*t[2]);f=text(f,t[1],x+32,t[0],56,t[3] if len(t)>3 else WHI,a*t[2]*.92,w=600)
    if num:f=line(f,(x-19,y1),(x+19,y1),col,5.,a);f=text(f,num,x+34,y1 if ya is None else ya,size,col,a)
    return f
def km(v):return f'{v:,.0f} km'
# ---------------------------------------------------------------- cut-outs
_c={}
def cut(n,h):
    h=int(round(h))
    if (n,h) not in _c:
        a=cv2.imread(f'{D}/tex/{n}.png',-1).astype(F4)/255;a[...,:3]*=a[...,3:];k=h/a.shape[0];a=cv2.resize(a,(max(1,round(a.shape[1]*k)),h),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);_c[n,h]=a
    return _c[n,h]
def put(f,a,x,y,tint=(1,1,1),al=1.,ang=0.,shadow=0.,anchor='foot'):
    """cut-out with its foot (or middle) at x,y"""
    h,w=a.shape[:2];ax,ay=(w/2,h) if anchor=='foot' else (w/2,h/2);R=int(math.hypot(w,h))+4 if ang else max(w,h)+4
    M=cv2.getRotationMatrix2D((ax,ay),ang,1.);x0,y0=int(math.floor(x))-R,int(math.floor(y))-R;M[0,2]+=x-x0-ax;M[1,2]+=y-y0-ay
    q=cv2.warpAffine(a,M,(2*R,2*R),flags=cv2.INTER_LINEAR);a0,b0=max(0,x0),max(0,y0);a1,b1=min(W,x0+2*R),min(H,y0+2*R)
    if a1<=a0 or b1<=b0:return f
    if shadow:
        s=cv2.GaussianBlur(q[...,3],(0,0),max(2,h*.03));s=np.roll(s,(int(h*.02),-int(h*.05)),(0,1));f[b0:b1,a0:a1]*=1-(s[b0-y0:b1-y0,a0-x0:a1-x0,None]*shadow)
    q=q[b0-y0:b1-y0,a0-x0:a1-x0]*al;f[b0:b1,a0:a1]=f[b0:b1,a0:a1]*(1-q[...,3:])+q[...,:3]*np.array(tint,F4);return f
# ---------------------------------------------------------------- the last touch
VIG=(1-.50*np.clip(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.66))**2,0,1.3))[...,None]
_g=[np.random.default_rng(i).standard_normal((H//1,W//1)).astype(F4)*.0115 for i in range(6)]
def finish(f,n=0,vig=1.):
    f=np.clip(f,0,None);f=np.where(f>.82,.82+.18*np.tanh((f-.82)/.18),f);f=f*(1-vig*(1-VIG)) if vig else f
    return f
def grain(f,n):return (np.clip(f+_g[n%6][...,None]*(.55+f.mean(2,keepdims=True)),0,1)*255+.5).astype('u1')

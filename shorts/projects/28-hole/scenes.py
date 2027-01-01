"""Our own pictures of Short 28.   scenes.py still NAME@SEC ...  |  scenes.py film NAME ...    Needs work/L02-digging/d (drawing functions and textures) and S (folder with hole2.png, land2.png, man_gen.png, man_land.png, bottle.png, sky.mp4)
Every scene: seconds and picture(t,T) -> BGR 0..1"""
import os,sys,math,subprocess,json
os.environ['SIZE']='1080x1920';HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/../L02-digging/d')
import cv2,numpy as np
import places
from places import *
from earth import earth,dot,RK,CMB,fire
from pieces import FALL,parcels
S=os.environ.get('S','/tmp/claude-0/s/550954152888/scratchpad/28')
SC={}
def scene(sec):
    def d(fn):SC[fn.__name__]=(sec,fn);return fn
    return d
_c={}
def memo(k,fn):
    if k not in _c:_c[k]=fn()
    return _c[k]
def load(p,f=1):return cv2.imread(p,f).astype(F4)/255
def place(f,a,x,y,h,ang=0.,bright=1.,blurk=0.,al=1.):                                       # cut-out a (BGRA 0..1 premultiplied), height h, middle at x,y
    s=h/a.shape[0];g=a
    if s<.5:g=memo(('p',id(a),round(math.log2(s))),lambda:cv2.GaussianBlur(a,(0,0),.45/2**round(math.log2(s))))
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),ang,s);M[0,2]+=x-a.shape[1]/2;M[1,2]+=y-a.shape[0]/2
    q=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_LINEAR);return f*(1-q[...,3:]*al)+q[...,:3]*bright*al
def jumper():
    def mk():
        a=load(S+'/man_gen.png',-1);b=a[...,3]>.3;Y,X=np.where(b);a=a[Y.min()-8:Y.max()+9,X.min()-8:X.max()+9];c=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);c=np.clip(c,0,1)
        hi=cv2.resize(load(S+'/hole2.png')[2*(Y.min()-8):2*(Y.max()+9),2*(X.min()-8):2*(X.max()+9)],(c.shape[1],c.shape[0]));al=ss(.35,.95,c[...,3]);r=hi.copy()
        return np.dstack([r*al[...,None],al]).astype(F4)
    return memo('man',mk)
HC=(1216.,1900.)                                                                            # the middle of the dark in hole2.png
def hole_bg():                                                                              # the same hole without the jumper: filled with the neighbouring part of its own wall
    def mk():
        b=load(S+'/hole2.png');a=cv2.resize(load(S+'/man_gen.png',-1)[...,3],(b.shape[1],b.shape[0]));m=cv2.dilate((a>.08).astype('u1'),np.ones((41,41)));m=cv2.GaussianBlur(m.astype(F4),(0,0),9)[...,None]
        R_=lambda g:cv2.warpAffine(b,cv2.getRotationMatrix2D(HC,g,1.),(b.shape[1],b.shape[0]),flags=cv2.INTER_CUBIC);Y,X=np.mgrid[0:b.shape[0],0:b.shape[1]].astype(F4);rr=ss(720,860,np.hypot(X-HC[0],Y-HC[1]))[...,None];q=R_(-95)*(1-rr)+R_(29)*rr;b=b*(1-m)+q*m
        s=np.zeros(b.shape[:2],F4);cv2.ellipse(s,(390,3090),(190,290),-25,0,360,1,-1);s=cv2.GaussianBlur(s,(0,0),22)[...,None];q=np.roll(b,(-420,-120),(0,1));return (b*(1-s)+q*s).astype(F4)
    return memo('hb',mk)
def hole_view(z,cx,cy,ang=0.):                                                              # zoom z: 1 = the picture as wide as the frame
    b=hole_bg();s=W/b.shape[1]*z;M=cv2.getRotationMatrix2D(HC,ang,s);M[0,2]+=cx-HC[0];M[1,2]+=cy-HC[1];return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
@scene(2.6)
def opener(t,T):
    u=t/2.35;z=1.02+.62*u**1.7;cx=540-10*u;cy=960;f=hole_view(z,cx,cy,-5*u)*1.06
    k=1/(1+.42*t*1.0+1.05*t*t);h=760*k;x=mix(cx,565,k);y=mix(cy,975,k);return np.clip(place(f,jumper(),x,y,h,6-24*u,1.05-.35*(1-k),al=1-ez((t-2.15)/.4)),0,1)
# ------------------------------------------------ the fall, seen from above: a round shaft in real stone
def walls():
    def mk():
        o=[]
        for n in('rock','basalt'):
            a=load(f'{D}/tex/{n}.jpg');h,w=a.shape[:2];e=w//5;r=np.linspace(0,1,e,dtype=F4)[None,:,None];a[:,:e]=a[:,:e]*r+a[:,-e:]*(1-r);a=a[:,:w-e];a=np.vstack([a,a[::-1]]);o.append(cv2.resize(a,(2048,4096),interpolation=cv2.INTER_AREA))
        return [o[0]*.75+o[1]*.35,None]
    w=memo('walls',mk)
    if w[1] is None:w[1]=[w[0]]+[cv2.GaussianBlur(w[0],(0,0),s) for s in(5,14)]
    return w[1]
def tunnel(z,cx=540.,cy=930.,spin=0.,thick=.0,col=(.95,.82,.66),glow=.0,hot=0.,k=1.35):
    dx,dy=xx-cx,yy-cy;r=np.sqrt(dx*dx+dy*dy)+2;d=640./r;th=(np.arctan2(dy,dx)/(2*np.pi)+spin)%1.
    u=(th*2048).astype(F4);v=((d*.16+z)%1.*4096).astype(F4);L=[cv2.remap(a,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP) for a in walls()];a=ss(.7,1.7,d)[...,None];b=ss(1.7,4.,d)[...,None]
    w=(L[0]*(1-a)+L[1]*a)*(1-b)+L[2]*b;lt=(.62+.55*np.clip((-dy+.55*dx)/r,-1,1)*.8+.15)[...,None];fade=np.exp(-np.clip(d-.45,0,None)/k)[...,None]
    w=w*lt*fade*1.9*ss(.30,.75,d)[...,None]**.5*np.array([1.,1.,1.02],F4)
    if thick>0:q=1-np.exp(-thick*np.clip(d-.35,0,None));g=(.30+.62*np.exp(-d/2.2))[...,None];w=w*(1-q[...,None])+np.array(col,F4)*g*q[...,None]
    return w
def mist(t,k,seed=0,sc=1.):                                                                 # slow veils passing upwards
    s=mip('sky',1).mean(2);h,w=s.shape;r=np.sqrt((xx-540)**2+(yy-930)**2)+40;th=np.abs(np.arctan2(yy-930,xx-540))/np.pi;v=(h*(.5+.25*np.log(r/300)*sc-t*.10)).astype(F4)
    a=cv2.remap(s,(th*w*.9).astype(F4),v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);return np.clip((a-.35)*1.6,0,1)[...,None]*k
def fall_scene(t,v,thick,h=520,col=(.95,.82,.66),m=.25,veil=0.,y=930,tilt=0.):
    f=np.mean([tunnel(.17+v*(t+j/72.),thick=thick,col=col,spin=.01*t) for j in range(3 if v>.25 else 1)],0);f=f+mist(t,veil)*np.array(col,F4)
    f=place(f,jumper(),540+14*math.sin(t*1.7),y+10*math.sin(t*2.3+1),h*(1+.02*math.sin(t*1.3)),tilt+5*math.sin(t*1.1),.95);return f*(1-min(.5,thick*.25)*.35)+np.array(col,F4)*min(.5,thick*.25)*.18
@scene(1.9)
def so_you(t,T):return fall_scene(t,.55,.0,h=620-40*t)
@scene(3.5)
def rush(t,T):return fall_scene(t,.95,.03,h=470+330*math.exp(-t*.9))
@scene(2.2)
def thicker(t,T):return fall_scene(t,.16-.03*t,.10+.55*ez(t/1.9),h=560,veil=.10+.25*ez(t/1.9))
@scene(2.3)
def heavy(t,T):return fall_scene(t,.035,1.15,h=560,col=(.80,.55,.25),veil=.35)
# ------------------------------------------------ the Earth cut open
@scene(2.3)
def through(t,T):
    R=430+95*ez(t/2.2);f=finish(earth(500,900,R,t,hole=13));return f
def minute(t):return 38.15*min(1,max(0,(t-.15)/3.35))
def fallE(t,cx,cy,R,s):
    m=minute(t);z=float(np.interp(m,FALL[:,0],FALL[:,1]));return cy-R+z/RK*R,m
@scene(4.2)
def fast(t,T):
    R=515;y,m=fallE(t,500,930,R,7);f=finish(earth(500,930,R,t,hole=13));return dot(f,500,y,10,190*math.sin(math.pi*m/38.2)+4)
@scene(4.2)
def out(t,T):
    R=1500+60*(t-2);cy=1010-R;y,m=fallE(t,520,cy,R,9);e=ez((t-3.45)/.5);y-=0;f=finish(earth(520,cy,R,t,hole=40));return dot(f,520,y+62*e,15,min(300,30+900*abs(minute(t+.06)-m)/2))
# ------------------------------------------------ rock
@scene(2.3)
def closing(t,T):
    places.CX=540;CX=540
    k=ez((t-.15)/1.75);g=lambda Y:190-k*(178*np.exp(-((Y-930)/330)**2)+40+14*n1(Y/60.,66));f,m=bore(t,lambda Y:np.maximum(g(Y),2),0,wb=380.);a=np.abs(xx-CX);G=g(yy[:,0])[:,None];lm=f.mean(2)
    wb=tex('web',(xx-CX)/300.,yy/300.,300.,1/260.,.35,.5).max(2);h=np.clip(.10+1.7*lm+.45*wb,0,.86);fl=fire(h*(.96+.04*np.sin(t*2+yy/200)))*.95;o=np.clip((a-G)/6,0,1)[...,None];f=f*(1-o)+(f*.35+fl*.72)*o
    places.CX=626.4;return finish(f)
@scene(2.3)
def cool(t,T):
    g=1-ez((t-.25)/1.1);w=470;c=540;l,r=c-w/2,c+w/2;V=(yy-t*60)/300.;f=tex('rock',(xx-c)/300.,V,300.,1/200.,.5,.45);lm=f.mean(2);f=f*np.array([1.05,1.02,.98],F4)*1.15;d=np.maximum(l-xx,xx-r)
    wb=tex('web',(xx-c)/300.,V,300.,1/260.,.35,.5).max(2);h=np.clip(.05+.55*blur(lm,9)+.95*lm**1.25+.34*wb,0,.90);f=f*(1-g)+fire(h)*g
    wl=tex('basalt',(xx-c)/300.,V,300.,1/300.,.3,.3);wl=(wl*.6+.2)*np.array([1.35,1.20,1.05],F4);f,m,u,q,_=shaft(f,np.full(H,l,F4),np.full(H,r,F4),-50,H+50,wl,.24,.70,4000.,0,False,.5)
    ed=np.exp(-((np.abs(xx-c)-w/2-5)/5.)**2);f=over(f,np.array([.70,.68,.64],F4),ed*.9);return finish(f)
# ------------------------------------------------ air in the shaft
AY=330;AW=430
def airs(t,p,dm,sq,lab):
    Z=(H+40-AY)/p;P=parcels(p,dm,Z,AY);n=len(P);ls=[];al=[];even=(H-AY)/max(1,n*.55)
    for j,y in P:
        lv=0
        while lv<4 and j%(2**(lv+1))==0:lv+=1
        a=float(ss(4,14,.4*p*2**lv/(1+j*dm)))
        if a>.03:ls.append(mix(AY+(y-AY)*.35+(j/n)*(H*1.5-AY)*.65,y,sq));al.append(a)
    f=air(t,AY,w=AW,dens=lambda y:(.30+.62*(1-np.exp(-np.clip(y-AY,0,None)/p/13.)))*(.55+.45*sq),lines=ls,lt=al,la=.95);return finish(f)
@scene(2.5)
def squeeze(t,T):return airs(t,105.,.0473*2,ez2(t/1.9),0)
@scene(3.6)
def doubles(t,T):
    p=36.;f=airs(t,p,.0473*2,1.,1)
    for i in range(4):
        b=ez((t-.72-.42*i)/.3);y=AY+6*(i+1)*p;f=line(f,(CX-AW/2-30,y),(CX-AW/2,y),WHI,4,b);f=text(f,f'{6*(i+1)} km',CX-AW/2-46-width(f'{6*(i+1)} km',74),y,74,WHI,b);f=line(f,(CX+AW/2+4,y),(CX+AW/2+34,y),YEL,5,b);f=text(f,f'×{2**(i+1)}',CX+AW/2+40,y,104,YEL,b)
    return f
@scene(3.7)
def solid(t,T):
    places.CX=540;CX=540;g=ez((t-1.55)/1.5);ys=mix(H+120,1120,g);f=air(t*2.5,-2400,w=640,dens=lambda Y:.72+.20*np.clip((Y-200)/900,0,1),solid=ys,grow=ez((t-2.4)/.9),sl=min(1,g*6));f=f*(1+.45*gauss(CX,250,420,800)[...,None]);places.CX=626.4;return finish(f)
# ------------------------------------------------ the landing (generated picture, the suit coloured like the jumper's)
RED=[(200,330),(215,285),(262,262),(330,258),(372,256),(345,285),(330,305),(345,335),(400,352),(455,350),(492,330),(497,306),(552,335),(556,372),(610,400),(640,450),(660,560),(694,690),(690,718),(655,722),(618,744),(604,758),(620,790),(620,960),(600,985),(590,1100),(574,1104),(560,1150),(520,1172),(470,1168),(440,1150),(452,960),(466,905),(430,830),(400,830),(385,900),(373,946),(388,968),(370,998),(325,1022),(285,1016),(252,992),(235,950),(265,780),(284,720),(280,640),(272,590),(262,562),(228,560),(160,470),(165,430)]   # the suit, traced on a 4x enlargement of land2.png from (1790,1430) on
DARK=[[(225,566),(262,558),(290,600),(268,628),(215,615)]]                                # left glove
HELM=[(360,225),(352,180),(366,130),(400,98),(445,86),(495,96),(530,130),(542,165),(532,205),(505,240),(478,258),(430,262),(392,248)]
def _poly(shape,P,sig,ox=1790,oy=1430):
    q=np.zeros((1440,960),np.uint8);cv2.fillPoly(q,[np.array(P,np.int32)],255,cv2.LINE_AA);q=cv2.resize(cv2.GaussianBlur(q.astype(F4)/255,(0,0),sig*4),(240,360),interpolation=cv2.INTER_AREA);o=np.zeros(shape,F4);o[oy:oy+360,ox:ox+240]=q;return o
def land():
    def mk():
        b=load(S+'/land2.png');l=b.mean(2);sil=ss(.66,.42,l);sil=np.maximum(sil,0)
        k=_poly(l.shape,RED,.9)*sil
        for P in DARK:k=k*(1-_poly(l.shape,P,.9))
        k=k[...,None];v=np.clip(l,0,.46);red=np.stack([v*.36+.03,v*.30+.015,np.clip(v*2.1+.12,0,.90)],-1);b=b*(1-k)+red*k
        h=_poly(l.shape,HELM,.7);Y,X=np.mgrid[0:l.shape[0],0:l.shape[1]].astype(F4);r=np.hypot((X-1906)/30.,(Y-1464)/31.);sh=.95-.33*ss(.35,1.45,r);h=(h*np.maximum(ss(.93,.70,l),_poly(l.shape,HELM,2.2)>.9))[...,None];b=b*(1-h)+(sh[...,None]*np.array([1.,.985,.97],F4))*h
        e=ss(2304,2190,np.arange(b.shape[0],dtype=F4))[:,None,None];return (b*e+np.array([.035,.028,.024],F4)*(1-e)).astype(F4)
    return memo('land',mk)
def landv(z,x,y,sy=960,sx=540):                                                             # z: output pixels per pixel of the big picture, (x,y) lies at the screen point (sx,sy)
    return cv2.warpAffine(land(),np.array([[z,0,sx-x*z],[0,z,sy-y*z]],F4),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def _fog(t,flip=True):
    def mk():
        c=cv2.VideoCapture(HERE+'/src/fog.mp4');o=[]
        while True:
            k,i=c.read()
            if not k:break
            o.append(cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA)[...,1])
        return o
    o=memo('fog',mk);x=t*25;i=int(x)%(len(o)-1);a=(o[i].astype(F4)*(1-x%1)+o[i+1].astype(F4)*(x%1))/255;return a[::-1] if flip else a
@scene(2.0)
def onair(t,T):return landv(.84+.06*t,1896,1610,1010)
@scene(2.0)
def onair2(t,T):return landv(2.3+.10*t,1896,1625,960)
@scene(2.6)
def refill(t,T):
    f=landv(1.02+.05*t,1896,1620,1060)*.92;a=_fog(t*1.5+1);b=cv2.resize(np.vstack([a,a[::-1]*0]),(W,H*2))[:H];sh=int((1-ez(t/1.5))*900);b=np.roll(b,-sh,0);b[H-sh:]=0;m=np.clip(b*1.15,0,1)*ss(1750,900,yy);g=m[...,None]*.88;return f*(1-g)+np.array([.97,.94,.91],F4)*g*(.45+.6*b[...,None])
@scene(2.4)
def bottom(t,T):z=1.5-.66*ez2(t/2.1);return landv(z,1896,1620,1010+60*(1.5-z))
@scene(2.6)
def airin(t,T):                                                                              # real vapour of liquid nitrogen, bent round, runs over the rim into the hole
    t=t*.8;z=1.02+.05*t;cx,cy=540,960;f=hole_view(z,cx,cy,2*t);dx,dy=xx-cx,yy-cy;r=np.sqrt(dx*dx+dy*dy);th=np.arctan2(dy,dx)/np.pi;q=0
    for sh in(0.,1.):
        a=_fog(t*1.6+1+sh*4,False);u=(np.abs(((th+sh*.5+1)%2)-1)*539).astype(F4);v=((r/760)*700+150).astype(F4);q=np.maximum(q,cv2.remap(a,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101))
    m=np.clip(q*1.9-1.45*ss(560,110,r),0,1)*ss(790,600,r)*ss(30,210,r);m=(m*(.35+.65*ez(t/.9)))[...,None]*.9;return f*(1-m)+np.array([.99,.96,.93],F4)*m*(.5+.55*q[...,None])
# ------------------------------------------------ the water in the bottle
@scene(2.8)
def freeze(t,T):
    b=memo('bb',lambda:load(HERE+'/../L02-digging/src/64_a_bottle.jpg'));a=memo('ba',lambda:load(S+'/bottle.png',-1)[...,3]);h,w=b.shape[:2];Y,X=memo('yx',lambda:np.where(a>.5));x0,x1,y0,y1=X.min(),X.max(),Y.min(),Y.max();z=1130/(y1-y0)*(1+.05*t)
    M=np.array([[z,0,540-(x0+x1)/2*z],[0,z,900-(y0+y1)/2*z]],F4);f=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);m=cv2.warpAffine(a,M,(W,H));yt=(y0-(y0+y1)/2)*z+900;yb=(y1-(y0+y1)/2)*z+900
    fr=tex('frost',(xx-540)/300,(yy-900)/300,300.,1/300.,.5,.5);n=tex('web',(xx-540)/300,(yy-900)/300,300.,1/200.,.4,.5).mean(2);n=(n-n.mean())/n.std();e=ez2((t-.55)/1.75);d=(yy-yt)/(yb-yt);k=ss(0,.05,e*1.25-d+.06*n-.02)*ss(.14,.17,d)*m
    l=f.mean(2,keepdims=True);ice=np.clip((fr-.35)*.95+.42+l*.30,0,1)*np.array([1.04,.98,.92],F4);f=f*(1-k[...,None]*.90)+ice*k[...,None]*.90;return f
# ------------------------------------------------ how far it still is
@scene(4.2)
def togo(t,T):
    u=ez2((t-.15)/1.9);R=2600*(470/2600)**u;y0=560-50*u;f=finish(earth(560,y0+R,R,t,hole=46*(R/2600)**.7));y3=y0+300/RK*R;w=46*(R/2600)**.7/2
    f=over(f,np.array([.98,.96,.93],F4),np.clip(w-np.abs(xx-560)+.5,0,1)*np.clip(yy-y3+.5,0,1)*np.clip(y3+max(5,10*R/2600)-yy,0,1))
    x=150;f=line(f,(x,y0),(x,y3),YEL,7);f=line(f,(x-18,y0),(x+18,y0),YEL,5);f=line(f,(x-18,y3),(x+18,y3),YEL,5);a=ez((t-.7)/.7);yc=y0+R
    if a>0:f=dash(f,(x,y3+8),(x,min(H+40,yc)),WHI,4,22,15,a)
    if yc<H:f=line(f,(x-18,yc),(x+18,yc),WHI,5,a)
    return f
@scene(3.0)
def sky_(t,T):                                                                               # the well from below, with a real blue sky in its opening
    b=memo('wl',lambda:load(HERE+'/../L02-digging/src/68_b_well.jpg'));h,w=b.shape[:2];z=1.0+.05*t;s=H/h*z*1.02;c=memo('wc',lambda:(lambda g:(np.where(g)[1].mean(),np.where(g)[0].mean()))(b.mean(2)>.5))
    M=np.array([[s,0,540-c[0]*s],[0,s,880-c[1]*s]],F4);f=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);l=f.mean(2);m=ss(.38,.60,l)
    def mk():
        q=cv2.VideoCapture(S+'/sky.mp4');o=[]
        while len(o)<200:
            k,i=q.read()
            if not k:break
            o.append(i)
        return o
    o=memo('sk',mk);i=o[min(len(o)-1,int(t*48))].astype(F4)/255;i=i[0:330,430:1100];g=cv2.resize(i,(1380,680),interpolation=cv2.INTER_CUBIC)
    S_=np.zeros((H,W,3),F4);S_[880-340:880+340]=g[:,150:1230];S_=cv2.warpAffine(g,np.array([[1.15,0,540-690*1.15],[0,1.15,880-340*1.15]],F4),(W,H),borderMode=cv2.BORDER_REFLECT_101)
    f=f*np.array([1.25,1.08,.98],F4)*1.7;rim=blur(m.astype(F4),60)[...,None];f=f+rim*np.array([.30,.20,.12],F4)*.5*(1-m[...,None]);return f*(1-m[...,None])+S_*m[...,None]
def still(j):
    n,t=j.split('@');cv2.setNumThreads(1);f=SC[n][1](float(t),SC[n][0]).astype(F4);o=f'{S}/st/{n}_{float(t):04.1f}.jpg';cv2.imwrite(o,grain(f,0));return o
def film(j):
    n,a,b=j;cv2.setNumThreads(1);o=f'{S}/st/part_{n}_{a:04d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-threads','1','-crf','14','-preset','fast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(grain(SC[n][1](i/24,SC[n][0]).astype(F4),i).tobytes())
    p.stdin.close();p.wait();return n,a
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor;import time
    os.makedirs(S+'/st',exist_ok=True);m,A=sys.argv[1],sys.argv[2:];t0=time.time()
    with ProcessPoolExecutor(3) as p:
        if m=='still':print(*p.map(still,A),sep='\n')
        else:
            A=A or list(SC);J=[(n,a,min(round(SC[n][0]*24),a+24)) for n in A for a in range(0,round(SC[n][0]*24),24)]
            for r in p.map(film,J):pass
            for n in A:
                q=sorted(x for x in os.listdir(S+'/st') if x.startswith(f'part_{n}_'));open(f'{S}/st/{n}.txt','w').write(''.join(f"file '{S}/st/{x}'\n" for x in q));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{S}/st/{n}.txt','-c','copy',f'{HERE}/{n}.mp4'],check=True);[os.remove(f'{S}/st/{x}') for x in q]
            print(len(J),round(time.time()-t0),'s')

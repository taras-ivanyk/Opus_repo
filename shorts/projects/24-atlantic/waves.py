"""Two wave heights on one calm picture: the harbour lighthouse of Port Tudy, island of Groix, Brittany (Pexels 20207103). Its tower is 10 m tall (white, one red band near the base, red lantern: ibiblio.org/lighthouse/frmbh.htm) = rows 585-90 of the
photo at 1500 pixels width, so 49.5 pixels are one metre at the distance of the tower; the water there lies in row 913 (horizon in row 490, foot of the nearer wall in row 965). Drawn by us: waves of 4.6 m (Hood Canal, 1979) and 29.1 m (RRS Discovery, 2000), true to scale,
their surface has the foam of a real storm sea (Pexels 1582317). The sea in front of the photo is real footage (Pexels 856204) in the colours of the photo, the sky above it is continued.
-> low.mp4 (N1 frames), high.mp4 (N2 frames);  waves.py low 1.0 = one picture"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
N1,N2=52,43;PM,BASE,HOR=49.5,913.,490.;YEL=(255,214,64);WH=(255,255,255);rnd=np.random.default_rng(3);sm=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
ph=cv2.imread('src/px_20207103.jpg');U=.5*ph.shape[1]/1500;ph=cv2.resize(ph,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).astype('f4');H0,W0=ph.shape[:2];SKY,SEA,SI=1900,60,90
ph=ph*1.0;gb=lambda a,s:cv2.GaussianBlur(a[None].repeat(3,0),(0,0),s,borderType=cv2.BORDER_REPLICATE)[1]
c0=gb(ph[:24].mean(0),150);c1=gb(ph[300:340].mean(0),300);g=(c0-c1)/308;d=np.arange(SKY,0,-1,dtype='f4')[:,None,None];L=330.;up=c0[None]+gb(g,400)[None]*L*(1-np.exp(-d/L));up=np.clip(up,18,255);up=up.mean(2,keepdims=True)*.10+up*.90+rnd.normal(0,1.3,(SKY,W0,1))
can=np.vstack([up,ph,ph[-1:].repeat(SEA,0)]);can=cv2.copyMakeBorder(can.astype('f4'),0,0,SI,SI,cv2.BORDER_REFLECT_101);can2=cv2.resize(can,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
# the sea in front: real footage, light and dark from there, colours from the photo
wp=ph[int(820*U):int(985*U),int(20*U):int(540*U)];MU=np.median(wp.reshape(-1,3),0);SD=float(cv2.GaussianBlur(wp.mean(2),(0,0),1.2).std())
FO=[];cap=cv2.VideoCapture('calmsea.mp4');R0,C0,k=1390,900,0            # only the part that is needed, small numbers: the clip is 4K
while len(FO)<N1+N2+2:
    ok,f=cap.read()
    if not ok:break
    q=f[R0:,C0:2940].astype('f4').mean(2);e=q-cv2.GaussianBlur(q,(0,0),70)
    if not k:k=float(e.std())
    FO.append(np.clip(np.tanh(e/k*.75)/.75*80,-127,127).astype('i1'))
cap.release()
# surface of the drawn waves: foam streaks of a real storm sea
cap=cv2.VideoCapture('stormA.mp4');cap.set(cv2.CAP_PROP_POS_MSEC,420);q=cap.read()[1][0:600].astype('f4').mean(2);q=cv2.GaussianBlur(q,(0,0),1.3)-cv2.GaussianBlur(q,(0,0),34);TX=np.clip(q/q.std(),-2.2,3.2);TX=np.hstack([TX,TX[:,::-1]]);TX=np.vstack([TX,TX[::-1]])
nz=lambda n,a,o=4:(lambda q:(q-q.mean())/q.std())(sum(cv2.resize(rnd.random((1,max(2,int(a*2**k)))).astype('f4'),(n,1),interpolation=cv2.INTER_CUBIC)[0]*.55**k for k in range(o)))
NX,NY,NZ=nz(8000,60,5),nz(8000,34,4),nz(8000,70,2)
def view(t,z,by,cx):                                               # z output pixels per world pixel (photo 1500 wide), by = screen row of the water at the tower, cx = world column in the middle
    k=z/U;src=can
    if k<.5:src,k=can2,k*2
    s=z/k;A=np.float32([[k,0,540-cx*z-SI*(U/s)*k/U*0-SI*k*(1 if src is can else .5)],[0,k,by-BASE*z-SKY*k*(1 if src is can else .5)]]);im=cv2.warpAffine(src,A,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    X=(np.arange(1080,dtype='f4')-540)/z+cx;Y=(np.arange(1920,dtype='f4')-by)/z+BASE;xx,yy=np.meshgrid(X,Y)
    e=cv2.remap(FO[min(len(FO)-1,int(t*24+.5))].astype('f4')/80,1020+(xx-750)*.9,982-R0+(yy-HOR)*.9,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    dk=np.interp(Y,(900,1000,1250,1700),(1.,.95,.62,.30)).astype('f4')[:,None,None];sea=(MU[None,None]*1.02+e[...,None]*SD*1.35*np.array([1.05,1.,.85],'f4'))*dk
    left=1-sm(xx,540,625);n=np.interp(xx,np.arange(8000)-3000.,NX).astype('f4')*7;n2=np.interp(xx*.55+yy*.35,np.arange(8000)-3000.,NY).astype('f4')*9;a=left*sm(yy+n,900,975)+(1-left)*sm(yy+n+n2,958,996);im=im*(1-a[...,None])+np.clip(sea,0,255)*a[...,None];return im,xx,yy
def shape(x,H,xc,wb,wf):dd=x-xc;w=np.where(dd<0,wb,wf);return H*np.exp(-.6*(np.abs(dd)/w)**1.5)
def wave(im,xx,yy,h,z,by,t,big):                                   # h = height of the water in metres above the calm sea, for every column
    X=xx[0];rip=(.10+.20*big)*np.sin(X/(31+34*big)+t*4.2)+(.05+.12*big)*np.sin(X/(13.+16*big)-t*5.3)+(.07+.30*big)*np.interp((X-90*t)*(1.2-.75*big),np.arange(8000)-3000.,NZ);hh=np.where(h>.05,h+rip*np.clip(h/2,0,1),0);yt=BASE-hh*PM;dd=yy-yt[None].astype('f4')      # world pixels below the surface
    on=np.clip(dd*z+.5,0,1)*np.clip(hh/.6,0,1)[None];nl=np.interp(X+40*t,np.arange(8000)-3000.,NY).astype('f4')[None]
    low=1-sm(yy+24*nl,BASE+8,BASE+(150 if not big else 210));D=dd*(1. if not big else .62)
    col=np.stack([np.interp(D,(0,30,130,420,1000),v) for v in ((214,186,142,92,58),(196,150,98,54,32),(120,84,38,15,8))],-1).astype('f4')
    v=np.maximum(yy-(BASE-h*PM)[None].astype('f4'),0);tv=(v+30)**.86*(2.0 if not big else 1.25)+60*t;tu=(xx-150*t+ .12*v)*(1.55 if not big else 1.05)+900;tx=cv2.remap(TX,(tu%3839).astype('f4'),(tv%1199).astype('f4'),cv2.INTER_LINEAR)
    fade=np.exp(-D/520)*.8+.2;col=col*(1+.17*tx*fade)[...,None]+(np.clip(tx-.9,0,2)*fade*46)[...,None]*np.array([1.,.98,.92],'f4')
    a=(np.interp(D,(0,40,200),(.90,.74,.78 if not big else .74)).astype('f4')*on*low)[...,None];im=im*(1-a)+np.clip(col,0,255)*a
    th=(5.5+2.4*np.interp((X-60*t)*3.1,np.arange(8000)-3000.,NY))*(1 if not big else 1.7);th=np.clip(th,2.5,20)[None]*np.clip(hh/2,0,1)[None]+.01
    fo=np.exp(-(np.maximum(0,np.abs(dd-th*.8)-th*.35)/(th*.55))**2)*on.clip(0,1)+np.exp(-np.maximum(dd,0)/(th*5.5))*np.clip(tx*.55+.12,0,1)*on;fo=np.clip(fo,0,1)*low*np.clip(hh/1.2,0,1)[None]
    return im*(1-.95*fo[...,None])+np.array([255,252,246],'f4')*.95*fo[...,None]
def vline(im,x,y0,y1,c,w=7):
    c=tuple(float(v) for v in c[::-1])
    for col,ww in (((10.,12.,16.),w+7),(c,w)):
        cv2.line(im,(x,int(y0)),(x,int(y1)),col,ww,cv2.LINE_AA)
        for yv,sg in ((y0,1),(y1,-1)):
            for dx_ in (-20,20):cv2.line(im,(x,int(yv)),(x+dx_,int(yv+sg*27)),col,ww,cv2.LINE_AA)
Z1,B1,X1=1.15,1235,690.;XC=430.
small=lambda x,t:shape(x,4.6,-1150+(XC+1150)*ease((t+.06)/.80)+24*max(0,t-.6),900,640)
def low(t):
    u=t/(N1/24);z=Z1*(1+.02*u);im,xx,yy=view(t,z,B1,X1);im=wave(im,xx,yy,small(xx[0],t),z,B1,t,0);xs=540+(XC+24*max(0,t-.6)-X1)*z;y=B1-4.6*PM*z
    a=ease((t-.68)/.2)
    if a>0:h=ease((t-.62)/.3);vline(im,int(xs),B1-(B1-y-12)*h,B1,WH)
    a=ease((t-.80)/.16)
    if a>0:C.paste(im,C.text_layer((('UNDER 5 m',WH),),122,800,520),xs+50,y-92,.86+.14*C.back(a),a)
    return im
def high(t):
    t0=N1/24;q=ease((t-.02)/1.0);z=Z1*1.02*(.72/(Z1*1.02))**q*(1-.006*max(0,t-1.0));by=B1+(1300-B1)*q;cx=X1+(752-X1)*q;im,xx,yy=view(t+t0,z,by,cx);G=440.;xg=-2300+(G+2300)*ease((t-.0)/1.08)+22*max(0,t-1.0)
    h=np.maximum(small(xx[0],t0+t)*(1-ease((t-.3)/.5)),shape(xx[0],29.1,xg,1500,1150));b=ease((t-.05)/.5);im=wave(im,xx,yy,h,z,by,t0+t,1 if t>.0 else 0);y5=by-5.0*PM*z;y=by-29.1*PM*z
    a=ease((t-.45)/.25)
    if a>0:
        j=im[int(y5)-6:int(y5)+7].copy()
        for x in range(0,1080,44):cv2.line(im,(x,int(y5)),(x+24,int(y5)),(255.,255.,255.),4,cv2.LINE_AA)
        im[int(y5)-6:int(y5)+7]=im[int(y5)-6:int(y5)+7]*a+j*(1-a)
        C.paste(im,C.text_layer((('5 m',WH),),74,800,300),100,y5-46,1,a)
    a=ease((t-.72)/.25)
    if a>0:xs=540+(xg-cx)*z;h_=ease((t-.70)/.35);vline(im,int(xs),by-(by-y-14)*h_,by-4,YEL);C.paste(im,C.text_layer((('29.1 m',YEL),),190,800,640),xs+312,y+262,.86+.14*C.back(a),a)
    return im
if __name__=='__main__':
    if len(sys.argv)>2:
        for t in sys.argv[2:]:cv2.imwrite(f'{sys.argv[1]}_{float(t):.2f}.jpg',np.clip({'low':low,'high':high}[sys.argv[1]](float(t)),0,255).astype('u1'),[1,92])
    else:
        from concurrent.futures import ProcessPoolExecutor
        cv2.setNumThreads(1)
        for f,n in ((low,N1),(high,N2)):
            if len(sys.argv)==2 and f.__name__!=sys.argv[1]:continue
            v=Out(f.__name__+'.mp4')
            with ProcessPoolExecutor(3) as p:
                for im in p.map(f,[i/24 for i in range(n)]):v.add(im)
            v.end();print(f.__name__)

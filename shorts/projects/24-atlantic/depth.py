"""Own drawing, everything true to scale: the Atlantic cut open. 3,646 m of water (average depth, NOAA), a suspension bridge with the longest span there is (2,023 m, towers 318 m above the water, like the 1915 Canakkale Bridge),
its towers go down to the sea floor; between them four times the Burj Khalifa (828 m, cut out of a real photo, burjcut.py). Sky and top of the water: Pexels 856204. -> depth.mp4;  depth.py 0.2 1.0 = only these moments as pictures
dive.mp4 (depth.py dive): the same sea and the same bridge, the camera goes down along one tower to the sea floor (31 frames)"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
D,SPAN,TOP,B=3646.,2023.,318.,828.                                 # metres
X1=1040.;T=float(52/24)                                            # nearest tower of the bridge to the right of the stack; length in seconds
rnd=np.random.default_rng(5);YEL=(255,214,64);WH=(255,255,255)
def noise(h,w,a,b,o=5):n=sum(cv2.resize(rnd.random((max(2,int(a*2**k)),max(2,int(b*2**k)))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*.55**k for k in range(o));return (n-n.mean())/n.std()
def mips(im,n=4):
    L=[im.astype('f4')]
    for _ in range(n):L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
def put(img,L,k,x,y,tint=None):                                    # sprite L (premultiplied BGRA, mip levels), k = output pixels per sprite pixel, its upper left corner at (x,y)
    n=0
    while n+1<len(L) and k*2**(n+1)<=1.0:n+=1
    s=L[n];q=k*2**n;A=np.float32([[q,0,x+(q-1)/2],[0,q,y+(q-1)/2]]);o=cv2.warpAffine(s,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    c=o[...,:3] if tint is None else o[...,:3]*tint;img*=1-o[...,3:];img+=c
# --- the tower: real photo, cut out
b=cv2.imread('src/burj.png',-1).astype('f4');b=b[44:2066];a=b[...,3:]/255;PXM=len(b)/B;g=b[...,:3];g=255*np.clip((g/255)**.72*1.22,0,1);burj=mips(np.dstack([g*a,a]),5)
# --- the bridge at 1 pixel per metre, x from -3300 to 4300, y from the floor to 340 m above the water
BX,BW,BH=-3300,7600,int(D+340);S2=1;br=np.zeros((BH,BW,4),'f4');Y=lambda m:BH-m
def quad(P,c,al=1.):                                               # only the box around the shape is touched: the canvas is large
    P=np.array(P,'f4');x0,y0=np.maximum(0,np.floor(P.min(0)).astype(int)-2);x1,y1=np.minimum((BW,BH),np.ceil(P.max(0)).astype(int)+3)
    if x1<=x0 or y1<=y0:return
    m=np.zeros((y1-y0,x1-x0),'f4');cv2.fillPoly(m,[np.round((P-(x0,y0))*16).astype('i4')],1.,cv2.LINE_AA,4);m=m[...,None]*al;r=br[y0:y1,x0:x1];r[...,:3]=r[...,:3]*(1-m)+np.array(c[::-1],'f4')*m;r[...,3:]=r[...,3:]*(1-m)+m
RED,REDD,CON,COND=(214,72,44),(150,44,30),(196,192,182),(120,122,122)
deck=D+76
for x in (X1-2*SPAN,X1-SPAN,X1,X1+SPAN):
    u=x-BX;w0,w1=64,38
    quad([(u-w0,Y(0)),(u-w1,Y(D+8)),(u+w1,Y(D+8)),(u+w0,Y(0))],CON);quad([(u+w0*.25,Y(0)),(u+w1*.25,Y(D+8)),(u+w1,Y(D+8)),(u+w0,Y(0))],COND)
    for h in range(200,int(D),200):quad([(u-w0-4,Y(h)),(u+w0+4,Y(h)),(u+w0+4,Y(h+14)),(u-w0-4,Y(h+14))],(88,92,96),.55)
    quad([(u-w0-46,Y(0)),(u-w0-20,Y(70)),(u+w0+20,Y(70)),(u+w0+46,Y(0))],COND)
    quad([(u-20,Y(D+8)),(u-15,Y(D+TOP)),(u+15,Y(D+TOP)),(u+20,Y(D+8))],RED);quad([(u+4,Y(D+8)),(u+3,Y(D+TOP)),(u+15,Y(D+TOP)),(u+20,Y(D+8))],REDD)
for x in (X1-2*SPAN,X1-SPAN,X1):                                   # main cable (parabola) and hangers
    xs=np.linspace(0,SPAN,120);ys=deck+16+(D+TOP-4-deck-16)*((xs-SPAN/2)/(SPAN/2))**2;P=[(x-BX+p,Y(q)) for p,q in zip(xs,ys)]
    quad(P+[(p,q+11) for p,q in P[::-1]],RED)
    for p in np.arange(60,SPAN,62):q=deck+16+(D+TOP-4-deck-16)*((p-SPAN/2)/(SPAN/2))**2;u=x-BX+p;quad([(u-1.6,Y(q)),(u+1.6,Y(q)),(u+1.6,Y(deck)),(u-1.6,Y(deck))],RED,.75)
quad([(0,Y(deck+7)),(BW,Y(deck+7)),(BW,Y(deck-9)),(0,Y(deck-9))],REDD);quad([(0,Y(deck+7)),(BW,Y(deck+7)),(BW,Y(deck+1)),(0,Y(deck+1))],RED)
bridge=mips(br,4);del br
# --- sea floor: sediment and rock, 1 pixel = 2 m
FW,FH=3800,1500;top=(noise(1,FW,1,9,5)[0]*9).astype('f4');n1=noise(FH,FW,5,10,7);n2=noise(FH,FW,26,9,5);yy=np.arange(FH,dtype='f4')[:,None];dep=yy-26-top[None]
n3=noise(FH,FW,190,240,3);n4=cv2.GaussianBlur(rnd.normal(0,1,(FH,FW)).astype('f4'),(0,0),.8);n4/=n4.std();strata=np.sin((dep+16*n1)/17)*np.clip(1-dep/900,0,1)          # sand: grain, lumps, layers
lay=np.clip(dep/70,0,1)[...,None];f=(np.array([104,128,142],'f4')*(1-lay)+np.array([50,64,76],'f4')*lay)*(1+.07*n1+.07*n2+.10*n3+.10*n4+.07*strata)[...,None]*(1.25-.55*np.clip(dep/600,0,1))[...,None];f+=60*np.exp(-(dep/5)**2)[...,None]*np.array([.9,1,1],'f4')
for _ in range(900):                                              # stones in the ground
    u,v,r=rnd.uniform(0,FW),rnd.uniform(40,560),rnd.pareto(2.2)*3+2.5;r=min(r,15);c=rnd.uniform(.7,1.35);k=(float(62*c),float(78*c),float(90*c));e=(int(r*16),int(r*rnd.uniform(.5,.8)*16));g0=rnd.uniform(-25,25)
    cv2.ellipse(f,(int(u*16),int((v+r*.35)*16)),e,g0,0,360,(22.,28.,34.),-1,cv2.LINE_AA,4);cv2.ellipse(f,(int(u*16),int(v*16)),e,g0,0,360,k,-1,cv2.LINE_AA,4)
al=np.clip(dep+.5,0,1)[...,None];floor=mips(np.dstack([np.clip(f,0,255)*al,al]),3)
# --- light in the water
deepc=lambda d:np.stack([np.interp(d,(0,500,1600,3646),v) for v in ((206,168,112,66),(150,102,54,27),(56,30,14,8))],-1).astype('f4')      # blue, green, red at a depth in metres
rays=np.clip(cv2.GaussianBlur(cv2.resize(rnd.random((1,46)).astype('f4'),(2400,1),interpolation=cv2.INTER_CUBIC),(0,0),12)[0]-.42,0,1)*2.2
cap=cv2.VideoCapture('calmsea.mp4');sk=[cap.read()[1] for _ in range(66)];HZ=int(2160*.4545)
spec=rnd.random((260,4))
def frame(t,cam=None):
    q=ease((t-.10)/1.32);s=1.06*(.24/1.06)**q*(1-.012*max(0,t-1.3));fy=1255+30*q;sx=540-150*q
    if cam:s,fy,sx=cam
    Xs=lambda m:sx+m*s;Ys=lambda m:fy-m*s
    im=np.zeros((1920,1080,3),'f4');d=D-(fy-np.arange(1920,dtype='f4'))/s;im[:]=deepc(np.clip(d,0,D))[:,None]
    yy,xx=np.mgrid[0:1920,0:1080].astype('f4');dd=np.clip(d,0,None)[:,None];r=np.interp((xx+.35*(yy-Ys(D))+240+18*t).ravel()%2400,np.arange(2400),rays).reshape(1920,1080);im+=(r*np.exp(-dd/520))[...,None]*np.array([74,66,44],'f4')
    lamp=np.exp(-((xx-(540 if cam else sx))/(330*s/.24*.55+150 if not cam else 420))**2)[...,None]*np.clip(dd/D,0,1)[...,None];im+=lamp*np.array([34,24,10],'f4')          # the stack is a little brighter than the water around it
    put(im,floor,(2 if not cam else 1)*s,Xs(-3800+0) if not cam else 540-1900*s,Ys(0)-26*(2 if not cam else 1)*s)
    dark=(.50+.50*np.exp(-np.clip(d,0,None)/1500))[:,None,None]*np.array([1.05,.96,.80],'f4');dark=np.where(d[:,None,None]<0,1.,dark)
    put(im,bridge,s,Xs(BX),Ys(BH),dark)
    lit=(.80+.20*np.exp(-np.clip(d,0,None)/1200))[:,None,None]*np.array([1.02,.98,.90],'f4')
    for i in range(0 if cam else 4):put(im,burj,s/PXM,Xs(0)-270*s/PXM+10*s,Ys((i+1)*B),lit)
    for x,y,z,p in spec:                                          # small particles give the water depth
        X=(x*1300+9*t*(z+.3)+(sx-540)*z)%1300-110;Y2=(y*2100-30*t*(z+.2)+(fy-1255)*3*z)%2100-90;dm=D-(fy-Y2)/s
        if 60<dm<D-10:cv2.circle(im,(int(X*16),int(Y2*16)),int((.8+1.7*z)*16),tuple(float(v) for v in np.minimum(255,im[int(np.clip(Y2,0,1919)),int(np.clip(X,0,1079))]+26+26*p)),-1,cv2.LINE_AA,4)
    ys=Ys(D)
    if ys>0:                                                       # above the water: real sky, a narrow strip of real sea up to the cut
        f=sk[min(len(sk)-1,int(t*24))];z=1080/(3840*(.62 if not cam else .30));e=int(ys)+1;strip=max(6,int(150*s));x0,x1=((.30,.92) if not cam else (.42,.72));sky=cv2.resize(f[:HZ,int(3840*x0):int(3840*x1)],(1080,int(HZ*z)),interpolation=cv2.INTER_AREA).astype('f4');sea=cv2.resize(f[HZ:HZ+520,int(3840*.30):int(3840*.92)],(1080,strip),interpolation=cv2.INTER_AREA).astype('f4')
        P=np.vstack([sky,sea]);P=P[-e:] if len(P)>=e else np.vstack([np.repeat(P[:1],e-len(P),0),P]);keep=np.zeros((1920,1080,3),'f4');keep[:e]=P*np.array([1.,.98,.95],'f4');j=im.copy();j[:e]=keep[:e]
        put(j,bridge,s,Xs(BX),Ys(BH));al=np.clip(ys-np.arange(1920,dtype='f4')+.5,0,1)[:,None,None];im=im*(1-al)+j*al
        cv2.line(im,(0,int(ys*16)),(1080*16,int(ys*16)),(255.,246.,226.),3,cv2.LINE_AA,4)
    if cam:return im*np.interp(d,(0,300,D),(1.,.95,.55)).astype('f4')[:,None,None]               # it gets dark on the way down
    for i in range(4):                                            # number of every tower
        y=Ys((i+.45)*B);a=min(1,max(0,(y-150)/60))*(1 if i<2 else ease((t-.55-.12*i)/.2))
        if y>150:C.paste(im,C.text_layer(((str(i+1),WH),),92,800,300),Xs(0)-(66+70*s),y,1,a)
    a=ease((t-1.02)/.22)
    if a>0:                                                        # depth: arrow from the surface to the floor
        x=862;y0,y1=ys+8,Ys(0)-6;m0,m1=640,906;h=ease((t-1.02)/.35);c=tuple(float(v) for v in YEL[::-1])
        for col,w in (((8.,10.,14.),14),(c,7)):
            for u,v in ((m0,m0+(y0-m0)*h),(m1,m1+(y1-m1)*h)):cv2.line(im,(x,int(u)),(x,int(v)),col,w,cv2.LINE_AA)
            if h>.98:
                for yy0,sg in ((y0,1),(y1,-1)):
                    for dx in (-22,22):cv2.line(im,(x,int(yy0)),(x+dx,int(yy0+sg*30)),col,w,cv2.LINE_AA)
        C.paste(im,C.text_layer((('ATLANTIC,',WH),),62,600,420),x,682,1,a);C.paste(im,C.text_layer((('AVERAGE DEPTH',WH),),62,600,420),x,744,1,a);C.paste(im,C.text_layer((('3,646 m',YEL),),116,800,420),x,826,1,a)
    return im
TW=X1-SPAN;NB=9                                                    # this tower has a span on both sides; NB = pictures mixed into one frame (motion blur)
def path(t):                                                       # scale, row of the sea floor, column of x = 0
    q=ease((t-.10)/.98);s=.46*(1.02/.46)**ease((t-.04)/.80);h=(D+40)*(1-q)+585*q;return s,690+h*s,540-TW*s
def dive(t):
    a,b=path(t),path(t+.5/24);n=1 if abs(a[1]-b[1])<6 else NB;return sum(frame(1.4+t,path(t+k/n/48)) for k in range(n))/n
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='dive':
        if len(sys.argv)>2:
            for t in sys.argv[2:]:cv2.imwrite(f'dive_{float(t):.2f}.jpg',np.clip(dive(float(t)),0,255).astype('u1'),[1,92])
        else:
            from concurrent.futures import ProcessPoolExecutor
            cv2.setNumThreads(1);v=Out('dive.mp4')
            with ProcessPoolExecutor(3) as p:
                for im in p.map(dive,[n/24 for n in range(31)]):v.add(im)
            v.end();print('dive.mp4')
        raise SystemExit
    only=[float(x) for x in sys.argv[1:]]
    if only:
        for t in only:cv2.imwrite(f'depth_{t:.2f}.jpg',np.clip(frame(t),0,255).astype('u1'),[1,92])
    else:
        from concurrent.futures import ProcessPoolExecutor
        cv2.setNumThreads(1);v=Out('depth.mp4')
        with ProcessPoolExecutor(3) as p:
            for im in p.map(frame,[n/24 for n in range(52)]):v.add(im)
        v.end();print('depth.mp4')

"""A clear drinking straw: water climbs, the thread snaps, air gets in, the straw runs empty. Everything comes from the pixels of one photo.
Run it inside the project folder; needs straw_full_11.png (made with tools/photo.py). With times as arguments it writes a preview instead of straw.mp4."""
import cv2,numpy as np,subprocess,sys
im=cv2.imread('straw_full_11.png').astype('f4');X0,Y0,CW,CH=110,190,540,960;S=2.0;W,H=1080,1920;D=4.875;FPS=24
xl=lambda y:331.0+0*y
xr=lambda y:np.interp(y,[160,280,400,640,1344],[422.5,424.5,426,429.5,430.5])
N=104;U=(np.arange(N)+.5)/N
def row(y):                                   # the tube at row y, straightened to N samples
    a,b=xl(y),xr(y);mx=(a+(b-a)*U).astype('f4')[None];return cv2.remap(im,mx,np.full_like(mx,y),cv2.INTER_LINEAR)[0]
R=np.stack([row(y) for y in range(1344)])      # 1344 x N x 3
bl=cv2.GaussianBlur(im,(0,0),7);L=bl[:,316];Rr=bl[:,446];BG=L[:,None]*(1-U)[None,:,None]+Rr[:,None]*U[None,:,None]
def tri(y,a,b):                               # mirror y into [a,b]
    n=b-a;k=abs((y-a))%(2*n);return a+(k if k<n else 2*n-k)
ys=np.arange(Y0-40,Y0+CH+40);wat=np.stack([R[int(tri(y,622,1060))] for y in ys]);emp=np.stack([R[int(tri(y,215,574))]-BG[int(tri(y,215,574))]*.75+BG[min(1343,y)]*.75 for y in ys])
k=np.array([1,1,1],'f4');Hh=len(ys);up=lambda a:cv2.resize(a,(N*2,Hh*2),interpolation=cv2.INTER_CUBIC);wat,emp=up(wat),up(emp)
men=cv2.resize(R[578:640],(N*2,124),interpolation=cv2.INTER_CUBIC)         # the real surface, row 586 = level
uu=(np.arange(N*2)+.5)/(N*2);arc=(585.5+7*(2*uu-1)**2-578)*2
yy=np.arange(Hh*2,dtype='f4')[:,None]
# red stripes of the straw
th=np.arcsin(np.clip(2*uu-1,-1,1))/np.pi;ph=(yy/560+th*1.0)%1;st=np.clip((.5*.30-abs(ph-.5))*560/5,0,1);sh=(.42+.62*np.cos(th*np.pi)**.7)
lum=emp@np.array([.114,.587,.299],'f4');lum=lum/cv2.blur(lum,(1,401)).mean();red=np.stack([38*sh+0*yy,34*sh+0*yy,205*sh+0*yy],-1)*np.clip(.72+.30*lum,0,1.35)[...,None];red=np.clip(red+np.clip(lum-1.15,0,1)[...,None]*150,0,255)
base=cv2.resize(im[Y0-20:Y0+CH+20,X0-10:X0+CW+10],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
rng=np.random.default_rng(4);B=[(rng.uniform(.12,.88),rng.uniform(0,1),rng.uniform(5,13),rng.uniform(150,330),rng.uniform(0,.9)) for _ in range(16)];P=[(rng.uniform(.08,.92),rng.uniform(0,Hh*2),rng.uniform(1.5,3.2),rng.uniform(.5,1)) for _ in range(46)]
def paste_men(c,lev,flip):
    h=len(men);m=men[::-1] if flip else men;a=np.clip((np.arange(h)[:,None]-arc[None])/3,0,1)*np.clip((h-np.arange(h))/50,0,1)[:,None]
    if flip:a=a[::-1]
    y0=int(round(lev))-(16 if not flip else h-16);s0,s1=max(0,-y0),min(h,Hh*2-y0)
    if s1>s0:
        q=a[s0:s1][...,None];c[y0+s0:y0+s1]=c[y0+s0:y0+s1]*(1-q)+m[s0:s1]*q
def frame(t):
    ts=1.783;HH=Hh*2;top=-200.;bot=HH+200.
    lev=np.interp(t,[0,.25,1.15,1.4],[.74*HH,.66*HH,.10*HH,-140])          # climbing surface
    g0=g1=None
    if t>=ts:
        q=t-ts;o=1-np.exp(-q/.09);w=.105*HH*o+26*np.exp(-q/.35)*np.sin(q*19)*o+.030*HH*min(q,1.6);c0=.475*HH;g0=c0-w-8*q;g1=c0+w*.95
        if t>3.45:g1+=.5*2600*(t-3.45)**2
    level=np.where(yy>=lev,1.,0.)
    if g0 is not None:level=np.where((yy>g0)&(yy<g1),0.,level)
    level=cv2.GaussianBlur(np.repeat(level,N*2,1).astype('f4'),(0,0),1.2)[...,None];c=emp*(1-level)+wat*level
    # specks of light carried up by the water
    sp=np.zeros(c.shape[:2],'f4');v=520 if t<ts else 60
    for u,y,r,a in P:
        y=(y-(v*t if t<ts else 520*ts+60*(t-ts)))%HH;cv2.circle(sp,(int(u*N*2*16),int(y*16)),int(r*16),float(a),-1,cv2.LINE_AA,4)
    c=c+(sp*level[...,0])[...,None]*np.array([120,95,60],'f4')*.55
    if g0 is None:
        if lev>-120:paste_men(c,lev,False)
    else:
        paste_men(c,g0,True)
        if g1<HH+60:paste_men(c,g1,False)
        for u,z,r,vv,d in B:                                               # air bubbles climb from the gap
            q=t-ts-.12-d*.9
            if q<0:continue
            y=g0-20-vv*q;x=(u+.03*np.sin(6*q+9*z))*N*2
            if y<-20:continue
            m=np.zeros(c.shape[:2],'f4');cv2.ellipse(m,(int(x*16),int(y*16)),(int(r*16),int(r*17)),0,0,360,1.,-1,cv2.LINE_AA,4);i=np.zeros_like(m);cv2.ellipse(i,(int(x*16),int((y+1.2)*16)),(int(r*.72*16),int(r*.74*16)),0,0,360,1.,-1,cv2.LINE_AA,4)
            c=c*(1-.55*(m-i*m)[...,None])+(i*m)[...,None]*np.array([70,55,38],'f4');cv2.circle(m:=np.zeros(c.shape[:2],'f4'),(int((x-r*.3)*16),int((y-r*.35)*16)),int(max(1.2,r*.2)*16),1.,-1,cv2.LINE_AA,4);c=c+m[...,None]*np.array([210,215,220],'f4')*.8
    c=c*(1-st[...,None]*.90)+red*st[...,None]*.90
    # back into the photo
    out=base.copy();oh,ow=out.shape[:2];Yo=np.arange(oh,dtype='f4')/2+Y0-20;Xo=np.arange(ow,dtype='f4')/2+X0-10;gx,gy=np.meshgrid(Xo,Yo);a,b=xl(gy),xr(gy);mu=((gx-a)/(b-a)*N*2-.5).astype('f4');mv=((gy-(Y0-40))*2-.5).astype('f4')
    T=cv2.remap(np.clip(c,0,255).astype('f4'),mu,mv,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);m=np.clip(np.minimum(gx-a,b-gx)*2+.6,0,1).astype('f4')[...,None];out=out*(1-m)+T*m
    return np.clip(out[40:40+H,20:20+W],0,255).astype('u1')
if len(sys.argv)>1:
    fr=[cv2.resize(frame(float(a)),(432,768),interpolation=cv2.INTER_AREA) for a in sys.argv[1:]];cv2.imwrite('qa/straw.jpg',np.hstack(fr),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','straw.mp4'],stdin=subprocess.PIPE)
    for n in range(int(D*FPS)+2):p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close();p.wait()

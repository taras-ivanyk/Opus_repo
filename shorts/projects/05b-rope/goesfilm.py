"""view.mp4: the Earth from 35,786 km, real pictures of GOES-16 every ten minutes from 13:00 to 18:50 UTC.   dive.mp4: from the whole disc straight down to the point below the satellite, one picture of 17:00 UTC.
goesfilm.py view|dive SECONDS [preview seconds ...]"""
import sys,cv2,numpy as np,glob,subprocess
SC,LEN=sys.argv[1],float(sys.argv[2]);PRE=[float(x) for x in sys.argv[3:]];W,H=1080,1920;yy,xx=np.mgrid[0:H,0:W].astype('f4');ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
gr=np.random.default_rng(4);rn=np.random.default_rng(6);ST=[(rn.uniform(0,W),rn.uniform(0,H),rn.uniform(60,210)*rn.random()**1.8,rn.uniform(.6,1.3)) for _ in range(420)];sky=np.zeros((H,W,3),'f4')
for x,y,b,s in ST:cv2.circle(sky,(int(x*16),int(y*16)),int(s*16),(b*1.45,b*1.45,b*1.35),-1,cv2.LINE_AA,4)
sky=cv2.GaussianBlur(sky,(0,0),.7)
def put(im,n,X,Y,D,bri=1.1):
    R=n/2-9*n/5424;k=D/2/R;e=cv2.warpAffine(im,np.float32([[k,0,X-n/2*k],[0,k,Y-n/2*k]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)*bri;d=np.hypot(xx-X,yy-Y);m=np.clip((D/2-d)/1.5+.5,0,1)[...,None]
    f=sky*(1-m)+np.minimum(e,255)*m;s=cv2.resize(cv2.GaussianBlur(cv2.resize(np.minimum(e,255)*m,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),5),(W,H));return f+s*(1-m)*np.array([.95,.62,.34],'f4')*.62
if SC=='view':
    F=[cv2.imread(f).astype('f4') for f in sorted(glob.glob('disc/1*.png'))]
    def frame(t):x=min(len(F)-1.001,1.5+t/LEN*(len(F)-3));i=int(x);a=x-i;return put(F[i]*(1-a)+F[i+1]*a,1356,540,796,930+34*t/LEN,1.14)
else:
    B=cv2.imread('disc/full.png');P=[B.astype('f4')]
    while P[-1].shape[0]>1300:P.append(cv2.resize(P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    def frame(t):
        u=min(1,max(0,(t-.15)/(LEN-.15)));u=u*u*(3-2*u)*.5+u*u*.5;D=900*(5.6**u);j=0
        while j+1<len(P) and P[j+1].shape[0]>=D*.98:j+=1
        n=P[j].shape[0];return cable(put(P[j],n,540,800+105*u,D,1.14),800+105*u,D)
def cable(f,yb,D):
    """the white cable from the satellite to the point below it; the camera falls along it.  Height of the camera from the size of the disc, one cross mark every 4,000 km"""
    hc=41000*900/D;pr=lambda z:yb-4.06e6*(1/(hc-z)-1/hc);w=lambda z:max(4.,min(15.,9.5e4/(hc-z)));top=min(35786.,hc-600.);Z=np.linspace(0,top,500);l=np.zeros((H,W),'f4');S=4
    Z=Z[[pr(z)>-900 for z in Z]];y=np.array([pr(z) for z in Z]);b=np.array([w(z) for z in Z])/2;cv2.fillPoly(l,[np.int32(np.concatenate([np.stack([540-b,y],1),np.stack([540+b,y],1)[::-1]])*16)],1.,cv2.LINE_AA,4)
    for z in range(4000,int(top),4000):
        y=pr(z);b=w(z)*3.2
        if y>-30:cv2.line(l,(int((540-b)*16),int(y*16)),(int((540+b)*16),int(y*16)),1.,max(2,int(w(z)*.8)),cv2.LINE_AA,4)
    cv2.circle(l,(540*16,int(yb*16)),int(8.5*16),1.,-1,cv2.LINE_AA,4);sh=cv2.GaussianBlur(l,(0,0),7)[...,None];f=f*(1-np.clip(sh*1.1,0,.6));f=f*(1-l[...,None])+l[...,None]*np.array((240,240,240),'f4')
    if top==35786.:
        y=pr(top);k=.92*min(2.2,5214/(hc-top))
        if y>-150:f=satellite(f,540,y,k)
    return f
def satellite(f,x,y,k):                                            # the same one as in down.mp4
    import ast;s=open('space.py').read();n=[q for q in ast.parse(s).body if getattr(q,'name','')=='satellite'][0];d=dict(cv2=cv2,np=np);exec(ast.get_source_segment(s,n),d);P=400;g=np.zeros((H+2*P,W+2*P,3),'f4');g[P:-P,P:-P]=f;d['satellite'](g,x+P,y+P,k);return g[P:-P,P:-P]
V=(1-.20*(((xx-W/2)/W)**2+((yy-H/2)/H)**2))[...,None]
def fin(t):return np.clip(frame(t)*V+gr.normal(0,2.,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None],0,255).astype('u1')
if PRE:cv2.imwrite(f't_{SC}.jpg',np.hstack([cv2.resize(fin(t),(405,720),interpolation=cv2.INTER_AREA) for t in PRE]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',f'{SC}.mp4'],stdin=subprocess.PIPE)
    for n in range(round(LEN*24)+4):p.stdin.write(fin(n/24).tobytes())
    p.stdin.close();p.wait();print(SC,'done')

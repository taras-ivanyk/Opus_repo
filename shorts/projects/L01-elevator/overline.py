"""The cable drawn into real pictures, so that no generated landscape is needed.  overline.py SCENE SECONDS [preview seconds ...] -> d_SCENE.mp4, or t_SCENE_1.jpg ... in the scratch folder
lower    a14c.mp4, the real view from the space station: the cable comes down from the upper edge until it touches the ground (the place on the ground is followed in the clip)
hang     px4571252.jpg, a real calm sea: the lower end of the cable hangs free above the water and sways a little
morning  f06.mp4, a real sunrise: the cable stands in the sky and goes down behind the horizon
night    f07.mp4, a real time lapse: the stars move, the cable stays where it is"""
import sys,cv2,numpy as np,subprocess,math
W,H=1920,1080;SC,LEN=sys.argv[1],float(sys.argv[2]);OUT='/tmp/claude-0/s/550954152888/scratchpad/';yy,xx=np.mgrid[0:H,0:W].astype('f4');rg=np.random.default_rng(4)
ez=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)))
class clip:
    """a clip read frame by frame (a whole 4K clip in memory takes 4 to 8 GB)"""
    def __init__(s,f,n=10**9):s.f=f;s.c=cv2.VideoCapture(f);s.n=min(n,int(s.c.get(7)));s.i=-1;s.B={};s.shape=(int(s.c.get(4)),int(s.c.get(3)))
    def __len__(s):return s.n
    def __getitem__(s,i):
        i=max(0,min(s.n-1,i))
        if i<s.i and i not in s.B:s.c=cv2.VideoCapture(s.f);s.i=-1;s.B={}
        while s.i<i:
            k,a=s.c.read();s.i+=1
            if not k:a=s.B[s.i-1];s.n=s.i+1;s.B[i]=a;return a
            s.B[s.i]=a;s.B.pop(s.i-3,None)
        return s.B[i]
    def grey(s,step,w,h):
        c=cv2.VideoCapture(s.f);o=[]
        for i in range(s.n):
            if not c.grab():break
            if i%step==0:o.append(cv2.cvtColor(cv2.resize(c.retrieve()[1],(w,h),interpolation=cv2.INTER_AREA),6))
        return o
def fit(a,z=1.,px=.5,py=.5):                                            # 16:9 part of a picture, z = how much closer
    h,w=a.shape[:2];s=max(W/w,H/h)*z;tw,th=W/s,H/s;x,y=(w-tw)*px,(h-th)*py;M=np.float32([[s,0,-x*s],[0,s,-y*s]]);b=cv2.GaussianBlur(a,(0,0),.45/s) if s<.8 else a
    return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LINEAR if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f4'),M
def over(f,l,col):l=l[...,None];f[:]=f*(1-l)+l*np.array(col,'f4') if not isinstance(col,np.ndarray) else f*(1-l)+l*col
def streak(P,w0,w1):
    """coverage of a straight line from P[0] to P[1] in pixels, its width runs from w0 to w1"""
    (x0,y0),(x1,y1)=P;dx,dy=x1-x0,y1-y0;L=math.hypot(dx,dy)+1e-6;u=((xx-x0)*dx+(yy-y0)*dy)/L/L;d=np.abs((xx-x0)*dy-(yy-y0)*dx)/L;w=(w0+(w1-w0)*np.clip(u,0,1))/2;return np.clip(w-d+.5,0,1)*(u<=1)*(u>=0)*np.clip(2*w,0,1),u
def steel(X,Y,hw,tone,light=.55):
    """colour of a round steel rope; X = distance from its middle"""
    s=np.clip(X/hw,-1,1);l=.42+.58*np.clip(np.cos(np.arcsin(s)+light),0,1);p=.5+.5*np.cos((Y+X*1.5)*2*np.pi/max(7.4,hw*2.1));v=tone*l*(1-.34*p);return np.stack([v*1.01,v,v*.985],-1)
if SC=='lower':
    F=clip('a14c.mp4');n0=3.;t0,t1=2.1,5.1
    G=F.grey(3,1920,1080);k0=int(t1*10);FOOT={k0:np.array([1010.,690.])}                     # the place on the ground is followed in the clip itself, from the moment of contact forwards and backwards
    grid=np.stack(np.meshgrid(np.arange(-90,91,20),np.arange(-60,61,20)),-1).reshape(-1,1,2).astype('f4')
    for step in(1,-1):
        k=k0
        while 0<=k+step<len(G):
            p=FOOT[k][None,None].astype('f4')+grid;n,st,_=cv2.calcOpticalFlowPyrLK(G[k],G[k+step],p,None,winSize=(31,31),maxLevel=3);d=(n-p)[st[:,0]==1].reshape(-1,2);FOOT[k+step]=FOOT[k]+np.median(d,0);k+=step
    S=np.array([FOOT[i] for i in range(len(G))]);S=np.stack([np.polyval(np.polyfit(np.arange(len(S)),S[:,i],3),np.arange(len(S))) for i in(0,1)],1);print('foot on the ground from',S[0].round(1),'to',S[-1].round(1))
    def frame(t):
        q=min(len(F)-1,t*30);f,M=fit(F[int(q)],1.12+.06*t/LEN,.5,.5);z=(1.12+.06*t/LEN);g=np.array([np.interp(q/3,range(len(S)),S[:,i]) for i in(0,1)]);e=(g-[960,540])*z+[960,540]
        a=np.array([1230.,-30.]);u=ez((t-t0)/(t1-t0))*.35+.65*min(1,max(0,(t-t0)/(t1-t0)))
        if u>0:
            p=a+(e-a)*u;l,k=streak((a,p),9,9-6.5*u);gl=cv2.GaussianBlur(l,(0,0),9)[...,None];f=f*(1-.35*np.clip(cv2.GaussianBlur(l,(0,0),5)[...,None]*2,0,1));f+=gl*np.array((110,90,60),'f4');over(f,l,(250,250,250))
            if u<1:cv2.circle(f,(int(p[0]*16),int(p[1]*16)),int((7-2*u)*16),(255.,255.,255.),-1,cv2.LINE_AA,4)
            else:
                r=(t-t1);cv2.circle(f,(int(e[0]*16),int(e[1]*16)),int(7*16),(64.,214.,255.),-1,cv2.LINE_AA,4)
                for o in(0,.45):
                    v=(r-o)/.9
                    if 0<v<1:k=np.zeros((H,W),'f4');cv2.ellipse(k,(int(e[0]*16),int(e[1]*16)),(int((10+70*v)*16),int((7+48*v)*16)),0,0,360,1.,4,cv2.LINE_AA,4);over(f,k*(1-v),(64,214,255))
        return f
elif SC=='hang':
    A=cv2.imread('px4571252.jpg');A=cv2.resize(A,(3000,2000),interpolation=cv2.INTER_AREA)
    def frame(t):
        z=1.+.05*t/LEN;f,M=fit(A,z,.5,.28);X0=1180.;h=HZ(z);ye=h-96+5*math.sin(t*1.3);wl=h+150;sw=lambda y:30*math.sin(t*1.35+.4)*np.clip((y+300)/(ye+300),0,1)**2;cx=X0+sw(yy);hw=11.;c=np.clip(hw-np.abs(xx-cx)+.5,0,1)*(yy<ye)
        ry=2*wl-yy;dep=np.clip(yy-wl,0,None);wob=(2+.035*dep)*np.sin(yy*.21+t*3.1+np.sin(yy*.05+t)*2);rc=np.clip(hw*.9-np.abs(xx-(X0+sw(ry))+wob)+.5,0,1)*(ry<ye)*(yy>wl)*np.clip(1-(dep-246)/300,0,1)*(.35+.65*np.clip(.5+.5*np.sin(yy*.75+t*4+np.sin(xx*.05)*2),0,1));over(f,cv2.GaussianBlur(rc,(0,0),1.5)*.5,(46,46,40))
        over(f,c,steel(xx-cx,yy,hw,205.,.75));ex=X0+float(sw(np.float32(ye)));b=(np.abs(xx-ex)<hw+3)&(yy>ye-46)&(yy<ye);k=cv2.GaussianBlur(b.astype('f4'),(0,0),.7);over(f,k,steel(xx-ex,yy*0,hw+3,150.,.75));return f
    a_=cv2.cvtColor(fit(A,1.,.5,.28)[0].astype('u1'),6).astype('f4');r_=a_[:,300:1600].mean(1);d_=np.abs(np.convolve(r_,[1,1,1,-1,-1,-1],'same'))[300:800];Y0=300+int(d_.argmax());print('horizon',Y0)
    HZ=lambda z:float((fit(A,z,.5,.28)[1]@np.array([0,np.linalg.solve(np.vstack([fit(A,1.,.5,.28)[1],[0,0,1]]),[0,Y0,1])[1],1]))[1])
elif SC=='morning':
    F=clip('f06.mp4',int((LEN+.3)*30)+2)
    def hor(f):g=f.astype('f4')[:,150:400].mean(1);return 190+int((g[186:238]-g[190:242]).argmax())
    HZ=np.median([hor(f) for f in F.grey(15,960,540)])*2;print('horizon',HZ)
    def frame(t):
        z=1.04+.06*t/LEN;f,M=fit(F[min(len(F)-1,int(round(t*30)))],z,.5,.3);y=float((M@np.array([0,HZ/1080*F.shape[0],1]))[1]);X=690.;hw=3.1;c=np.clip(hw-np.abs(xx-X)+.5,0,1)*np.clip((y+1-yy)/2,0,1);h=np.clip((y-yy)/420,0,1)
        # dark against the bright sky, pale towards the horizon where the air is thick; the side to the sun is lit
        u=(.62+.38*h)*c;lit=np.clip((xx-X)/hw,0,1);col=np.stack([30+60*lit,34+105*lit,40+165*lit],-1);over(f,u,col);return f
elif SC=='night':
    F=clip('f07.mp4')
    def hor(f):g=f.astype('f4')[:,300:640].mean(1);return 350+int(np.abs(g[346:420]-g[350:424]).argmax())
    HZ=np.median([hor(f) for f in F.grey(30,960,540)]);print('horizon',HZ*2,len(F))
    def frame(t):
        q=min(len(F)-1.01,t*(len(F)-2)/LEN);i=int(q);r=q-i;f,M=fit(F[i],1.06,.5,.35);g=fit(F[i+1],1.06,.5,.35)[0] if r>.02 else f;f=f*(1-r)+g*r;y=float((M@np.array([0,HZ/540*F.shape[0],1]))[1]);X=960.;hw=1.5+1.1*np.clip((y-yy)/y,0,1);c=np.clip(hw-np.abs(xx-X)+.5,0,1)*np.clip((y+1-yy)/2,0,1);h=np.clip((y-yy)/700,0,1)
        f+=cv2.GaussianBlur(c*h,(0,0),8)[...,None]*np.array((44,35,26),'f4');over(f,c*(.5+.4*h),(226,222,214));return f
def fin(t):return np.clip(frame(t)+cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype('f4'),(0,0),.7)[...,None]*2.4,0,255).astype('u1')
if sys.argv[3:]:
    for i,a in enumerate(sys.argv[3:]):cv2.imwrite(OUT+f't_{SC}_{i+1}.jpg',fin(float(a)),[1,93])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f'd_{SC}.mp4'],stdin=subprocess.PIPE)
    for i in range(int(round(LEN*24))+3):p.stdin.write(fin(i/24).tobytes())
    p.stdin.close();p.wait()

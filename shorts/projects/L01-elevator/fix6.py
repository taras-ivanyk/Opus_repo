"""Repair 1, work on single pictures.  fix6.py heli | ship | mug [still]
heli: b24.mp4 with a thin cable straight down from the helicopter -> b24c.mp4.   ship: b07.mp4, the logo on the white container blurred, the blur follows the ship -> b07c.mp4
mug: the dark mug of ph/mug1.png falls in front of the real Earth (p_floating.jpg, the astronaut covered with black sky) -> d_mug.mp4"""
import cv2,numpy as np,subprocess,sys,math
T='/tmp/claude-0/s/550954152888/scratchpad/'
def out(f,w,h,r):return subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(r),'-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
def frames(f,w,h):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(w*h*3)
        if len(b)<w*h*3:return
        yield np.frombuffer(b,'u1').reshape(h,w,3).copy()
fps=lambda f:eval(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
K=sys.argv[1]
if K=='heli':
    w,h=1920,1080;F=list(frames('b24.mp4',w,h));Q=[]
    for f in F:
        g=f.astype('i4');m=((g[...,2]>125)&(g[...,1]>125)).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));n,l,s,c=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((15,15))));k=1+np.argmax(s[1:,4]) if n>1 else 0
        y,x=np.where((l==k)&(m>0));cx=x.mean();b=np.abs(x-cx)<6;Q.append((cx,y[b].max()-6 if b.any() else y.max()))
    Q=np.array(Q,'f4');q=np.stack([cv2.GaussianBlur(np.pad(Q[:,i],40,mode='reflect',reflect_type='odd')[None],(0,0),7)[0][40:-40] for i in(0,1)],1);print(q[::30].round())
    p=out('b24c.mp4',w,h,fps('b24.mp4'));r=fps('b24.mp4')
    for i,f in enumerate(F):
        x,y=q[i];t=i/r;P=np.array([(x+(v/800)**1.5*14*math.sin(t*.9-v/500),y+v) for v in np.linspace(0,h-y+40,60)]);L=np.zeros((h,w),'f4');cv2.polylines(L,[np.int32(P*16)],False,1.,3,cv2.LINE_AA,4);a=cv2.GaussianBlur(L,(0,0),.7)[...,None];sh=cv2.GaussianBlur(L,(0,0),3)[...,None]*.35;g=f*(1-sh);g=g*(1-a)+a*np.array([245,248,248],'f4');g=np.clip(g,0,255).astype('u1');p.stdin.write(g.tobytes())
        if i in(6,90,170):cv2.imwrite(T+f'h_{i}.jpg',g)
    p.stdin.close();p.wait()
if K=='ship':
    w,h=2560,1440;r=fps('b07.mp4');p=out('b07c.mp4',w,h,r);A=np.eye(3);old=None;S0=w*.42/800;c0=np.array([(655,440),(705,440),(705,495),(655,495)],'f4')*S0+[0,h*.42]   # the logo at 0.2 s, read from a crop
    i0=int(.2*r);FR=[]
    for i,f in enumerate(frames('b07.mp4',w,h)):
        if i>int(3.6*r):break
        FR.append(f)
    G=[cv2.cvtColor(f,6) for f in FR];Hm={i0:np.eye(3)}
    def step(a,b,cur):
        c=cv2.perspectiveTransform(c0[None],cur)[0].mean(0);m=np.zeros_like(a);cv2.circle(m,tuple(int(v) for v in c),230,255,-1);k=cv2.goodFeaturesToTrack(a,250,.01,8,mask=m);n,s,_=cv2.calcOpticalFlowPyrLK(a,b,k,None,winSize=(31,31),maxLevel=4);M,_=cv2.estimateAffinePartial2D(k[s[:,0]>0],n[s[:,0]>0],ransacReprojThreshold=2);return np.vstack([M,[0,0,1]])@cur
    for i in range(i0,len(FR)-1):Hm[i+1]=step(G[i],G[i+1],Hm[i])
    for i in range(i0,0,-1):Hm[i-1]=step(G[i],G[i-1],Hm[i])
    for i,f in enumerate(FR):
        q=cv2.perspectiveTransform(c0[None],Hm[i])[0];m=np.zeros((h,w),'f4');cv2.fillConvexPoly(m,np.int32(q),1.);m=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),6)[...,None];g=np.clip(f*(1-m)+cv2.GaussianBlur(cv2.medianBlur(f,61),(0,0),9)*m,0,255).astype('u1');p.stdin.write(g.tobytes())
        if i in(6,45,85):cv2.imwrite(T+f's_{i}.jpg',g[int(h*.3):int(h*.92),int(w*.118):int(w*.724)])
    p.stdin.close();p.wait()
if K=='mug':
    W,H=1920,1080;a=cv2.imread('p_floating.jpg').astype('f4');n=a.shape[0];s0=n/800;x0,x1,y0,y1=[int(v*s0) for v in(330,440,250,380)];a[y0:y1,x0:x1]=a[y0:y1,int(150*s0):int(150*s0)+x1-x0];bg=a[int(n*.315):int(n*.315)+int(n*9/16)];bg=cv2.resize(bg,(2304,1296),interpolation=cv2.INTER_AREA)
    c=cv2.imread('ph/mug1.png').astype('f4');h,w=c.shape[:2];lab=cv2.cvtColor((c/255).astype('f4'),cv2.COLOR_BGR2LAB);g=cv2.resize(cv2.imread('ph/mug1.png'),(w//2,h//2),interpolation=cv2.INTER_AREA);lb=cv2.resize(lab,(w//2,h//2));G=np.full(g.shape[:2],cv2.GC_PR_BGD,'u1');sure=((lb[...,1]>2)|(lb[...,0]<34)).astype('u1');near=cv2.dilate(sure,np.ones((41,41)));G[near==0]=cv2.GC_BGD;G[(near>0)&(lb[...,0]<62)]=cv2.GC_PR_FGD;G[cv2.erode(sure,np.ones((5,5)))>0]=cv2.GC_FGD;G[(lb[...,0]>80)&(lb[...,1]<-9)]=cv2.GC_BGD
    cv2.grabCut(g,G,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);m=((G==1)|(G==3)).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));m=(cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_LINEAR).astype('f4'),(0,0),4)>.5).astype('u1');k,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(st[1:,4])).astype('u1');k,l,st,_=cv2.connectedComponentsWithStats(1-m)
    for i in range(1,k):
        if st[i,4]<w*h*.004:m[l==i]=1
    bo=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(221,221)));hu=np.zeros_like(m);cv2.fillConvexPoly(hu,cv2.convexHull(cv2.findNonZero(bo)),1);inn=cv2.erode(m,np.ones((25,25))).astype('f4')[...,None];rim=((hu>0)&(inn[...,0]==0)&(cv2.erode(m,np.ones((9,9)))==0))[...,None];fill=cv2.GaussianBlur(c*inn,(0,0),22)/(cv2.GaussianBlur(inn,(0,0),22)[...,None]+1e-3);c=np.where(rim,fill,c);m=m|hu   # the body of a mug is convex
    al=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7))).astype('f4'),(0,0),1.8);y,x=np.where(m>0);cx,cy=(x.min()+x.max())/2,(y.min()+y.max())/2;mw=x.max()-x.min();print('mug',mw,cx,cy)
    Y=(c@np.array([.114,.45,.436],'f4'))[...,None];e=np.clip((Y-110)/90,0,1);c=np.clip(Y*1.08,0,255)*(np.array([.60,.70,1.12],'f4')*(1-e)+np.array([.9,.95,1.],'f4')*e)   # no green left at the rim
    def draw(t):
        z=1.08-.02*t;f=cv2.warpAffine(bg,np.float32([[z*.84,0,960-1152*z*.84],[0,z*.84,540-648*z*.84]]),(W,H),flags=cv2.INTER_AREA);q=max(0,t-.45);s=430/mw/(1+.55*q*q);an=math.radians(8*t+70*q);X,Y=960+30*q,330+12*t+215*q*q;M=np.float32([[s*math.cos(an),-s*math.sin(an),0],[s*math.sin(an),s*math.cos(an),0]]);M[:,2]=[X-M[0,0]*cx-M[0,1]*cy,Y-M[1,0]*cx-M[1,1]*cy]
        cu=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);aa=cv2.warpAffine(al,M,(W,H),flags=cv2.INTER_AREA);v=430*q/24*.5
        if v>3:kk=np.full((int(v)|1,1),1/(int(v)|1),'f4');cu=cv2.filter2D(cu,-1,kk);aa=cv2.filter2D(aa,-1,kk)
        aa=aa[...,None];return np.clip(f*(1-aa)+cu*aa,0,255).astype('u1')
    cv2.imwrite(T+'u_m.jpg',cv2.resize(c*al[...,None]+90*(1-al[...,None]),(960,720)))
    for i,t in enumerate((0.1,1.,1.8)):cv2.imwrite(T+f'u_{i}.jpg',draw(t))
    if 'still' not in sys.argv:
        p=out('d_mug.mp4',W,H,24)
        for i in range(int(3.6*24)):p.stdin.write(draw(i/24).tobytes())
        p.stdin.close();p.wait()

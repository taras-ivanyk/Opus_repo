"""The generated clips of ai_clips (canva_climb_1.mp4, canva_2.mp4; 1344x768, no sound) as single scenes in 1920x1080: enlarged with Lanczos, a little sharpened, a fine grain against the steps in the dark sky -> g_climb, g_roof, g_down, g_floor, g_mug, g_ship.mp4
../../.cache/venv/bin/python clips.py [NAME ...]"""
import sys,cv2,numpy as np,subprocess
C={'climb':('canva_climb_1',0,113),'roof':('canva_climb_1',113,241),'down':('canva_climb_1',241,362),'floor':('canva_2',0,119),'mug':('canva_2',119,235),'ship':('canva_2',235,362)}
rg=np.random.default_rng(7);W,H=1920,1080
def read(f,a,b):
    c=cv2.VideoCapture(f'ai_clips/{f}.mp4');c.set(1,a);return [c.read()[1] for _ in range(b-a)]
def up(a):
    b=cv2.resize(a,(W,1097),interpolation=cv2.INTER_LANCZOS4)[8:8+H].astype('f4');return b+(b-cv2.GaussianBlur(b,(0,0),1.6))*.5
def flow(a,b,f):                                                            # a moment between two frames
    g=lambda x:cv2.cvtColor(x,6);q=cv2.calcOpticalFlowFarneback(g(a),g(b),None,.5,4,31,3,7,1.5,0);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype('f4')
    f=np.float32(f);return np.clip(cv2.remap(a,xx-q[...,0]*f,yy-q[...,1]*f,1).astype('f4')*(1-f)+cv2.remap(b,xx+q[...,0]*(1-f),yy+q[...,1]*(1-f),1).astype('f4')*f,0,255).astype('u1')
def funnel(F):
    """the sham letters on the funnel of the ship: painted over with the white around them; the place is followed from frame to frame"""
    x0,y0,x1,y1=310,407,342,422;g=[cv2.cvtColor(f,6) for f in F];k=g[FR][y0-40:y1+40,x0-40:x1+40];o=[]
    for f,h in zip(F,g):
        r=cv2.matchTemplate(h[y0-90:y1+90,x0-90:x1+90],k,cv2.TM_CCOEFF_NORMED);_,v,_,p=cv2.minMaxLoc(r);X,Y=x0+p[0]-50,y0+p[1]-50;n=f.copy().astype('f4');w,t=x1-x0,y1-y0
        top=n[Y-5:Y-1,X:X+w].mean(0);bot=n[Y+t+1:Y+t+5,X:X+w].mean(0);u=np.linspace(0,1,t)[:,None,None];q=top[None]*(1-u)+bot[None]*u;m=np.zeros((t,w),'f4');m[2:-2,2:-2]=1;m=cv2.GaussianBlur(m,(0,0),1.3)[...,None];n[Y:Y+t,X:X+w]=n[Y:Y+t,X:X+w]*(1-m)+q*m;o.append(np.clip(n,0,255).astype('u1'))
    return o
FR=50
for n in sys.argv[1:] or C:
    f,a,b=C[n];F=read(f,a,b);T=list(range(b-a))
    if n=='floor':T=list(range(60))+list(np.arange(60,b-a-1.01,(b-a-61)/(5.95*24-60)))      # the ball falls and bounces at its own pace, the quiet end is stretched: 4.96 -> 5.9 s
    if n=='ship':F=funnel(F)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f'g_{n}.mp4'],stdin=subprocess.PIPE)
    for t in T:
        i=int(t);r=t-i;x=F[i] if r<.02 else flow(F[i],F[min(i+1,len(F)-1)],r);p.stdin.write(np.clip(up(x)+cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype('f4'),(0,0),.7)[...,None]*2.6,0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();print(n,len(T)/24,'s')

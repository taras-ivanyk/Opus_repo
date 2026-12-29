"""a7: fine dust drifts into every breathing hole of the row.  holes.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('a7.png');P=im.astype('f4');HO=[(.481,.291,.030),(.500,.392,.040),(.505,.522,.042),(.528,.663,.036),(.546,.823,.030)]
r=np.random.default_rng(5);D=[]
for i in range(300):
    k=int(r.integers(0,len(HO)));D.append(dict(k=k,a=r.uniform(0,2*np.pi),t0=r.uniform(-4.5,3.2),life=r.uniform(2.2,4.4),r0=r.uniform(130,420),sw=r.uniform(-.8,.8),s=r.uniform(1.6,3.6)*(1 if r.random()<.9 else 1.9),b=r.uniform(.5,1.),ph=r.uniform(0,6.28)))
def frame(t):
    L=np.zeros((H,W),'f4')
    for d in D:
        u=(t-d['t0'])/d['life']
        if not 0<u<1:continue
        hx,hy,hr=HO[d['k']];cx,cy,R=hx*W,hy*H,hr*W;rad=d['r0']*(1-u**1.6);a=d['a']+d['sw']*u+.05*np.sin(t*1.6+d['ph']);x=cx+rad*np.cos(a);y=cy+rad*np.sin(a);inn=rad/R;al=np.clip(u*5,0,1)*np.clip((inn-.15)/.6,0,1)*d['b'];s=d['s']*(1-.35*u)
        if al<=.01:continue
        n=int(4*s+3);x0,x1,y0,y1=int(x)-n,int(x)+n+1,int(y)-n,int(y)+n+1
        if x0<0 or y0<0 or x1>W or y1>H:continue
        gx,gy=np.meshgrid(np.arange(x0,x1)-x,np.arange(y0,y1)-y);g=np.clip((s-np.hypot(gx,gy))/(1.+.3*s)+.5,0,1);L[y0:y1,x0:x1]=np.maximum(L[y0:y1,x0:x1],g*al)
    o=P*(1-L[...,None]*.9)+np.array([185,214,236],'f4')*(L*.9)[...,None];u=np.clip((t-.6)/2.4,0,1);u=u*u*(3-2*u);z=1.02+.03*t+1.25*u;CX=.5*W+(.505*W-.5*W)*1.;CY=.47*H+(.492*H-.47*H)*u;return np.clip(cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR),0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(540,960),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','holes.mp4'],stdin=subprocess.PIPE)
    for i in range(102):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

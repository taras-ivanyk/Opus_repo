"""b12: looking straight up from the forest, the whole sky behind the trees is the real Moon, it turns slowly.  dome.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b12.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')
src=open('sky.py').read();k=src[src.index("M=cv2.imread('moon4k.png')"):src.index("st=np.zeros((H,W),'f4')")];exec(k)
b=cv2.GaussianBlur(f,(0,0),.7);mx_=b.max(2);n_=int(.16*H);dn=mx_.copy();dn[:n_]=cv2.fastNlMeansDenoising(np.clip(f[:n_].max(2),0,255).astype('u1'),None,22,5,21).astype('f4');dn=cv2.GaussianBlur(dn,(0,0),.9);k_=np.clip((.150*H-yy)/(.03*H),0,1);mx_=mx_*(1-k_)+dn*k_;tr=1-np.clip((mx_-30)/30,0,1);r_=np.random.default_rng(3);tl=(.793+.006*cv2.resize(r_.normal(0,1,(1,14)).astype('f4'),(W,1),interpolation=cv2.INTER_CUBIC)[0]-.020*np.abs(cv2.resize(r_.normal(0,1,(1,150)).astype('f4'),(W,1),interpolation=cv2.INTER_LINEAR)[0])**2.2*.6)*H;tr=np.maximum(tr,np.clip((yy-tl[None])/2+.5,0,1))[...,None];tone=np.array([12,9,8],'f4')+np.minimum(f,24)*.35;glow=cv2.GaussianBlur(1-tr[...,0],(0,0),7)[...,None]
rn=np.random.default_rng(6);st=np.zeros((H,W),'f4')
for _ in range(520):st[rn.integers(0,H),rn.integers(0,W)]=rn.random()**3*900
st=cv2.GaussianBlur(st,(0,0),.85)[...,None];ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));LV=[R4]+[cv2.GaussianBlur(R4,(0,0),v) for v in(1.2,2.4)]
def frame(t):                                               # the Moon grows until the last bit of sky is gone, exactly on 'finished'
    u=ez((t-.10)/3.15);r=335*np.exp(np.log(960/335)*u)*(1+.045*max(0,t-3.2));z=r/RR;an=np.deg2rad(16+3*t);c,s=np.cos(an)*z,np.sin(an)*z;cx,cy=.5*W+10*u,.44*H-24*u;A=np.float32([[c,-s,cx-c*RX+s*RY],[s,c,cy-s*RX-c*RY]]);m=cv2.warpAffine(LV[0 if z>.8 else 1 if z>.4 else 2],A,(W,H),flags=cv2.INTER_LINEAR)
    d=np.hypot(xx-cx,yy-cy);a=np.clip((r-d)/1.5+.5,0,1)[...,None];sky=np.array([40,25,15],'f4')+st+(np.exp(-np.clip(d-r,0,None)/70)*(d>r-2))[...,None]*np.array([74,60,50],'f4');q=1+.030*t;B=np.float32([[q,0,.5*W*(1-q)],[0,q,.45*H*(1-q)]]);T=cv2.warpAffine(tr,B,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None];g=cv2.warpAffine(glow,B,(W,H),borderMode=cv2.BORDER_REPLICATE)[...,None]
    o=(sky*(1-a)+m*.97*a)*(1-T)+(tone+g*np.array([26,24,22],'f4')*(.4+.6*u))*T;return np.clip(o,0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','dome.mp4'],stdin=subprocess.PIPE)
    for i in range(145):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

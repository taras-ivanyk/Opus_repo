"""b12: looking straight up from the forest, the whole sky behind the trees is the real Moon, it turns slowly.  dome.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b12.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')
src=open('sky.py').read();k=src[src.index("M=cv2.imread('moon4k.png')"):src.index("st=np.zeros((H,W),'f4')")];exec(k)
b=cv2.GaussianBlur(f,(0,0),.7);tr=1-np.clip((b.max(2)-30)/30,0,1);r_=np.random.default_rng(3);tl=(.793+.006*cv2.resize(r_.normal(0,1,(1,14)).astype('f4'),(W,1),interpolation=cv2.INTER_CUBIC)[0]-.020*np.abs(cv2.resize(r_.normal(0,1,(1,150)).astype('f4'),(W,1),interpolation=cv2.INTER_LINEAR)[0])**2.2*.6)*H;tr=np.maximum(tr,np.clip((yy-tl[None])/2+.5,0,1))[...,None];tone=np.array([12,9,8],'f4')+np.minimum(f,24)*.35;glow=cv2.GaussianBlur(1-tr[...,0],(0,0),7)[...,None]
def frame(t):
    z=(1520+30*t)/RR;an=np.deg2rad(18+2.2*t);c,s=np.cos(an)*z,np.sin(an)*z;A=np.float32([[c,-s,W*.5-c*(RX+260)+s*(RY-180)],[s,c,H*.44-s*(RX+260)-c*(RY-180)]]);m=cv2.warpAffine(cv2.GaussianBlur(R4,(0,0),max(.4,.42/z)),A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    q=1+.035*t;B=np.float32([[q,0,.5*W*(1-q)],[0,q,.45*H*(1-q)]]);T=cv2.warpAffine(tr,B,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None];g=cv2.warpAffine(glow,B,(W,H),borderMode=cv2.BORDER_REPLICATE)[...,None];o=m*.97*(1-T)+(tone+g*np.array([26,24,22],'f4'))*T;return np.clip(o,0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','dome.mp4'],stdin=subprocess.PIPE)
    for i in range(145):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

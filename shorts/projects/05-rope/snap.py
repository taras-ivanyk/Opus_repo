"""r3: the cable really snaps: one half jumps up, the other falls, the sparks fly.  snap.py [frames ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r3.png');yy,xx=np.mgrid[0:H,0:W].astype('f4');f=im.astype('f4')
bg=cv2.GaussianBlur(np.minimum(cv2.resize(f[:,:int(.06*W)].mean(1,keepdims=True),(W,H)),cv2.resize(f[:,-int(.06*W):].mean(1,keepdims=True),(W,H))),(0,0),40);n=np.random.default_rng(1).normal(0,2.2,(H,W,1)).astype('f4')
cen=np.interp(np.arange(H)/H,[0,.25,.52,.75,1],[.503,.502,.5,.499,.499])*W;hw=.062*W;rope=np.clip((hw*1.42-abs(xx-cen[:,None]))/(hw*.40),0,1);rope=rope*rope*(3-2*rope);cut_=.523*H+np.array([14*np.sin(x/9)+9*np.sin(x/4.1) for x in range(W)],'f4')
lum=cv2.GaussianBlur(f.max(2),(0,0),1);solid=np.clip((lum-52)/26,0,1);solid=np.maximum(solid,cv2.erode((rope>.5).astype('u1'),np.ones((1,41),'u1')).astype('f4'))*rope
up=(solid*np.clip((cut_[None]-yy)/2,0,1))[...,None];lo=(solid*np.clip((yy-cut_[None])/2,0,1))[...,None];whole=solid[...,None];fly=np.clip(f-bg,0,255)*(1-cv2.GaussianBlur(rope,(0,0),2))[...,None]
def frame(t):
    s=max(0,t-.65);dy=-34*(1-np.exp(-s/.05))*np.exp(-s/.5)-10*(1-np.exp(-s/.3));ang=1.1*np.sin(s*16)*np.exp(-s/.5)*(s>0)
    A=cv2.getRotationMatrix2D((W/2,-400),ang,1);A[1,2]+=dy;j=0 if s>0 else 3.2*np.sin(t*70)*min(1,t/.65)**2;A[0,2]+=j;u=cv2.warpAffine(np.dstack([f*up,up]),A,(W,H));d=60*s+2300*s*s;B=cv2.getRotationMatrix2D((W/2,H*1.1),-5.5*s,1);B[1,2]+=d;B[0,2]+=j;l=cv2.warpAffine(np.dstack([f*lo,lo]),B,(W,H))
    z=1+1.5*s+.9*s*s;b=hw*1.12*min(1,s/.07);dx=xx-W/2;vis=np.clip((t-.5)/.12,0,1);k=vis*cv2.remap(fly,(W/2+np.sign(dx)*(abs(dx)/z+b)).astype('f4'),((yy-260*s*s-.523*H)/z+.523*H).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)*np.exp(-s/.36)
    fl=np.exp(-((xx-W/2)**2+(yy-.523*H)**2)/(2*(60+500*s)**2))*np.exp(-s/.09)*(s>0)*230
    if s<=0:
        c=cv2.warpAffine(np.dstack([f*whole,whole]),np.float32([[1,0,j],[0,1,0]]),(W,H));return np.clip((bg+n)*(1-c[...,3:])+c[...,:3],0,255).astype('u1')
    k=k*np.clip((.52-s)/.26,0,1)
    o=bg+n;o=o*(1-u[...,3:])+u[...,:3];o=o*(1-l[...,3:])+l[...,:3];o=o+k+np.dstack([fl*.55,fl*.8,fl]);return np.clip(o,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t4.jpg',np.hstack([cv2.resize(frame(int(i)/30),(360,640),interpolation=cv2.INTER_AREA) for i in A]))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','snap.mp4'],stdin=subprocess.PIPE)
    for i in range(64):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

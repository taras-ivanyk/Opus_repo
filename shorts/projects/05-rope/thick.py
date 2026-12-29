"""r5: the cable gets thicker towards the top, strand by strand, while the voice says so.  thick.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r5.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');yb=.752*H;yt=.075*H
row=f[int(.30*H):int(.60*H),int(.44*W):int(.56*W)].mean(2);d=cv2.GaussianBlur(row,(0,0),2).mean(0);c=int(.44*W)+int(np.argmin(d));lo=d.min();th=(lo+np.median(d))/2;w=np.where(d<th)[0];a0,a1=int(.44*W)+w[0],int(.44*W)+w[-1];c=(a0+a1)/2;hw=(a1-a0)/2+1.5;print('cable',a0,a1)
m=(abs(xx-c)<hw+7)&(yy>yt-40)&(yy<yb+16);P=f.copy()
for y in range(int(yt)-40,int(yb)+16):
    a,b=int(c-hw-7),int(c+hw+7);l=f[y,a-16:a-1].mean(0);r=f[y,b+1:b+16].mean(0);k=np.linspace(0,1,b-a+1)[:,None];P[y,a:b+1]=l*(1-k)+r*k
hf=f-cv2.GaussianBlur(f,(0,0),3);q=cv2.GaussianBlur(m.astype('f4'),(0,0),2)[...,None];P+=np.roll(hf,70,1)*q
strip=f[:,int(a0):int(a1)+1].copy();ns=strip.shape[1];g=strip.mean(2);det=strip/np.maximum(cv2.GaussianBlur(g,(0,0),sigmaX=9,sigmaY=60),6)[...,None];tone=np.median(strip[int(.3*H):int(.6*H)].reshape(-1,3),0).mean()*np.array([1.0,.97,.95],'f4');det=det.mean(2,keepdims=True).repeat(3,2)
fade=np.clip((yy-(yt-30))/(.085*H),0,1);fade=fade*fade*(3-2*fade)
def frame(t):
    e=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));A=5.2*e((t-.35)/1.35)+12.5*e((t-2.75)/2.6);h=np.clip((yb-yy)/(yb-yt),0,1.3);W2=hw*(1+A*h**1.75);dx=xx-c;ins=W2-abs(dx)
    n=W2/hw;u=(dx/W2*.5+.5)*n+.5*(1-n%2)*0;fr=np.abs((u%2)-1);uu=np.arcsin(np.clip(dx/W2,-1,1))/np.pi*n*1.0;fr=(uu+.5)%1.;tw=cv2.remap(det.astype('f4'),(fr*(ns-1)).astype('f4'),np.clip(yy+18*np.floor(uu+.5)%37,0,H-1).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    sh=np.sqrt(np.clip(1-(dx/W2)**2,0,1));lit=(.50+.55*sh)*(1+.30*np.clip(dx/W2,-1,1)*(sh+.2));o=tw*tone*1.45*lit[...,None]*(1+np.array([-.10,.02,.16],'f4')*np.clip(dx/W2,0,1)[...,None]);sky=P*.9;hz=np.clip(.10+.10*A/17*h,0,.35)[...,None];o=o*(1-hz)+sky*hz
    a=(np.clip(ins/1.6+.5,0,1)*fade*np.clip((yb-yy)/2+.5,0,1))[...,None];return np.clip(P*(1-a)+o*a,0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','thick.mp4'],stdin=subprocess.PIPE)
    for i in range(180):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

"""Shot 1: real photo of the Burj Khalifa above the fog (Pexels 6868159); the fog drifts, the camera rises along the tower. Sky above the photo is its own top edge, continued."""
import sys;sys.path.insert(0,'.')
from vid import *
im=cv2.imread('src/p6868159c.jpg').astype('f4');h,w=im.shape[:2];up=1700
top=cv2.GaussianBlur(im[:60],(0,0),40).mean(0);g=cv2.GaussianBlur(im[:400].mean(1)[None],(0,0),9)[0]
slope=(g[10]-g[300])/290                                          # keep the darkening of the sky going, slower and slower
ext=np.zeros((up,w,3),'f4')
for y in range(up):
    d=up-y;ext[y]=top+slope*380*(1-np.exp(-d/380))
big=np.vstack([ext,im]);big[:up+30]+=np.random.default_rng(1).normal(0,1.2,(up+30,w,1))
seam=cv2.GaussianBlur(big[up-120:up+120],(0,0),25);k=np.clip(1-abs(np.arange(-120,120))/110,0,1)[:,None,None];big[up-120:up+120]=big[up-120:up+120]*(1-k)+seam*k
H,W0=big.shape[:2]
yy=np.arange(H,dtype='f4')[:,None]/1;Y=(yy-up)/h
hsv=cv2.cvtColor(np.clip(big,0,255).astype('u1'),cv2.COLOR_BGR2HSV).astype('f4');blue=cv2.GaussianBlur(np.clip((hsv[...,1]-120)/60,0,1),(0,0),40)
m=np.clip((Y-.535)/.05,0,1)*np.clip((.74-Y)/.12,0,1);m=(m*np.ones((1,W0),'f4'))*(1-blue)
m=cv2.GaussianBlur(m,(0,0),30)
X,YY=np.meshgrid(np.arange(W0,dtype='f4'),np.arange(H,dtype='f4'))
soft=cv2.GaussianBlur(big,(0,0),3)
def fog(t):
    P=2.6;o=[]
    for ph in (0,.5):
        u=(t/P+ph)%1;dx=(u-.5)*190*m;dy=-(u-.5)*34*m*np.sin(X/420)
        o.append((cv2.remap(big,X-dx,YY-dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT),1-abs(2*u-1)))
    return (o[0][0]*o[0][1]+o[1][0]*o[1][1])/(o[0][1]+o[1][1])
v=Out('opener.mp4');N=26;bx=.516*w;by=up+.55*h
for n in range(N):
    t=n/24;u=t/.92;s=.60*(1+.24*u);F=fog(t*1.5+.4)
    A=np.float32([[s,0,540-bx*s],[0,s,1610+560*u+90*u*u-by*s]]);im=cv2.warpAffine(F,A,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);v.add(cv2.blur(im,(1,9)) if n else im)
v.end()

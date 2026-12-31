"""stairs.mp4: real photo looking down a stairwell (Pexels 8984482), the camera sinks and turns. disp_stop.mp4: real floor display (Pexels 4354919) runs, then stands still and the light goes down."""
import sys;sys.path.insert(0,'.')
from vid import *
a=cv2.imread('src/p8984482.jpg').astype('f4');h,w=a.shape[:2];cx,cy=.485*w,.575*h
v=Out('stairs.mp4')
for n in range(42):
    t=n/41;s=1.0*1.4**(t**1.15);R=cv2.getRotationMatrix2D((0,0),-38+62*t,s);A=np.float32([[R[0,0],R[0,1],540-R[0,0]*cx-R[0,1]*cy],[R[1,0],R[1,1],900-R[1,0]*cx-R[1,1]*cy]])
    v.add(cv2.warpAffine(a,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
v.end()
F=frames('disp.mp4');v=Out('disp_stop.mp4');hh,ww=F[0].shape[:2]
for n in range(38):
    t=n/24;k=min(n,round(1.02*24));im=F[min(len(F)-1,k+int(.5*24))].astype('f4')
    c=im[:,int(ww*.55)-304:int(ww*.55)+304];c=cv2.resize(c,(1080,1920),interpolation=cv2.INTER_CUBIC);c=cv2.addWeighted(c,1.35,cv2.GaussianBlur(c,(0,0),4),-.35,0)
    red=np.clip((c[...,2]-c[...,1]-40)/50,0,1);red=np.clip(cv2.GaussianBlur(cv2.dilate(red,np.ones((25,25))),(0,0),6),0,1)[...,None]
    d=1-.62*ease((t-1.0)/.12);c=c*(d+(1-d)*red);v.add(c)
v.end()

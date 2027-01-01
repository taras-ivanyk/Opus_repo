"""NASA's painting of a space elevator (Pat Rawlings, 2000), the part where the cables run down.  The painting ends in the middle of the Earth: the globe is replaced by the real GOES-16 picture (disc.py), seen from the same height, and the black sky goes on below"""
import cv2,numpy as np
a=cv2.imread('../L01-elevator/a30.jpg').astype('f4');h,w=a.shape[:2];EX=640;c=np.zeros((h+EX,w,3),'f4');c[:h]=a
CX,CY,R=2027.5,2920.,351.                                                           # circle through the edge of the painted Earth
d=cv2.imread('disc/full.png').astype('f4')*1.12;k=R/(5424/2-9);d=cv2.GaussianBlur(d,(0,0),.42/k);M=np.float32([[k,0,CX-2712*k],[0,k,CY-2712*k]]);g=np.minimum(cv2.warpAffine(d,M,(w,h+EX),flags=cv2.INTER_LINEAR),255)
yy,xx=np.mgrid[0:h+EX,0:w].astype('f4');q=np.hypot(xx-CX,yy-CY);m=np.clip((R-q)/1.6+.5,0,1)
rn=np.random.default_rng(3);sky=np.full_like(c,2.)
for _ in range(300):x,y,v=rn.integers(0,w),rn.integers(h-10,h+EX),rn.uniform(40,190)*rn.random();cv2.circle(sky,(int(x),int(y)),1,(v,v,v*.95),-1,cv2.LINE_AA)
c=np.where(yy[...,None]>=h,sky,c);near=np.clip((q-R)/3,0,1)*(q<R+9)                       # a thin rest of the painted edge goes
c=np.where(((q>R-1)&(q<R+9)&(yy>2640))[...,None],sky*0+2,c)
W_=np.zeros((h+EX,w),'f4');cv2.fillPoly(W_,[np.array([[1640,2317],[1957,2317],[1985,2571],[2011,2886],[2000,2888],[1797,2571]])],1.,cv2.LINE_AA);W_=cv2.GaussianBlur(W_,(0,0),1.4)            # the cables stay in front of the Earth
m=m*(1-W_);c=c*(1-m[...,None])+g*m[...,None];glow=np.exp(-np.clip(q-R,0,None)/9)*(q>R)*(1-W_);c+=glow[...,None]*np.array([96,58,22],'f4')*.8
x0,y0,W=1508,1752,1050;H=int(W*16/9);o=np.clip(c[y0:y0+H,x0:x0+W],0,255).astype('u1');cv2.imwrite('src/concept.jpg',cv2.resize(o,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC),[1,95])

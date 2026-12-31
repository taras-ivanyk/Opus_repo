"""px9099796.jpg -> vest.jpg: the brand patch covered by a plain cloth patch, the numbers on the magazines removed"""
import cv2,numpy as np
a=cv2.imread('px9099796.jpg');k=4256/780.;m=np.zeros(a.shape[:2],'u1')
for x,y in((192,373),(289,373),(389,374)):cv2.circle(m,(int(x*k),int(y*k)),int(14*k),255,-1)
s=.25;b=cv2.inpaint(cv2.resize(a,None,fx=s,fy=s),(cv2.resize(m,None,fx=s,fy=s)>0).astype('u1'),7,cv2.INPAINT_TELEA);b=cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)
M=cv2.GaussianBlur(m,(0,0),6)[...,None]/255.;o=a*(1-M)+b*M
x0,x1,y0,y1=[int(v*k) for v in(206,318,238,344)];h,w=y1-y0,x1-x0;r=np.random.default_rng(1);z=cv2.GaussianBlur(r.normal(0,1,(h,w)),(0,0),2)*9+r.normal(0,4,(h,w));g=np.linspace(1.12,.86,h)[:,None]
q=np.clip(np.array([44,74,66.])*g[...,None]+z[...,None],0,255);cv2.rectangle(q,(16,16),(w-17,h-17),(78,112,104),3,cv2.LINE_AA)
sh=np.zeros(a.shape[:2],'f4');sh[y0+8:y1+14,x0+4:x1+12]=1;sh=cv2.GaussianBlur(sh,(0,0),9)[...,None];o*=1-.45*sh;al=np.zeros(a.shape[:2],'f4');al[y0:y1,x0:x1]=1;al=cv2.GaussianBlur(al,(0,0),1.5)[...,None];t=o.copy();t[y0:y1,x0:x1]=q;o=o*(1-al)+t*al;cv2.imwrite('vest.jpg',o.clip(0,255).astype('u1'))

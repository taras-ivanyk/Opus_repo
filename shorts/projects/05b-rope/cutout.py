"""Two cut-outs of real photos for space.py.   cutout.py SATCUT.png   (SATCUT: tools/matte.py src/sat.jpg SATCUT.png)
src/syncom.png : Syncom IV, turned upright: drum above, its mast points down, the cable hangs on the end of the mast
src/peak.png   : Mount Everest from the north (src/everest.jpg); the sky is cut away along the strongest edge from left to right"""
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1],-1).astype('f4');al=cv2.erode(a[...,3],np.ones((3,3)))[...,None]/255;h,w=a.shape[:2];c=a[...,:3]/255
p=np.concatenate([c*al,al],2);M=cv2.getRotationMatrix2D((1580,1490),-34,1);p=cv2.warpAffine(p,M,(w,h),flags=cv2.INTER_CUBIC,borderValue=(0,0,0,0)).clip(0,1)
ys,xs=np.where(p[...,3]>.5);p=p[ys.min()-4:ys.max()+5,xs.min()-4:xs.max()+5];al=np.maximum(p[...,3:],1e-4);c=(p[...,:3]/al).clip(0,1)
c=c**.62*1.25                                                                                     # the drum is nearly black: against black space it needs more light
cv2.imwrite('src/syncom.png',(np.concatenate([c,p[...,3:]],2)*255).clip(0,255).astype('u1'));m=p[...,3];yy=np.where(m.max(1)>.5)[0];print('syncom',p.shape,'end of the mast x',round(float(np.where(m[yy.max()-12]>.5)[0].mean())),'drum middle x',round(float(np.where(m[int(len(m)*.3)]>.5)[0].mean())))
b=cv2.imread('src/everest.jpg');k=1600/b.shape[1];b=cv2.resize(b,(1600,round(b.shape[0]*k)),interpolation=cv2.INTER_AREA);o=int(b.shape[0]*.25);b=b[o:int(b.shape[0]*.9)]
g=cv2.GaussianBlur(b,(0,0),1.2).astype('f4');E=sum(abs(g[2:,:,i]-g[:-2,:,i]) for i in range(3));E=np.pad(E,((1,1),(0,0)));E[:40]=0;E[345:]=0;H,Wd=E.shape
E=np.minimum(E,26.);C=np.zeros_like(E);B=np.zeros(E.shape,int);C[:,0]=E[:,0];R=7
for x in range(1,Wd):                                                                                # skyline = the path with the most contrast
    q=np.stack([np.roll(C[:,x-1],d)-.9*abs(d)**1.2 for d in range(-R,R+1)]);i=q.argmax(0);C[:,x]=E[:,x]+q.max(0);B[:,x]=(np.arange(H)-(i-R))%H
y=int(C[:,-1].argmax());P=np.zeros(Wd,int)
for x in range(Wd-1,-1,-1):P[x]=y;y=B[y,x]
m=np.clip(np.arange(H)[:,None]-P[None]-1,0,1)*255.;cv2.imwrite('src/peak.png',np.dstack([b,m]).astype('u1'));print('peak',b.shape,'summit',int(P.argmin()),int(P.min()))
v=b.copy();v[m==0]=(60,0,160);s=cv2.imread('src/syncom.png',-1).astype('f4');s=cv2.resize((s[...,:3]*s[...,3:]/255),None,fx=561/s.shape[0],fy=561/s.shape[0],interpolation=cv2.INTER_AREA);t=cv2.resize(s,None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA);s[-t.shape[0]:,:t.shape[1]//1]=np.maximum(s[-t.shape[0]:,:t.shape[1]],0);z=np.zeros((561,t.shape[1]+20,3));z[20:20+t.shape[0],10:10+t.shape[1]]=t
cv2.imwrite('t_cut.jpg',np.hstack([v[:561],s,z]))

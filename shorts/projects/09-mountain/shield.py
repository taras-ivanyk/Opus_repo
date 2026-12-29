"""m9b: Olympus Mons is wide and flat, so only the volcano is pressed to three quarters of its height; the cliffs and the astronaut stay"""
import cv2,numpy as np
im=cv2.imread('m9b.png').astype('f4');H,W=im.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype('f4');K=.74;yb=.475
L=lambda P:np.interp(np.arange(W)/W*100,*zip(*P))/100*H
top=L([(0,28.3),(5,27.1),(11,25.1),(20,21.9),(30,19.2),(35,17.5),(39.5,16.0),(42,15.8),(47,16.3),(55,16.2),(61,15.8),(67,16.4),(70,17.5),(80,20.5),(87,22.5),(95,25.2),(100,26.7)])
cl=L([(0,38),(4,39.2),(10,39.1),(17,38.8),(24,39.1),(28,39.3),(32,40.3),(36,41.7),(44,43.6),(50,44.1),(57,44.3),(62,45.3),(70,45.4),(76,46),(81,47),(88,47.2),(92,46.9),(100,46.7)])
sky=(yy<top[None]-10);Y,X=np.where(sky);i=np.random.default_rng(1).choice(len(Y),50000,replace=False);Y,X=Y[i],X[i];B=lambda x,y:np.stack([(x/W-.5)**p*(y/H-.12)**q for p in range(5) for q in range(3) if p+q<=4],-1)
c=np.linalg.lstsq(B(X.astype('f8'),Y.astype('f8')),cv2.GaussianBlur(im,(0,0),4)[Y,X],rcond=None)[0];yc=np.minimum(yy,.20*H);f=(B(xx.astype('f8'),yc.astype('f8'))@c).astype('f4')
r0=(im-cv2.GaussianBlur(im,(0,0),3))[8:int(.135*H)];n=np.concatenate([r0,r0[::-1,::-1]]*6)[:H];f+=n      # the grain of the real sky, mirrored
w=np.clip((yy-(top[None]-70))/50,0,1)[...,None];P=im*(1-w)+f*w
A=cv2.GaussianBlur((yy>top[None]+5).astype('f4'),(0,0),1.0)[...,None];ys=(yb*H-(yb*H-yy)/K).astype('f4');src=cv2.GaussianBlur(im,(0,0),sigmaX=.01,sigmaY=.8);lay=cv2.remap(np.dstack([src*A,A]),xx,ys,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
gr=cv2.GaussianBlur(lay[...,:3],(0,0),.6);hz=f*.16+gr*.84;o=P*(1-lay[...,3:])+(hz+n*.6)*lay[...,3:]
F=cv2.GaussianBlur((yy>cl[None]-1).astype('f4'),(0,0),1.3)[...,None];o=o*(1-F)+im*F;o=np.clip(o,0,255).astype('u1');cv2.imwrite('m9c.png',o)
r=lambda q:cv2.resize(q,(540,945),interpolation=cv2.INTER_AREA);cv2.imwrite('t1.jpg',np.hstack([r(im.astype('u1')),r(o)]))

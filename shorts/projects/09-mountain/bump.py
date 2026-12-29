"""m13: the heap of snow in front of the climber becomes a tiny bump (the voice says: less than a millimetre)."""
import cv2,numpy as np
im=cv2.imread('m13.png').astype('f4');H,W=im.shape[:2];S=.36
cx,by=.505*W,.822*H;yy,xx=np.mgrid[0:H,0:W].astype('f4');X,Y=xx/W,yy/H;med=lambda a,b,c,d:np.median(im[int(c*H):int(d*H),int(a*W):int(b*W)].reshape(-1,3),0)
snow_up=med(.47,.53,.745,.765);shade=med(.30,.36,.798,.803);snow_dn=med(.44,.58,.835,.85)
step=lambda v,a,b:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))[...,None]
hole=(((X-.5)/.084)**2+((Y-.803)/.029)**2<1)|(((X-.436)/.036)**2+((Y-.8215)/.0085)**2<1);boot=(X>.535)&(Y<.7925)|(X<.436)&(Y<.8005);hole&=~boot
edge=.8065-.02*(X-.45);B=snow_up*(1-step(Y,.7905,.7955))+shade*step(Y,.7905,.7955);fade=1-step(X,.50,.57);B=B*fade+snow_up*(1-fade)*1.0;k=step(Y,edge-.0025,edge+.0035);B=B*(1-k)+snow_dn*k
rng=np.random.default_rng(3);p=im[int(.86*H):int(.93*H),int(.4*W):int(.7*W)];s=(p-cv2.GaussianBlur(p,(0,0),2)).std();n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('f4'),(0,0),.8);B=B+(n/n.std()*s)[...,None]
m=cv2.GaussianBlur(hole.astype('f4'),(0,0),1.8);m=np.where(boot,0,m)[...,None];P=im*(1-m)+B*m
A=cv2.GaussianBlur((((X-.495)/.068)**2+((Y-.8045)/.0225)**2<1).astype('f4')*(~((X>.533)&(Y<.7965))),(0,0),2.5)
M=np.array([[S,0,cx-S*cx],[0,S,by-S*by]],'f4');h=cv2.warpAffine(cv2.GaussianBlur(im,(0,0),1.1),M,(W,H),flags=cv2.INTER_CUBIC);a=cv2.warpAffine(A,M,(W,H))[...,None]
o=np.clip(P*(1-a)+h*a,0,255).astype('u1');cv2.imwrite('m13b.png',o)
z=1.3;w,hh=W/z,H/z;c=o[int(H-hh):,int((W-w)/2):int((W+w)/2)];c=cv2.resize(c,(540,945),interpolation=cv2.INTER_AREA);k=o[int(.7*H):int(.9*H),int(.3*W):int(.7*W)];k=cv2.resize(k,None,fx=945/k.shape[0],fy=945/k.shape[0]);cv2.imwrite('t5.jpg',np.hstack([c,k]))

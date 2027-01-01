"""src/lead.jpg: the photo of a pencil (Pexels 56902) turned so that it hangs like the cable, its plain grey background continued to the right and downwards.  Run in the work folder"""
import cv2,numpy as np
a=cv2.rotate(cv2.imread('src/p56902.jpg'),cv2.ROTATE_90_CLOCKWISE)
def ext(im,n,ax):
    e=im[:,-260:] if ax==1 else im[-260:];m=cv2.GaussianBlur(e.astype('f4'),(0,0),60);last=m[:,-1:] if ax==1 else m[-1:];x=np.repeat(last,n,ax);x+=np.random.default_rng(1).normal(0,2.2,x.shape[:2]+(1,));k=260;r=np.linspace(0,1,k);r=r[None,:,None] if ax==1 else r[:,None,None];im=im.astype('f4');b=np.repeat(last,k,ax)
    if ax==1:im[:,-k:]=im[:,-k:]*(1-r)+b*r
    else:im[-k:]=im[-k:]*(1-r)+b*r
    return np.clip(np.concatenate([im,x],ax),0,255).astype('u1')
c=ext(ext(a,900,1),1300,0);cv2.imwrite('src/lead.jpg',cv2.resize(c,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA),[1,94])

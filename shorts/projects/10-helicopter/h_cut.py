"""cuts the real helicopter (cloud.mp4, NASA) out of every second frame; the crop follows it, so that the matte is fine"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
import cv2,numpy as np,json,matte
c=cv2.VideoCapture('cloud.mp4');J={}
for n in range(0,52):
    ok,f=c.read()
    if not ok or n%2:continue
    g=cv2.GaussianBlur(cv2.resize(f,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype('f4').mean(2),(0,0),1.5);m=(g<88).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));k,l,s,q=cv2.connectedComponentsWithStats(m);i=1+int(s[1:,4].argmax());x,y,w,h=[int(v*4) for v in s[i,:4]];cx,cy=x+w/2,y+h/2;L=int(max(w,h)*1.75);x0,y0=int(cx-L/2),int(cy-L/2);P=cv2.copyMakeBorder(f,L,L,L,L,cv2.BORDER_REFLECT_101);cr=P[y0+L:y0+2*L,x0+L:x0+2*L];a=matte.alpha(cr);a=a if a.dtype!=np.uint8 else a.astype('f4')/255
    r=1000/L;cr=cv2.resize(cr,(1000,1000),interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC);a=cv2.resize(a.astype('f4'),(1000,1000),interpolation=cv2.INTER_LINEAR);cv2.imwrite(f'hc/{n:03d}.png',np.dstack([cr,np.clip(a*255,0,255).astype('u1')]));J[n]=[x,y,w,h,L];print(n,J[n],flush=True)
json.dump(J,open('hc/box.json','w'))

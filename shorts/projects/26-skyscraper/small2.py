"""stairs2.mp4: straight down a stairwell of more than ten floors, a man leans over the rail (real photo, Pexels 1581727), the camera sinks into the eye and turns. ny2.mp4: Midtown Manhattan under storm clouds (real photo, Pexels 15327232), the clouds drift and come down. small2.py [stills]"""
import sys;sys.path.insert(0,'.')
from vid import *
a=cv2.imread('src/p1581727.jpg').astype('f4');cx,cy=1478,1532
def stairs(t):
    u=t/1.6;s=.84*(1.50**(u**1.1));R=cv2.getRotationMatrix2D((0,0),90+4-15*u,s);A=np.float32([[R[0,0],R[0,1],545-R[0,0]*cx-R[0,1]*cy],[R[1,0],R[1,1],850-R[1,0]*cx-R[1,1]*cy]])
    im=cv2.warpAffine(a,A,(1080,1920),flags=cv2.INTER_LINEAR if s>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101);yy,xx=np.mgrid[0:1920,0:1080].astype('f4');return im*(1-.30*np.clip((np.hypot((xx-545)/1.0,(yy-850)*.62)-330)/500,0,1))[...,None]
b=cv2.imread('src/p15327232.jpg');b=cv2.resize(b,None,fx=.47,fy=.47,interpolation=cv2.INTER_AREA).astype('f4');h,w=b.shape[:2];X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'));Yn=Y/h
m=cv2.GaussianBlur(np.clip((.405-Yn)/.10,0,1),(0,0),14);low=cv2.GaussianBlur(b,(0,0),40)
def ny(t):
    P=3.0;o=[]
    for ph in(0,.5):
        u=(t/P+ph)%1;dx=(u-.5)*250*m;dy=(u-.5)*90*m*(.6+.4*np.sin(X/300));o.append((cv2.remap(b,X-dx,Y-dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),1-abs(2*u-1)))
    f=(o[0][0]*o[0][1]+o[1][0]*o[1][1])/(o[0][1]+o[1][1]);f=f+(f-cv2.GaussianBlur(f,(0,0),50))*.18*(1-m)[...,None];f=f*np.interp(Yn,[0,.3,.5,1],[.62,.74,1.12,1.18]).astype('f4')[...,None]
    z=1920/h*(1.02+.05*t);A=np.float32([[z,0,540-.47*w*z],[0,z,1120-.60*h*z+14*t]]);return cv2.warpAffine(f,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
if len(sys.argv)>1:
    o=[cv2.resize(np.clip((stairs if x[0]=='s' else ny)(float(x[1:])),0,255).astype('u1'),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[1:]];cv2.imwrite('t_b.jpg',np.hstack(o),[1,90]);sys.exit()
for f,g,n in(('stairs2.mp4',stairs,39),('ny2.mp4',ny,44)):
    v=Out(f)
    for k in range(n):v.add(g(k/24))
    v.end()

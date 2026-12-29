"""a person pushes a thick steel ball with all their strength and it does not move: the body rocks, hands and feet stay, the grass waves, slow push-in.  push.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
from compose import wind
g=cv2.imread('g6.png');h,w=g.shape[:2];dep=cv2.resize(cv2.imread('g6.depth.png',0),(w,h)).astype('f4')/255;dep=cv2.GaussianBlur(dep,(0,0),5);q=w/432.;yy,xx=np.mgrid[0:h,0:w].astype('f4');X,Y=xx/q,yy/q
ss=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
m=cv2.resize(cv2.imread('../../gen/cut_03/g6.png',0),(w,h)).astype('f4')/255;ball=np.hypot(X-191.5,Y-383)<143;p=((m>.4)&~ball).astype('f4');p=cv2.GaussianBlur(cv2.dilate(p,np.ones((int(9*q),int(9*q)),'u1')),(0,0),5*q)
up=p*ss((X-306)/42)*ss((446-Y)/72)*ss((Y-250)/45)                                            # hands (left) and feet (below) stay; the back moves most
head=np.exp(-((X-323)**2+(Y-274)**2)/(2*11**2))*p
grass=ss((Y-452)/60)*(1-cv2.GaussianBlur(m,(0,0),6))
s=max(W/w,H/h);px=(w-W/s)*.62
gx,gy=np.meshgrid(np.arange(W,dtype='f4')/s+px,np.arange(H,dtype='f4')/s+(h-H/s)/2);cx,cy=(230*q,390*q)
def frame(t):
    z=.02+.055*t;d=cv2.remap(dep,gx,gy,cv2.INTER_LINEAR);k=1+z*(.25+.75*d);mx,my=cx+(gx-cx)/k-5*(t-.9)*(d-.5)*q*.6,cy+(gy-cy)/k
    e=np.sin(2*np.pi*(t/1.15)-.9);e=np.sign(e)*abs(e)**.75;tr=.35*np.sin(t*31)*max(0,e);dx,dy=-(4.6*e+tr)*q,(1.5*e+.4*tr)*q
    r=lambda M:cv2.remap(M,mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR);U,Hd,G=r(up),r(head),r(grass);wx,wy=wind(W,H,t+3,7.);nod=2.2*np.sin(2*np.pi*(t/1.15)-1.3)*q
    mx=mx-U*dx-Hd*nod*-.5-G*wx/s;my=my-U*dy-Hd*nod-G*wy/s
    return cv2.remap(g,mx.astype('f4'),my.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
if A_:
    F=[frame(float(t)) for t in A_];cv2.imwrite('t1.jpg',np.hstack([cv2.resize(f[480:1300,430:1080],None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA) for f in F]),[1,90]);cv2.imwrite('t2.jpg',cv2.resize(F[0],(540,960),interpolation=cv2.INTER_AREA),[1,88])
else:
    p_=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','push.mp4'],stdin=subprocess.PIPE)
    for n in range(54):p_.stdin.write(frame(n/24).tobytes())
    p_.stdin.close();p_.wait()

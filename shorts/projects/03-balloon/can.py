"""a hand crushes a thin can: the waist goes in under thumb and fingers, the metal folds, the rims tilt.  can.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
gy,gx=np.mgrid[0:H,0:W].astype('f4');a,b=load('can1.png').astype('f4'),load('can5.png').astype('f4');k=1920/700.;X=lambda x:x*k-8.6;Y=lambda y:y*k;sm3=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
xc,yw,hw=X(196),Y(366),66*k;T=.26
def frame(t):
    s=1-np.exp(-max(0.,t-T)/.045);s=s+.10*sm3((t-T-.15)/.4);v=t-T
    y=(gy-yw)/k;f=np.exp(-(y/47.)**2)+.10*np.sin(y/6.5)*np.exp(-(y/70.)**2);d=np.abs(gx-xc)/hw;w=np.where(d<1,d,np.exp(-((d-1)/.75)**2));side=np.sign(gx-xc);dx=side*hw*.46*s*f*w                                                    # the waist and the fingers on it move in
    tilt=.10*s*np.clip(-y/60.,-1,1)*np.exp(-np.clip(d-1,0,None)**2/.4);dy=-9*k*s*np.clip(-y/70.,-1.2,1.2)*np.exp(-np.clip(d-1,0,None)**2/.3)
    mx,my=gx+dx+tilt*(gy-yw)*.55*np.sign(-y)*np.clip(np.abs(y)/40.,0,1)*0+tilt*60*k*.0,gy+dy
    r=lambda i:cv2.remap(i,mx.astype('f4'),my.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);u=min(1.,s*1.0);o=r(a)*(1-u)+r(b)*u
    j=np.exp(-v/.07) if v>0 else 0;z=1.10+.05*t;return np.clip(cv2.warpAffine(o,np.float32([[z,0,xc*(1-z)+9*j*np.sin(t*91)+30],[0,z,yw*(1-z)+8*j*np.sin(t*77)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)*1.08,0,255).astype('u1')
if __name__=='__main__':
    if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','can.mp4'],stdin=subprocess.PIPE)
        for n in range(30):p.stdin.write(frame(n/24).tobytes())
        p.stdin.close();p.wait()

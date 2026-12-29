"""the empty glass sphere leaves the table by itself; its mirror image in the polished wood sinks away.  empty.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);im=load('g13.png').astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);k=2.2857;X=lambda x:x*k-8.6;Y=lambda y:y*k
CX,CY,R=X(240),Y(455),148*k;TB=Y(538);r=np.hypot(gx-CX,gy-CY);md=np.clip((R+17-r)/8,0,1);s3=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1));mr=s3((gy-Y(586))/34)*s3((gx-X(48))/105)*s3((X(434)-gx)/105)*(1-md)
P=load('glass_bg.png').astype('f4');u_=(np.hypot(gx-CX,gy-CY)>R+60)&(gy<Y(560));P=P+(im[u_]-P[u_]).mean(0)                                             # the same table without the sphere (edited by the picture model)
DS,DR=(im-P)*md[...,None],(im-P)*mr[...,None];lo=(np.clip((gy-TB+4)/8,0,1)*md)[...,None];mdi=np.clip((R-2-r)/4,0,1)[...,None];DB=DS*(1-lo)+np.clip(im-np.float32([20,22,24]),0,255)*mdi*lo                  # below the edge of the table: only the light on the glass, once it is in the air
def frame(t):
    u=np.clip((t-.45)/1.9,0,1);u=u*u*(3-2*u);h=95*u+4*np.sin(t*2.6)*u;sw=6*np.sin((t-.45)*1.9)*u;an=np.deg2rad(2.2*np.sin((t-.4)*1.5)*u);c,n=np.cos(an),np.sin(an);M=np.float32([[c,-n,CX-c*CX+n*CY+sw],[n,c,CY-n*CX-c*CY-h]]);o=P+cv2.warpAffine(DS*(1-min(1,h/70))+DB*min(1,h/70),M,(W,H),flags=cv2.INTER_LINEAR)+cv2.warpAffine(DR,np.float32([[1,0,sw],[0,1,h*.85]]),(W,H),flags=cv2.INTER_LINEAR)*(1-.45*u)
    o=np.clip(o,0,255);o=255*(o/255)**.80;z=1.06+.03*t;return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,CX*(1-z)],[0,z,(CY-60)*(1-z)-40]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','empty.mp4'],stdin=subprocess.PIPE)
    for n in range(62):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

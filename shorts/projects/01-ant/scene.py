"""the real ant as a giant in the savanna.  stand(background, ant frame, scale, x, y) -> picture; used by hero.py, legs.py, body.py, breath.py"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
import giant
gy,gx=np.mgrid[0:H,0:W].astype('f4')
def blades(seed,fine=4):                                     # tips of grass: fine columns of different height, -1..1
    r=np.random.default_rng(seed);n=cv2.resize(r.normal(0,1,(30,W//fine)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);m=cv2.resize(r.normal(0,1,(10,50)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);n=n+.8*m;return np.clip(n/n.std()/2,-1,1)
GN=blades(3)
def stand(bg,i,s,ax,ay,hide=62,haze=9,sh=.70,rim=.62,dy=0,front=None,A=None,sink=0,bow=0,FL=None):
    """feet disappear between blades of grass over the last `hide` pixels; dy = how far the body has sunk; front = (mask, picture) of grass that stays before the ant"""
    A=giant.ant(i) if A is None else A
    if sink or bow:                                          # the body goes down, the feet stay, the legs give way sideways
        y_,x_=np.mgrid[0:700,0:1280].astype('f4');w=np.clip((445-y_)/150,0,1);w=w*w*(3-2*w);lz=np.sin(np.clip((y_-285)/330,0,1)*np.pi);A=cv2.remap(A.astype('f4'),(x_-bow*lz*np.where(x_<470,-1.,.8)).astype('f4'),(y_-sink*w).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    c=np.dstack([A[...,:3]*A[...,3:],A[...,3]]).astype('f4');M=np.float32([[s,0,ax],[0,s,ay+dy]]);c=cv2.warpAffine(c if s>=1 else cv2.GaussianBlur(c,(0,0),.33/s),M,(W,H),flags=cv2.INTER_LINEAR);q=c[...,3]
    n,l,st,_=cv2.connectedComponentsWithStats((q>.25).astype('u1'));k=np.zeros((H,W),'u1')
    if n>1:k=(l==1+st[1:,4].argmax()).astype('u1')
    keep=cv2.GaussianBlur(cv2.dilate(k,np.ones((7,7),'u1')).astype('f4'),(0,0),1.2);c*=keep[...,None];q=c[...,3]
    FL=FL or ([0,60,110,180,330,470,545,640,750,900,1000],[432,438,442,428,470,590,598,560,436,432,434]);foot=ay+s*np.interp((gx[0]-ax)/s,*FL);h=hide*s*1.25;Lb=bg.astype('f4').mean(2);Lh=Lb-cv2.GaussianBlur(Lb,(0,0),sigmaX=5*s+2,sigmaY=9*s+4);Lh=np.clip(Lh/(Lh[int(ay+s*380):int(min(H,ay+s*640))].std()+1e-3),-2.2,2.6);g=np.clip(((gy-(foot[None]-h))/h*1.9-1.05+.42*Lh)/.40,0,1);g[:int(ay+s*300)]=0
    o=bg.astype('f4').copy();fy=ay+s*430;z_=np.exp(-((gx-(ax+s*560))/(s*760))**4-((gy-(ay+s*230))/(s*330))**4)[...,None];o=o*(1-z_)+cv2.GaussianBlur(o,(0,0),1.1)*z_          # the place around the giant is as sharp as the giant
    # shadow: dark grass under the body, a long soft shadow away from the low sun (left)
    w=cv2.warpAffine(q,np.float32([[1,-.9,.9*fy],[0,-.20,fy*1.20+s*10]]),(W,H),flags=cv2.INTER_LINEAR);S=cv2.GaussianBlur(w,(0,0),9*s)*.75;S=np.maximum(S,np.exp(-((gx-(ax+s*450))/(s*330))**2-((gy-(fy+s*22))/(s*46))**2)*1.1);S=np.maximum(S,np.exp(-((gx-(ax+s*430))/(s*300))**2-((gy-(fy+s*70))/(s*95))**2)*.62);S=np.clip(S,0,1.15);S*=np.clip((gy-(fy-s*75))/(s*55),0,1)*(.72+.28*(GN*.5+.5));o*=1-(S*sh)[...,None]*np.array([.82,.90,1.],'f4')
    r=np.clip(q-np.roll(q,int(9*s),1),0,1)*q+.5*np.clip(q-np.roll(q,int(9*s),0),0,1)*q;r=cv2.GaussianBlur(r,(0,0),2.2*s)*np.clip((cv2.GaussianBlur(q,(0,0),16*s)-.42)/.18,0,1)*np.clip((ay+s*330-gy)/(s*60),0,1);lay=c[...,:3]*np.array([.86,.97,1.06],'f4')+q[...,None]*haze*np.array([.80,.95,1.1],'f4')+r[...,None]*rim*np.array([96,168,232],'f4')
    a=(1-g)[...,None];o=o*(1-c[...,3:]*a)+lay*a
    if front is not None and front is not True:o=o*(1-front[0][...,None])+front[1]*front[0][...,None]
    return o

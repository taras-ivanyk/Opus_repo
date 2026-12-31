"""lift2.mp4: glass elevator seen from outside, rising (real photo, Pexels 6249432). The cabin is cut out and moves along its rails: every rail runs to one vanishing point, so going up = getting smaller towards that point.
What was behind it is the same shaft from higher up, enlarged towards the viewer by the same rule. lift.py [stills]"""
import sys;sys.path.insert(0,'.')
from vid import *
q=.4267*1.06;a=cv2.resize(cv2.imread('src/p6249432.jpg'),None,fx=q,fy=q,interpolation=cv2.INTER_AREA).astype('f4');h,w=a.shape[:2];V=np.array([985.,-2900.])*q
top=[(600,2150),(655,2088),(740,2030),(830,2000),(920,1986),(1010,1988),(1100,2008),(1190,2045),(1270,2098),(1328,2165),(1356,2260),(1372,2400),(1396,2520),(1408,2612),(1410,2720),(1414,2826),(1424,2960),(1432,3088),(1444,3230),(1454,3362),(1470,3500)]
bot=[(951+528*np.cos(t),3692+417*np.sin(t)) for t in np.linspace(-.15,np.pi+.12,40)];left=[(440,3580),(462,3493),(484,3300),(502,3112),(519,2874),(538,2683),(550,2474),(578,2290)]
P=(np.array(top+bot+left)*q).astype('f4');M=np.zeros((h,w),'u1');cv2.fillPoly(M,[np.round(P*16).astype('i4')],1,cv2.LINE_8,4);m=cv2.GaussianBlur(cv2.erode(M,np.ones((3,3),'u1')).astype('f4'),(0,0),.9)
X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
def about(k):return ((X-V[0])/k+V[0]).astype('f4'),((Y-V[1])/k+V[1]).astype('f4')
up=cv2.remap(a,*about(1.55),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
R=cv2.dilate(M,np.ones((25,25),'u1'));xr=(1181+.042*(Y/q-1850))*q;xl=(555-.0944*(Y/q-1850))*q;yel=np.clip((X-xr)/3+.5,0,1)
def row(y0):                                    # the wall beside the shaft as it looks at height y0, carried along the lines to the vanishing point
    s=cv2.GaussianBlur(a,(0,0),sigmaX=.8,sigmaY=9);k=(y0*q-V[1])/(Y-V[1]);return cv2.remap(s,(V[0]+(X-V[0])*k).astype('f4'),np.full((h,w),y0*q,'f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
u=np.clip((Y/q-1930)/(4400-1930),0,1)[...,None];wall=row(1930)*(1-u)+row(4400)*u+np.random.default_rng(1).normal(0,1.5,(h,w,1)).astype('f4')
dark=np.interp(np.arange(h)/q,[1950,2600,3500,4500],[1,.72,.34,.20]).astype('f4')[:,None,None]
sh=np.clip(np.minimum(X-xl-4,xr-X)/4+.5,0,1)*np.clip((Y/q-1960)/90,0,1)                                     # the whole shaft below that height, down to the lower edge: no round border stays behind
R2=np.maximum(R,np.roll(R,int(170*q),0));s1=cv2.GaussianBlur(R2.astype('f4'),(0,0),9)*yel;pl=a*(1-s1[...,None])+wall*s1[...,None];sh=np.maximum(sh,cv2.GaussianBlur(R.astype('f4'),(0,0),5)*(1-yel))[...,None];pl=pl*(1-sh)+up*dark*sh
A=np.dstack([a*m[...,None],m]).astype('f4')
def frame(t):
    k=1.075-.185*t/1.04;c=cv2.remap(A,*about(k),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);n=8                               # movement blur: a few moments in one frame
    c2=cv2.remap(A,*about(k-.003),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);c=(c+c2)/2
    o=pl*(1-c[...,3:])+c[...,:3];z=(1/1.06)*(1+.05*t);x0=int(.045*w);T=np.float32([[z,0,540-(x0+.5*1080*1.06)*z],[0,z,960-h/2*z]]);return cv2.warpAffine(o,T,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    if len(sys.argv)>1:
        cv2.imwrite('t_a.jpg',np.hstack([cv2.resize(np.clip(frame(float(x)),0,255).astype('u1'),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[1:]]),[1,90]);sys.exit()
    v=Out('lift2.mp4')
    for n in range(28):v.add(frame(n/24))
    v.end()

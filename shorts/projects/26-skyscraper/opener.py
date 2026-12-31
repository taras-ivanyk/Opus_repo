"""Shot 1: real photo of the Burj Khalifa above the fog (Pexels 6868159). Only the fog moves: every pixel of a building stays where it is in the photo, frame 0 is the photo itself. The camera rises. Sky above the photo is its own top edge, continued.
opener.py [stills t t t]"""
import sys;sys.path.insert(0,'.')
from vid import *
im=cv2.imread('src/p6868159c.jpg').astype('f4');h,w=im.shape[:2];up=1700
top=cv2.GaussianBlur(im[:60],(0,0),40).mean(0);g=cv2.GaussianBlur(im[:400].mean(1)[None],(0,0),9)[0]
slope=(g[10]-g[300])/290                                          # keep the darkening of the sky going, slower and slower
ext=np.zeros((up,w,3),'f4')
for y in range(up):
    d=up-y;ext[y]=top+slope*380*(1-np.exp(-d/380))
big=np.vstack([ext,im]);big[:up+30]+=np.random.default_rng(1).normal(0,1.2,(up+30,w,1))
seam=cv2.GaussianBlur(big[up-120:up+120],(0,0),25);k=np.clip(1-abs(np.arange(-120,120))/110,0,1)[:,None,None];big[up-120:up+120]=big[up-120:up+120]*(1-k)+seam*k
smooth=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
# what is solid: fine detail (facades, cranes, roofs, streets) and the lake; the fog has neither
L=im@np.array([.114,.587,.299],'f4');L1=cv2.GaussianBlur(L,(0,0),1.6);act=cv2.GaussianBlur(abs(L1-cv2.GaussianBlur(L1,(0,0),7)),(0,0),7);TH=1.15*np.percentile(act[1880:1990,1750:2300],98)           # limit = what plain fog of this photo shows
sat=cv2.GaussianBlur(cv2.cvtColor(im.astype('u1'),cv2.COLOR_BGR2HSV)[...,1].astype('f4'),(0,0),12);Y=np.arange(h,dtype='f4')[:,None]/h
solid=cv2.morphologyEx(((act>TH)|((sat>105)&(Y>.58))).astype('u1'),cv2.MORPH_OPEN,np.ones((11,11),'u1'));solid=cv2.dilate(solid,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
dist=cv2.distanceTransform(1-solid,cv2.DIST_L2,5)
m=cv2.GaussianBlur(smooth((dist-8)/230),(0,0),12)*smooth(dist/40)*smooth((Y-.49)/.05)*smooth((.80-Y)/.10)          # 0 on every building and near it, 1 in the open fog
rng=np.random.default_rng(5);a,b=int(.47*h),int(.80*h);XX,YY=np.meshgrid(np.arange(w,dtype='f4'),np.arange(a,b,dtype='f4'))
noise=sum(q*cv2.resize(rng.normal(0,1,(n,int(n*w/(b-a)*.6))).astype('f4'),(w,b-a),interpolation=cv2.INTER_CUBIC) for n,q in((7,.8),(16,.5),(36,.25)))
band=smooth((YY/h-.50)/.05)*smooth((.74-YY/h)/.10)
def fog(t):                                                         # the open fog slides to the right, in front of the feet it only gets a little thicker and thinner; t = 0 changes nothing
    if t<=0:return big
    o=big.copy();dx=64*t*m[a:b];q=cv2.remap(im,XX-dx,YY+dx*.10*np.sin(XX/420),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    n=cv2.remap(noise,XX-70*t,YY-a,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)-noise
    o[up+a:up+b]=q+(5.5*n*band)[...,None];return o
bx=.516*w;by=up+.55*h
def frame(t):
    u=t*24/32;s=.60*(1+.24*u);A=np.float32([[2*s,0,1080-2*bx*s],[0,2*s,2*(1610+200*u+180*u**3)-2*by*s]])       # twice the size, then halved: no flicker in the fine rows of windows
    o=cv2.resize(cv2.warpAffine(fog(t),A,(2160,3840),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),(1080,1920),interpolation=cv2.INTER_AREA)
    return cv2.blur(o,(1,int(5+8*u*u)|1)) if t>0 else o
if __name__=='__main__':
    if len(sys.argv)>1:
        for x in sys.argv[1:]:cv2.imwrite(f't_open_{x}.png',np.clip(frame(float(x)),0,255).astype('u1'))
        e=im.copy();e[...,2]=np.maximum(e[...,2],255*(1-m));cv2.imwrite('t_open_mask.jpg',cv2.resize(e[int(.40*h):int(.82*h)].clip(0,255).astype('u1'),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA));print('limit',TH.round(2),'moving share of the rows .52-.70 h',m[int(.52*h):int(.70*h)].mean().round(2),'feet of the Burj',act[1860:1900,1500:1560].mean().round(2),'left towers',act[1890:1930,840:900].mean().round(2));sys.exit()
    v=Out('opener.mp4')
    for n in range(34):v.add(frame(n/24))
    v.end()

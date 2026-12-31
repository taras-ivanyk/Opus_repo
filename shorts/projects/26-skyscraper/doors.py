"""Shot 'With you in it': two real photos taken from inside the same elevator (Pexels 28951257, 28951258). The doors of the second one slide shut over the first; then the light of the cabin goes down."""
import sys;sys.path.insert(0,'.')
from vid import *
a=cv2.imread('src/p28951258.jpg').astype('f4');h,w=a.shape[:2]
# 9:16 crop of the photo, opening in the middle (x .235-.72)
cw=int(h*9/16*.93);cx=int(.478*w);ch=int(cw*16/9);y0=int(h*.035);x0=cx-cw//2
crop=lambda i:cv2.resize(i[y0:y0+ch,x0:x0+cw],(1080,1920),interpolation=cv2.INTER_AREA)
P=crop(a);L=(.235*w-x0)/cw*1080;R=(.722*w-x0)/cw*1080
out=cv2.imread('src/p28951257.jpg').astype('f4')
# what is outside: the photo itself, but without its own door edges, so that they never show twice
right=cv2.resize(a[y0:y0+ch,int(.722*w):int(.985*w)],(int((.985-.722)*w/cw*1080),1920),interpolation=cv2.INTER_AREA)
dw=right.shape[1];left=right[:,::-1]
edge=np.ones((1920,1080),'f4')
v=Out('doors.mp4');N=32
for n in range(N):
    t=n/24;p=ease((t+.12)/.78);im=P.copy();mid=(L+R)/2
    xl=L+(mid-L)*p;xr=R-(R-mid)*p
    # doors
    X=np.arange(1080)
    for x in range(int(np.ceil(xr)),1080):
        q=int(x-xr);im[:,x]=right[:,min(q,dw-1)]
    for x in range(int(xl),-1,-1):
        q=int(xl-x);im[:,x]=left[:,max(dw-1-q,0)]
    gap=max(0,xr-xl)
    if gap<3:
        im[:,int(mid)-2:int(mid)+3]*=.25
    # light from outside fades from the door faces as the gap closes, then the cabin light drops
    g=.42+.58*min(1,gap/(R-L))**.5
    k=np.ones((1080,),'f4')*g;k[int(xl)+1:int(np.ceil(xr))]=1
    im=im*k[None,:,None]
    if t>.86:
        fl=1 if (.90<t<.945) else .72;im*=fl
    z=1+.05*t;A=np.float32([[z,0,540*(1-z)],[0,z,900*(1-z)]]);im=cv2.warpAffine(im,A,(1080,1920),flags=cv2.INTER_LINEAR)
    v.add(im)
v.end()

"""opener.mp4: the old railway bridge in the Florida Keys (Pexels 9431639, seconds 8.95-12.1), brighter, almost three times as fast, the camera goes closer to the truss and its piers. src/wave_up.jpg -> src/wave.jpg: the NOAA photo in the tone of an old print instead of hard black and white."""
import sys;sys.path.insert(0,'.')
from vid import *
c=cv2.VideoCapture('bahia.mp4');F=[]
while True:
    ok,f=c.read()
    if not ok or len(F)>294:break
    F.append(f if len(F)>=212 else None)
N=28;v=Out('opener.mp4');q=np.arange(256)/255;w_=np.clip(q**.72*1.16,0,1);lut=(255*(w_*.45+.55*w_*w_*(3-2*w_))).astype('f4')
for n in range(N):
    u=n/(N-1);a=F[int(215+n*2.78)];z=1.06+.16*ease(u*.9+.05);cw=810/z;ch=1440/z;px=845-141*u;x=max(0,px-(205-20*u)/z*1.06);y=(1440-ch)*.42
    im=cv2.warpAffine(a,np.float32([[1080/cw,0,-x*1080/cw],[0,1920/ch,-y*1920/ch]]),(1080,1920),flags=cv2.INTER_CUBIC);im=lut[im];g=im.mean(2,keepdims=True);im=g+(im-g)*1.35;im*=np.array([1.03,1.0,.97],'f4');v.add(im)
v.end()
if 'opener' in sys.argv:raise SystemExit
a=cv2.imread('src/wave_up.jpg').astype('f4');g=cv2.GaussianBlur(a.mean(2),(0,0),1.6);g=np.clip((g-14)/226,0,1);g=.10+.80*g**1.05;h,w=g.shape;sky=np.clip(1-np.arange(h,dtype='f4')/(h*.42),0,1)[:,None];g=g-.16*sky*g+np.random.default_rng(1).normal(0,.018,g.shape)
o=np.stack([g*.88,g*.96,g*1.02],-1)*255;cv2.imwrite('src/wave.jpg',np.clip(o,0,255).astype('u1'),[1,94]);print('ok')
# more light and dark in the three grey clips (storm, fishing boat): -> *_c.mp4
def curve(src,out,lo,hi,sat,tint,a=0,b=1e9):
    c=cv2.VideoCapture(src);fps=c.get(5);w,h=int(c.get(3)),int(c.get(4));p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE);i=0
    while True:
        ok,f=c.read()
        if not ok or i/fps>b:break
        i+=1
        if i/fps<a:continue
        x=f.astype('f4')/255;g=x@np.array([.114,.587,.299],'f4');n=np.clip((g-lo)/(hi-lo),0,1);n=n*.72+.28*n*n*(3-2*n);n=.03+.95*n;y=n[...,None]+(x-g[...,None])*sat*1.2;p.stdin.write((np.clip(y*np.array(tint,'f4'),0,1)*255).astype('u1').tobytes())
    p.stdin.close();p.wait();print(out,i)
# the storm: storm.py

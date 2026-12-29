"""a5: the giant ant hits the ground, its legs give way, a cloud of dust shoots out.  fall.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('a5.png');yy,xx=np.mgrid[0:H,0:W].astype('f4');X,Y=xx/W,yy/H
body=np.exp(-((X-.52)/.17)**2-((Y-.555)/.085)**2);legs=np.exp(-((X-.50)/.42)**2-((Y-.56)/.10)**2);A0=np.clip(body*1.0+legs*.45,0,1)*np.clip((.74-Y)/.06,0,1)*np.clip((Y-.40)/.06,0,1)
r=np.random.default_rng(3);N=np.zeros((H,W),'f4')
for i,(a,b) in enumerate(((14,8),(28,16),(56,32),(112,63),(224,126))):N+=cv2.resize(r.normal(0,1,(a,b)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*.62**i
N=(N-N.mean())/N.std();PU=[]
for i in range(46):
    s=r.uniform(-1,1);PU.append(dict(x=.52+s*.40,y=r.uniform(.60,.70)-.03*abs(s),vx=s*r.uniform(.10,.30)+r.uniform(-.04,.04),vy=-r.uniform(.02,.16)*(1.2-abs(s)*.5),r0=r.uniform(26,60),r1=r.uniform(130,270),a=r.uniform(.35,.75),l=r.uniform(.9,1.7),ph=r.uniform(0,900),d=r.uniform(0,.10)))
def frame(t):
    T0=.10;u=np.clip(t/T0,0,1);off=-58*(1-u*u)+(9*np.exp(-(t-T0)/.10)*np.sin((t-T0)*38) if t>T0 else 0)
    o=cv2.remap(im,xx,(yy-off*A0).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype('f4');tt=max(0,t-T0);B=np.zeros((H,W),'f4')
    for p in PU:
        q=(tt-p['d'])/p['l']
        if not 0<q<1:continue
        e=1-np.exp(-3.2*q);cx,cy=(p['x']+p['vx']*e)*W,(p['y']+p['vy']*e)*H;R=p['r0']+(p['r1']-p['r0'])*e;x0,x1,y0,y1=max(0,int(cx-1.7*R)),min(W,int(cx+1.7*R)),max(0,int(cy-1.3*R)),min(H,int(cy+1.3*R))
        if x1-x0<4 or y1-y0<4:continue
        gx,gy=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1];g=np.exp(-((gx-cx)/(.80*R))**2-((gy-cy)/(.62*R))**2);n=N[((gy-cy*.8+p['ph'])%H).astype(int),((gx-cx*.8+p['ph']*1.7)%W).astype(int)]
        a=np.clip(g*(1+.42*n),0,1)*p['a']*np.clip(q*14,0,1)*(1-q)**1.1;B[y0:y1,x0:x1]=1-(1-B[y0:y1,x0:x1])*(1-a)
    c=np.array([136,186,222],'f4')*(1.05-.10*np.clip(N,-1.5,1.5)[...,None]*.5);o=o*(1-B[...,None])+c*B[...,None];z=1.10+.05*t;CX,CY=.52*W,.58*H;return np.clip(cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','fall.mp4'],stdin=subprocess.PIPE)
    for i in range(48):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

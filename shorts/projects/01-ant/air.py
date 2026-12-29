"""a17: dust drifts slowly into the breathing hole and is gone in the dark.  air.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('a17.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');CX,CY=.500*W,.4655*H;RX,RY=.165*W,.088*H
# the specks of the photo inside the dark hole go, the moving ones take their place
h=((xx-CX)/(RX*1.0))**2+((yy-CY)/(RY*1.0))**2;m=((h<1)&(cv2.GaussianBlur(f.max(2),(0,0),1.2)>38)&(abs(xx-CX)<RX*.92)&(yy>CY-RY*.72)&(yy<CY+RY*.62)).astype('u1');n,l,s,c=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
for i in range(1,n):
    if s[i,4]<2600 and s[i,2]<70 and s[i,3]<70:k[l==i]=1
k=cv2.dilate(k,np.ones((17,17),'u1'));P=cv2.inpaint(im,k*255,5,cv2.INPAINT_TELEA).astype('f4');q=cv2.GaussianBlur(k.astype('f4'),(0,0),2)[...,None];P=f*(1-q)+P*q
r=np.random.default_rng(11);D=[]
for i in range(150):
    D.append(dict(a=r.uniform(0,2*np.pi),t0=r.uniform(-6.5,2.6),life=r.uniform(3.2,6.0),r0=r.uniform(430,900),sw=r.uniform(-.9,.9),s=r.uniform(2.2,5.4)*(1 if r.random()<.86 else 2.1),b=r.uniform(.55,1.),ph=r.uniform(0,6.28)))
def frame(t):
    o=P.copy();L=np.zeros((H,W),'f4')
    for d in D:
        u=(t-d['t0'])/d['life']
        if not 0<u<1:continue
        rad=d['r0']*(1-u**1.7);a=d['a']+d['sw']*u+.05*np.sin(t*1.4+d['ph']);x=CX+rad*np.cos(a)*(.80+.2*u);y=CY+rad*np.sin(a)*(.92);inn=np.hypot((x-CX)/RX,(y-CY)/RY);al=np.clip(u*6,0,1)*np.clip((inn-.12)/.75,0,1)*d['b'];s=d['s']*(1-.35*u)
        if al<=.01:continue
        x0,x1,y0,y1=int(x-5*s),int(x+5*s+1),int(y-5*s),int(y+5*s+1)
        if x0<0 or y0<0 or x1>W or y1>H:continue
        gx,gy=np.meshgrid(np.arange(x0,x1)-x,np.arange(y0,y1)-y);dd=np.hypot(gx,gy);g=np.clip((s*1.05-dd)/(1.2+.28*s)+.5,0,1);L[y0:y1,x0:x1]=np.maximum(L[y0:y1,x0:x1],g*al)
    o=o*(1-L[...,None]*.92)+np.array([168,205,232],'f4')*(L*.92)[...,None];z=1+.045*t+.012*t*t;return np.clip(cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR),0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','air.mp4'],stdin=subprocess.PIPE)
    for i in range(80):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

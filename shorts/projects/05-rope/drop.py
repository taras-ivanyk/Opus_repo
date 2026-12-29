"""r1: the cable comes down from the sky and lands next to the man.  drop.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r1.png');yy,xx=np.mgrid[0:H,0:W].astype('f4');f=im.astype('f4');x0=.4985*W
col=f[int(.05*H):int(.60*H),int(x0)-24:int(x0)+24].mean(2);d=abs(col-cv2.GaussianBlur(col,(0,0),9)).mean(0);x0=int(x0)-24+int(np.argmax(d));xb=x0
cb=f[int(.70*H):int(.88*H),int(x0)-30:int(x0)+30].mean(2);d=abs(cb-cv2.GaussianBlur(cb,(0,0),9)).mean(0);xb=int(x0)-30+int(np.argmax(d));print('cable x',x0,xb)
yl=.905*H;mx=lambda y:x0+(xb-x0)*np.clip((y/H-.3)/.5,0,1);cx_=mx(yy);m=(abs(xx-cx_)<9)&(yy<yl+14);m|=(((xx-xb)/34)**2+((yy-yl-6)/20)**2<1)
P=f.copy()
for y in range(int(yl)+30):
    a=np.where(m[y])[0]
    if len(a):a0,a1=a[0],a[-1];l=f[y,max(0,a0-14):a0-1].mean(0);r=f[y,a1+2:a1+15].mean(0);w=np.linspace(0,1,a1-a0+1)[:,None];P[y,a0:a1+1]=l*(1-w)+r*w
q=cv2.GaussianBlur(m.astype('f4'),(0,0),2)[...,None];hf=f-cv2.GaussianBlur(f,(0,0),2.5);P=P+np.roll(hf,40,1)*q*(yy[...,None]<yl+40)
rg=np.random.default_rng(3);puff=[(rg.uniform(-1,1),rg.uniform(.2,1),rg.uniform(9,26)) for _ in range(26)]
def frame(t):
    T=.95;q=np.clip(t/T,0,1);ye=(.30+.605*q**1.7)*H if t<T else yl;sw=(1-q)*1.0;n=90;ys=np.linspace(-20,ye,n);A=16*sw+ (5*np.exp(-(t-T)/.35)*np.sin((t-T)*22) if t>T else 0)
    xs=mx(ys)+A*np.sin(ys/H*4.2+t*5.2)*np.clip(ys/H,0,1)**1.3+(0 if t<T else 0);pts=(np.stack([xs,ys],1)*16).round().astype('i4');L=np.zeros((H,W),'f4');cv2.polylines(L,[pts],False,1.,6,cv2.LINE_AA,4);o=P.copy();dk=cv2.GaussianBlur(L,(0,0),.7)[...,None];o=o*(1-dk*.86)+np.array([92,88,84],'f4')*dk*.86
    S=np.zeros((H,W),'f4');cv2.polylines(S,[pts-np.array([26,0])],False,1.,2,cv2.LINE_AA,4);o+=cv2.GaussianBlur(S,(0,0),.7)[...,None]*52
    hx,hy=xs[-1],ys[-1];k=np.zeros((H,W),'f4');cv2.rectangle(k,(int(hx)-11,int(hy)-38),(int(hx)+11,int(hy)+6),1.,-1);cv2.circle(k,(int(hx),int(hy)-42),8,1.,4,cv2.LINE_AA);k=cv2.GaussianBlur(k,(0,0),1.6)[...,None];o=o*(1-k)+(np.array([70,72,78],'f4')*(1+.7*np.clip((hx-xx)/12,-1,1)[...,None]))*k            # the weight at its end
    if t>T:
        s=t-T;D=np.zeros((H,W),'f4')
        for a,b,r in puff:cv2.circle(D,(int((xb+a*(30+170*(1-np.exp(-s*3))))*16),int((yl+12-b*46*(1-np.exp(-s*4))+20*s)*16)),int((r+44*s)*16),float(.30*np.exp(-s*1.7)),-1,cv2.LINE_AA,4)
        D=np.clip(cv2.GaussianBlur(D,(0,0),11),0,.8)[...,None];o=o*(1-D)+np.array([150,186,214],'f4')*D
    return np.clip(o,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','drop.mp4'],stdin=subprocess.PIPE)
    for i in range(76):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

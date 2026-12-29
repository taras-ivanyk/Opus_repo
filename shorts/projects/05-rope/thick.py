"""r5: the cable gets thicker towards the top, strand by strand, while the voice says so.  thick.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r5.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');yb=.752*H;yt=.075*H
row=f[int(.30*H):int(.60*H),int(.44*W):int(.56*W)].mean(2);d=cv2.GaussianBlur(row,(0,0),2).mean(0);c=int(.44*W)+int(np.argmin(d));lo=d.min();th=(lo+np.median(d))/2;w=np.where(d<th)[0];a0,a1=int(.44*W)+w[0],int(.44*W)+w[-1];c=(a0+a1)/2;hw=(a1-a0)/2+1.5;print('cable',a0,a1)
m=(abs(xx-c)<hw+7)&(yy>yt-40)&(yy<yb+16);P=f.copy()
for y in range(int(yt)-40,int(yb)+16):
    a,b=int(c-hw-7),int(c+hw+7);l=f[y,a-16:a-1].mean(0);r=f[y,b+1:b+16].mean(0);k=np.linspace(0,1,b-a+1)[:,None];P[y,a:b+1]=l*(1-k)+r*k
hf=f-cv2.GaussianBlur(f,(0,0),3);q=cv2.GaussianBlur(m.astype('f4'),(0,0),2)[...,None];P+=np.roll(hf,70,1)*q
fade=np.clip((yy-(yt-30))/(.085*H),0,1);fade=fade*fade*(3-2*fade)
# the thin line to the boat in the photo goes, the cable itself now ends there
yz=.9075*H;xz=.4915*W;Pq=P.copy();mm=np.zeros((H,W),'u1');cv2.line(mm,(int(c),int(yb-6)),(int(xz),int(yz)),1,13);pt=np.roll(P,17,1);q=cv2.GaussianBlur(mm.astype('f4'),(0,0),1.6)[...,None];P=P*(1-q)+pt*q
rg=np.random.default_rng(5);nw=cv2.GaussianBlur(rg.normal(0,1,(H,W+800)).astype('f4'),(0,0),sigmaX=.9,sigmaY=5);nw/=nw.std();nb=cv2.resize(rg.normal(0,1,(60,40)).astype('f4'),(W+800,H),interpolation=cv2.INTER_CUBIC)
wrap=cv2.GaussianBlur(P,(0,0),26)
def frame(t):
    e=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));A=4.6*e((t-.35)/1.35)+12.6*e((t-2.75)/2.6);h=np.clip((yz-yy)/(yz-yt),0,1.25);cx=c+(xz-c)*np.clip((yy-yb)/(yz-yb),0,1);w0=3.4+4.9*np.clip(h/.45,0,1);W2=w0*(1+A*h**2.1);dx=xx-cx;n=np.clip(dx/W2,-1,1);th=np.arcsin(n);ln=np.sqrt(1-n*n)
    st=np.clip(7.+W2*.17,7.,36.);s_=th*W2;p=(s_+yy*.62)/st;k=p-np.floor(p);cy=1-(2*k-1)**2;fine=np.sin((s_*1.0-yy*1.35)/st*2*np.pi*1.55)*.5                                   # strands, and the thin wires inside each strand
    body=30+88*(.35+.65*ln)*(.42+.58*np.sqrt(np.clip(cy,0,1)));body*=1+.10*fine*np.clip(st/9,0,1);side=np.exp(-((n-.80)/.26)**2)*(.55+.45*cy);refl=np.exp(-((n+.55)/.30)**2)*.30*(.5+.5*cy)
    ny=cv2.remap(nw,(s_+W/2+200).astype('f4'),yy,cv2.INTER_LINEAR);body*=1+.055*ny+.05*nb[:H,:W]
    o=body[...,None]*np.array([1.03,.97,.92],'f4')+side[...,None]*np.array([72,140,196],'f4')*.95+refl[...,None]*np.array([120,104,90],'f4')
    ed=np.exp(-np.clip((W2-abs(dx)),0,None)/(2.+W2*.045))[...,None];o=o*(1-.55*ed)+wrap*.55*ed;hz=np.clip(.06+.16*h,0,.3)[...,None];o=o*(1-hz)+wrap*hz
    a=(np.clip((W2-abs(dx))/1.7+.5,0,1)*fade*np.clip((yz-yy)/2+.5,0,1))[...,None];g_=cv2.GaussianBlur(np.clip(a,0,1),(0,0),22)[...,None]*.10;return np.clip(P*(1-g_)*(1-a)+o*a,0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','thick.mp4'],stdin=subprocess.PIPE)
    for i in range(180):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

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
rg=np.random.default_rng(3);puff=[(rg.uniform(-1,1),rg.uniform(.2,1),rg.uniform(9,26)) for _ in range(30)];coil=[(rg.uniform(-46,46),rg.uniform(-10,8),rg.uniform(46,118),rg.uniform(11,25),rg.uniform(-9,9),rg.uniform(0,360),rg.uniform(230,350)) for _ in range(17)]
def steel(o,P_,w=11):                                         # a twisted steel cable along the points P_
    p=(np.asarray(P_,'f4')*16).round().astype('i4');lay=lambda q,wd,s_:cv2.GaussianBlur(cv2.polylines(np.zeros((H,W),'f4'),[q],False,1.,wd,cv2.LINE_AA,4),(0,0),s_)[...,None]
    a=lay(p,w,.7);o=o*(1-a)+np.array([66,62,60],'f4')*a;a=lay(p-np.array([16,8]),max(1,int(w*.55)),1.0);o=o*(1-a)+np.array([142,138,134],'f4')*a;a=lay(p-np.array([30,14]),2,.8);o=o*(1-a*.9)+np.array([226,222,218],'f4')*a*.9
    q=np.asarray(P_,'f4');L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=int(L[-1]/11);K=np.zeros((H,W),'f4')
    for v in np.arange(n)*11.:
        i=min(np.searchsorted(L,v),len(q)-1);x,y=q[i]
        if -20<x<W+20 and -20<y<H+20:cv2.line(K,(int((x-w*.5)*8),int((y+4)*8)),(int((x+w*.5)*8),int((y-4)*8)),1.,2,cv2.LINE_AA,3)
    a=lay(p,w-1,.5);K=cv2.GaussianBlur(K,(0,0),.6)[...,None]*a*.55;return o*(1-K)
def plumb(o,x,y,al=1.):                                       # the heavy end piece of the cable, y = its lower edge
    w,h=25,96;dx=(xx-x)/w;m=np.clip((1-abs(dx))*w/1.3+.5,0,1)*np.clip((yy-(y-h))/1.5,0,1)*np.clip((y+7*np.sqrt(np.clip(1-dx**2,0,1))-6-yy)/1.5,0,1);c=54+118*np.exp(-((dx+.42)/.26)**2)+40*np.exp(-((dx-.78)/.16)**2);c=c*(1-.45*(abs(yy-(y-h+15))<2.2))*(1-.45*(abs(yy-(y-22))<2.2));m=(m*al)[...,None];return o*(1-m)+c[...,None]*np.array([1.0,.985,.97],'f4')*m
G=yl+16
def frame(t):
    T=.55;U=1.02;o=P.copy();q=np.clip(t/T,0,1);ye=(.30*H+(G-.30*H)*q**1.7) if t<T else G;sw=1-q
    if t>.20:                                                   # shadow on the sand, sharper the closer the weight is
        k=np.clip((t-.20)/.35,0,1);S=np.exp(-((xx-xb-30-22*k)/(58+46*(1-k)))**2-((yy-G-3)/(8+8*(1-k)))**2)[...,None]*.55*k;o=o*(1-S)
    s=t-U;top=-40. if s<0 else -60+5900*s*s
    if s>0:
        k=min(1,s/.53);
        for j,(cx,cy,a_,b_,r_,st_,ln) in enumerate(coil):
            v=np.clip(k*len(coil)*1.05-j,0,1)
            if v>0:
                e=np.deg2rad(np.linspace(st_,st_+ln*v,46));c_,s_=np.cos(np.deg2rad(r_)),np.sin(np.deg2rad(r_));X_,Y_=a_*np.cos(e),b_*np.sin(e);sh=np.zeros((H,W),'f4');o=steel(o*(1-(np.exp(-((xx-xb-cx-12)/(a_*1.05))**2-((yy-G-cy-10)/(b_+4))**2)*.16*v)[...,None]),np.stack([xb+cx+X_*c_-Y_*s_,G-8+cy+X_*s_+Y_*c_],1),9)
    if top<ye-96:
        ys=np.linspace(top,ye-92,120);A=18*sw+(5*np.exp(-(t-T)/.3)*np.sin((t-T)*24) if T<t<U else 0)+(70*min(1,s/.5)**1.3 if s>0 else 0);h_=np.clip((ys-top)/max(1,ye-92-top),0,1);env=np.clip(ys/H,0,1)**1.3 if s<=0 else np.sin(np.pi*np.clip(h_,0,1))**.8
        xs=mx(ys)+A*np.sin(ys/H*(4.2 if s<=0 else 9.5)+t*(5.2 if s<=0 else 9))*env;o=steel(o,np.stack([xs,ys],1))
    o=plumb(o,mx(ye),ye)
    for t0,n_,big in ((T,30,1.),(U+.18,30,1.25)):
        if t>t0:
            z=t-t0;D=np.zeros((H,W),'f4')
            for a_,b_,r in puff[:n_]:cv2.circle(D,(int((xb+a_*(40+230*big*(1-np.exp(-z*3))))*16),int((G+6-b_*58*big*(1-np.exp(-z*4))+16*z)*16)),int((r+50*z)*16),float(.34*np.exp(-z*1.8)),-1,cv2.LINE_AA,4)
            D=np.clip(cv2.GaussianBlur(D,(0,0),11),0,.8)[...,None];o=o*(1-D)+np.array([150,186,214],'f4')*D
    return np.clip(o,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','h_drop.mp4'],stdin=subprocess.PIPE)
    for i in range(76):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

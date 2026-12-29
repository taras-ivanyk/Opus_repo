"""b2: the lens over the city swings a little on its cord, the real Moon inside it is round, the lights of the city twinkle.  city.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b2.png');k=np.zeros((H,W),'u1')
k[int(.628*H):int(.644*H),int(.283*W):int(.325*W)]=255
im=cv2.inpaint(im,k,5,cv2.INPAINT_TELEA);f=im.astype('f4')
sx0,sx1,sy0,sy1,dx=int(.232*W),int(.300*W),int(.7085*H),int(.7285*H),int(.070*W);sm=np.zeros((H,W),'f4');sm[sy0:sy1,sx0:sx1]=1;sm=cv2.GaussianBlur(sm,(0,0),2.2)[...,None];f=f*(1-sm)+np.roll(f,-dx,1)*sm;yy,xx=np.mgrid[0:H,0:W].astype('f4');CX,CY,RG=.505*W,.367*H,293.
# inside the glass: no old Moon, only dark glass with the lights of the city at its lower edge
d=np.hypot(xx-CX,yy-CY);old=((xx-.488*W)/(.232*W))**2+((yy-.335*H)/(.130*H))**2<1;ins=(d<RG*.985);lo=f[int(.475*H):int(.50*H),int(.42*W):int(.58*W)].reshape(-1,3);base=np.percentile(lo,30,0)*.92;sh=(1+.30*np.clip((d/RG-.72)/.28,0,1)**2)[...,None];fill=base*sh+np.random.default_rng(1).normal(0,1.6,(H,W,1))
m=cv2.GaussianBlur((old&ins).astype('f4'),(0,0),4)[...,None]*np.clip((RG*.985-d)/7,0,1)[...,None];g=f*(1-m)+fill*m
M=cv2.imwrite and cv2.imread('moon4k.png').astype('f4');q=cv2.GaussianBlur(M.max(2),(0,0),3)>40;ys,xs=np.where(q);X,Y,R=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2-7
mx,my,rm=.497*W,.352*H,212.;z=rm/R;mo=cv2.warpAffine(cv2.GaussianBlur(M,(0,0),.42/z),np.float32([[z,0,mx-X*z],[0,z,my-Y*z]]),(W,H),flags=cv2.INTER_LINEAR);dm=np.hypot(xx-mx,yy-my);a=np.clip((rm-dm)/1.4+.5,0,1)[...,None];gl=(np.exp(-np.clip(dm-rm,0,None)/34)*(d<RG*.97))[...,None];g=g*(1-a)+np.clip(mo*1.08,0,255)*a+gl*np.array([52,44,38],'f4')*(1-a)
# lens and cord are one stiff layer, the sky behind them is smooth
lm=(d<RG*1.075)|((abs(xx-.5055*W)<14)&(yy<CY));lay=cv2.GaussianBlur(lm.astype('f4'),(0,0),1.5)[...,None];P=g.copy();L=f[:,int(.02*W):int(.12*W)].mean(1);Rr=f[:,int(.88*W):int(.98*W)].mean(1);w=np.linspace(0,1,W)[None,:,None];sky=(L[:,None]*(1-w)+Rr[:,None]*w);sky=cv2.GaussianBlur(sky,(0,0),sigmaX=.01,sigmaY=9)+np.random.default_rng(3).normal(0,1.5,(H,W,1));pm=cv2.GaussianBlur(cv2.dilate(lm.astype('u1'),np.ones((61,61),'u1')).astype('f4'),(0,0),9)[...,None]*np.clip((.585*H-yy)/20,0,1)[...,None];P=P*(1-pm)+sky*pm
A4=np.dstack([g*lay,lay]).astype('f4');lights=np.clip((f.max(2)-120)/90,0,1)*(yy>.60*H);tw=np.random.default_rng(7).random((H//24+1,W//24+1)).astype('f4')*6.28
def frame(t):
    an=.85*np.sin(t*2.1+.4);T=cv2.getRotationMatrix2D((.5055*W,-.16*H),an,1);v=cv2.warpAffine(A4,T,(W,H),flags=cv2.INTER_CUBIC);b=P*(1+(lights*.15*cv2.resize(np.sin(tw*3+t*5),(W,H),interpolation=cv2.INTER_CUBIC))[...,None]);o=b*(1-v[...,3:])+v[...,:3];q=1+.05*t;return np.clip(cv2.warpAffine(o,np.float32([[q,0,.5*W*(1-q)],[0,q,.36*H*(1-q)]]),(W,H),flags=cv2.INTER_LINEAR),0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','city.mp4'],stdin=subprocess.PIPE)
    for i in range(72):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

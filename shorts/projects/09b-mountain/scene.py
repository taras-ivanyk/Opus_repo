"""The one picture nobody can film: the whole volcano, above the sea, under water and sunk into the sea floor.
Upper part: AI photo (split2). Below: the sea floor cut open, made of a real photo of rock layers (Pexels 11110872), bent down under the weight; the sunk part is the volcano's own rock.
scene.py still | scene.py up | scene.py down"""
import cv2,numpy as np,subprocess,sys
P='work/09b-mountain/';a=cv2.imread(P+'src/split2x.png').astype('f4');K=a.shape[1]/768;W=a.shape[1];T=int(150*K);H=int(1750*K)
rng=np.random.default_rng(4);x=np.arange(W)/K;yy=np.arange(H)[:,None]/K+150;yy=np.repeat(yy,W,1).astype('f4');xx=np.repeat(x[None],H,0).astype('f4')
def noise(sig,amp,n=W):
    v=cv2.GaussianBlur(rng.normal(0,1,(1,n)).astype('f4'),(0,0),sig)[0];return v/v.std()*amp
u_=np.clip(np.abs(x-384)/395,0,1);bowl=(.5+.5*np.cos(np.pi*u_))**.72
yc=1226-105*np.clip(1-((x-384)/300)**4,0,1)**.6+noise(26,3)+noise(5,1.2)                    # upper edge of the cut
ys=1226+415*bowl;yb=np.maximum(yc-4,ys+noise(30,4)+noise(6,2.2)-3)                                      # lower edge of the sunk part
can=np.zeros((H,W,3),'f4');n=min(H,a.shape[0]-T);can[:n]=a[T:T+n]
# layers
t=cv2.imread(P+'src/tx_11110872.jpg');s=2500/t.shape[1]*W/1536;t=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC).astype('f4');t=t[:, (t.shape[1]-W)//2:(t.shape[1]-W)//2+W]
g=t.mean(2,keepdims=True);t=(g+(t-g)*.55);t=((t/255)**1.35)*255*np.array([.62,.72,.84],'f4')
sag=np.maximum(0,ys-1226);d=yy-1226;dec=np.exp(-np.maximum(0,d-sag[None])/520);sy=(d-sag[None]*dec)*K*1.0+30*K
L=cv2.remap(t,xx*K,np.clip(sy,0,1e6).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
# sunk rock
ry=1105-(yy-1105)*.95;rx=384+(xx-384)*(1+.35*np.clip((yy-1105)/480,0,1))
R=cv2.remap(a,rx*K,ry.astype('f4')*K,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);g=R.mean(2,keepdims=True);R=(g+(R-g)*.3);q=np.clip((yy-1100)/170,0,1)[...,None];lo=cv2.GaussianBlur(R,(0,0),40*K/2);R=(R-lo)*1.5+lo*(1-q)+30*q;R=R*(1+.35*q);R=R*(1-q)+(R*np.array([.95,.98,1.03],'f4'))*q;R=can*(1-np.clip((yy-1085)/60,0,1)[...,None])+R*np.clip((yy-1085)/60,0,1)[...,None]
soft=lambda e,w:np.clip(e/w+.5,0,1)[...,None]
mid=(bowl[None]>.0)*np.clip((yb-yc)/60,0,1)[None];mL=soft(yy-yc[None],2.0)*(1-mid[...,None]*soft(yb[None]-yy,2.0));mR=soft(yy-yc[None]+20*0,46)*soft(yb[None]-yy,2.0)
sh=np.clip((yy-yb[None])/26,0,1)[...,None];L=L*(.35+.65*sh)
dep=np.clip((yy-1226)/650,0,1)[...,None];L=L*(1-.38*dep);side=np.clip(1-((xx-384)/470)**2,.45,1)[...,None]**.5;L*=side
edge=np.exp(-np.abs(yy-yc[None]-3)/3.0)[...,None]*(bowl[None,:,None]<.35)*34
out=can*(1-mL)+(L+edge)*mL;out=out*(1-mR)+np.clip(R,4,255)*mR
out=np.clip(out+rng.normal(0,2.2,(H,W,1)),0,255).astype('u1');cv2.imwrite(P+'src/whole.png',out)
if sys.argv[1]=='still':cv2.imwrite(P+'whole.jpg',cv2.resize(out,(768,1750),interpolation=cv2.INTER_AREA));sys.exit()
def clip(name,sec,f):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',P+name],stdin=subprocess.PIPE);N=int(sec*24)+2
    for i in range(N):
        top,z=f(i/24/sec);s=1080/W*z;p.stdin.write(cv2.warpAffine(out,np.array([[s,0,540-384*K*s],[0,s,-top*K*s]],'f4'),(1080,1920),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close();p.wait()
E_=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
M=1750-1366
clip('up.mp4',3.45,lambda u:(M*(1-E_((u-.03)/.72)),1.0))
def dn(u):
    z=1+.07*max(0,(u-.24)/.76)            # after the travel a slow push towards the sea floor, which stays at the dashed line
    return (M*(.3+.7*E_(u/.24)) if u<.24 else 0)+((1076-692/z) if u>=.24 else 0)+(M*(z-1)*0),z
clip('down.mp4',3.55,dn)

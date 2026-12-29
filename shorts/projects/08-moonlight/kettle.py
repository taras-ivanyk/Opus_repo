"""b11: steam keeps rising from the kettle, the lens glints.  kettle.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b11.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')
z=np.zeros((H,W),'u1');cv2.fillPoly(z,[np.int32([(x*W,y*H) for x,y in((.34,.255),(.54,.255),(.545,.35),(.528,.3708),(.40,.3708),(.36,.35))])],1);cv2.fillPoly(z,[np.int32([(x*W,y*H) for x,y in((.428,.3862),(.507,.3862),(.507,.412),(.428,.412))])],1)
lo=cv2.GaussianBlur(f,(0,0),40);st=np.clip((f.mean(2)-np.array([52.],'f4'))/70,0,1)*cv2.GaussianBlur(z.astype('f4'),(0,0),9)
bg=cv2.inpaint(cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.resize(cv2.dilate(((st>.12)&(z>0)).astype('u1'),np.ones((21,21),'u1')),None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST)*255,7,cv2.INPAINT_TELEA);bg=cv2.GaussianBlur(cv2.resize(bg,(W,H),interpolation=cv2.INTER_CUBIC).astype('f4'),(0,0),5)
m=(cv2.GaussianBlur(cv2.dilate(((st>.12)&(z>0)).astype('u1'),np.ones((25,25),'u1')).astype('f4'),(0,0),8)*np.where(yy<.40*H,np.clip((.3712*H-yy)/2,0,1)+np.clip((yy-.3858*H)/2,0,1),1))[...,None];P=f*(1-m)+(bg+np.random.default_rng(2).normal(0,1.6,(H,W,1)))*m;stm=np.clip((f.mean(2)-bg.mean(2))/150,0,1)*m[...,0]
# the loop on the side of the pot goes, one handle is enough; the real Moon hangs in the free sky
lp=np.zeros((H,W),'u1');cv2.fillPoly(lp,[np.int32([(x*W,y*H) for x,y in((.5330,.4345),(.560,.4275),(.594,.437),(.597,.471),(.582,.491),(.5615,.5000),(.5535,.4915),(.5580,.4720),(.5535,.4555),(.5395,.4500))])],255);h2=cv2.inpaint(np.clip(cv2.resize(P,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),0,255).astype('u1'),cv2.resize(lp,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA);h2=cv2.GaussianBlur(cv2.resize(h2,(W,H),interpolation=cv2.INTER_CUBIC).astype('f4'),(0,0),2.5)+np.random.default_rng(5).normal(0,1.6,(H,W,1));lq=cv2.GaussianBlur(lp.astype('f4')/255,(0,0),1.6)[...,None];P=P*(1-lq)+h2*lq
M=cv2.imread('moon4k.png').astype('f4');q=cv2.GaussianBlur(M.max(2),(0,0),3)>40;ys,xs=np.where(q);X,Y,R=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2-7;mx,my,rm=905.,330.,58.;z=rm/R;mo=cv2.warpAffine(cv2.GaussianBlur(M,(0,0),.42/z),np.float32([[z,0,mx-X*z],[0,z,my-Y*z]]),(W,H),flags=cv2.INTER_LINEAR);dm=np.hypot(xx-mx,yy-my);a_=np.clip((rm-dm)/1.4+.5,0,1)[...,None];P=P+(np.exp(-np.clip(dm-rm,0,None)/46)*.75+np.exp(-np.clip(dm-rm,0,None)/150)*.30)[...,None]*np.array([74,62,50],'f4')*(1-a_);P=P*(1-a_)+np.clip(mo*1.1,0,255)*a_
sx,sy=.334*W,.4185*H                                        # the tip of the spout, where the steam comes out
r=np.random.default_rng(4);N=[cv2.resize(r.normal(0,1,(9*2**i,6*2**i)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC) for i in range(4)]
def frame(t):
    u=np.clip((sy-yy)/(.150*H),0,1.3);cx=sx+95*u**1.2-(22*np.sin(u*3.1+t*1.5)+13*np.sin(u*6.3-t*2.2))*u;w=15+70*u**.85;d=(xx-cx)/w;a=np.exp(-d*d*1.6)*np.clip(u*16,0,1)*np.clip(1.12-u,0,1)**.8;s=0
    for i,n in enumerate(N):s=s+n[((yy+t*(150+60*i)*1.6+i*300)%H).astype(int),((xx+34*np.sin(yy/70+t+i))%W).astype(int)]*.58**i
    a=np.clip(a*(1.5-.6*u)*(1.05+.20*s),0,1)*.96;o=P*(1-a[...,None])+np.array([244,241,234],'f4')*a[...,None]
    g=np.exp(-((xx-(.30+.10*t)*W+.30*(yy-.32*H))/34)**2)*np.clip(1-((xx-.50*W)/(.205*W))**2-((yy-.345*H)/(.165*H))**2,0,1)**.6;return np.clip(o+g[...,None]*np.array([70,60,50],'f4')*.55,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','kettle.mp4'],stdin=subprocess.PIPE)
    for i in range(90):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

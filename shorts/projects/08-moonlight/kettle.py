"""b11: steam keeps rising from the kettle, the lens glints.  kettle.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b11.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')
z=np.zeros((H,W),'u1');cv2.fillPoly(z,[np.int32([(x*W,y*H) for x,y in((.34,.255),(.54,.255),(.545,.35),(.528,.3665),(.40,.3665),(.36,.35))])],1);cv2.fillPoly(z,[np.int32([(x*W,y*H) for x,y in((.428,.387),(.507,.387),(.507,.412),(.428,.412))])],1)
lo=cv2.GaussianBlur(f,(0,0),40);st=np.clip((f.mean(2)-np.array([52.],'f4'))/70,0,1)*cv2.GaussianBlur(z.astype('f4'),(0,0),9)
bg=cv2.inpaint(cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.resize(cv2.dilate(((st>.12)&(z>0)).astype('u1'),np.ones((21,21),'u1')),None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST)*255,7,cv2.INPAINT_TELEA);bg=cv2.GaussianBlur(cv2.resize(bg,(W,H),interpolation=cv2.INTER_CUBIC).astype('f4'),(0,0),5)
m=(cv2.GaussianBlur(cv2.dilate(((st>.12)&(z>0)).astype('u1'),np.ones((25,25),'u1')).astype('f4'),(0,0),8)*np.where(yy<.40*H,np.clip((.3675*H-yy)/5,0,1)+np.clip((yy-.386*H)/5,0,1),1))[...,None];P=f*(1-m)+(bg+np.random.default_rng(2).normal(0,1.6,(H,W,1)))*m;stm=np.clip((f.mean(2)-bg.mean(2))/150,0,1)*m[...,0]
sx,sy=.472*W,.418*H                                        # the lid, where the steam comes out
r=np.random.default_rng(4);N=[cv2.resize(r.normal(0,1,(9*2**i,6*2**i)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC) for i in range(4)]
def frame(t):
    u=np.clip((sy-yy)/(.165*H),0,1.3);cx=sx-(26*np.sin(u*3.1+t*1.5)+16*np.sin(u*6.3-t*2.2))*u;w=9+96*u**.9;d=(xx-cx)/w;a=np.exp(-d*d*1.6)*np.clip(u*16,0,1)*np.clip(1.12-u,0,1)**.8;s=0
    for i,n in enumerate(N):s=s+n[((yy+t*(150+60*i)*1.6+i*300)%H).astype(int),((xx+34*np.sin(yy/70+t+i))%W).astype(int)]*.58**i
    a=np.clip(a*(.62+.36*s),0,1)*.86;o=P*(1-a[...,None])+np.array([226,222,214],'f4')*a[...,None]
    g=np.exp(-((xx-(.30+.10*t)*W+.30*(yy-.32*H))/34)**2)*np.clip(1-((xx-.50*W)/(.205*W))**2-((yy-.345*H)/(.165*H))**2,0,1)**.6;return np.clip(o+g[...,None]*np.array([70,60,50],'f4')*.55,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]+[cv2.resize(cv2.imread(k),(400,711),interpolation=cv2.INTER_AREA) for k in('b12.png','b13.png')]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','kettle.mp4'],stdin=subprocess.PIPE)
    for i in range(90):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

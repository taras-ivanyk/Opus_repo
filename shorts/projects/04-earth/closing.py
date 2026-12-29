"""d13: the ground closes the hole, the person and their shadow stay where they are.  closing.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
import cv2,numpy as np,subprocess
from compose import moves
A=sys.argv[1:];im=cv2.imread('d13.png');h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype('f4');f=im.astype('f4')
man=np.zeros((h,w),'u1');cv2.fillPoly(man,[np.int32([(586,698),(596,680),(612,676),(624,684),(631,700),(627,715),(612,721),(598,716),(586,712)])],1);hole=cv2.dilate(man,np.ones((9,9),'u1'));g=cv2.inpaint(im,hole*255,6,cv2.INPAINT_TELEA).astype('f4')
patch=np.roll(f,(-62,16),(0,1));m=cv2.GaussianBlur(hole.astype('f4'),(0,0),3)[...,None];g=np.where(hole[...,None]>0,patch,g)*m+f*(1-m)          # grass from next to the person
sh=np.zeros((h,w),'f4');cv2.fillPoly(sh,[np.int32([(595,712),(604,716),(592,800),(582,880),(576,960),(580,1040),(478,1040),(505,960),(537,880),(562,800),(580,740)])],1.);sh=cv2.GaussianBlur(sh,(0,0),3.2)*np.clip((1030-yy)/170,0,1)*(1-cv2.GaussianBlur(man.astype('f4'),(0,0),1.5))
side=np.roll(f,-58,1);bl=lambda q:cv2.GaussianBlur(q,(0,0),12);w0=(sh>.85)&(yy>735)&(yy<900);k=np.clip(np.median(f[w0],0)/np.median(side[w0],0),.3,1);k=np.array([.74,.58,.47])
R=1-sh[...,None]*(1-k);wide=cv2.GaussianBlur(cv2.dilate((sh>.04).astype('u1'),np.ones((9,9),'u1')).astype('f4'),(0,0),4)*np.clip((1030-yy)/170,0,1);wide=wide[...,None];base=g*(1-wide)+side*wide          # sunny grass from the right side goes under the shadow
al=cv2.GaussianBlur(man.astype('f4'),(0,0),1.3)[...,None];S=1080/w*1.02;W,H=1080,1920;T=np.float32([[S,0,(W-w*S)/2],[0,S,(H-h*S)/2]])
CX,CY,RR=392.,671.,168.;K1=.905;M=[dict(type='close',c=[CX/w,CY/h],r=RR/w,far=2.25,k=[0,K1])]
# what grows over the closed place: ordinary grass of the same meadow, as light as its surroundings
sx,sy=235-CX,1085-CY;pt=cv2.warpAffine(f,np.float32([[1,0,-sx],[0,1,-sy]]),(w,h),borderMode=cv2.BORDER_REFLECT_101);mx,my=moves(xx,yy,w,h,M,1,9);shut=cv2.remap(base,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);far_=np.hypot(xx-CX,yy-CY);ring=(far_>RR*1.35)&(far_<RR*1.8);tone=min(1.16,float((np.median(shut[ring],0)/np.median(pt[far_<RR],0)).mean()));grass=pt*tone
area=np.clip((RR*1.62-far_)/(RR*.42),0,1);area=(area*area*(3-2*area))[...,None];rng=np.random.default_rng(3);ed=cv2.resize(rng.random((h//10,w//10)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)[...,None]
pit=np.clip((143-far_)/2+.5,0,1)[...,None];pitc=np.dstack([f*pit,pit])
def frame(t):
    u=np.clip((t-.35)/2.45,0,1);mx,my=moves(xx,yy,w,h,M,u,t);o=cv2.remap(base,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);v=u*u*(3-2*u)
    g_=np.clip((v-.50)/.42,0,1);al_=np.clip(g_*1.5-ed*.5*(1-g_),0,1)*area;o=o*(1-al_)+grass*al_                                    # the grass comes back in patches, not as one veil
    s_=1-K1*v;q=cv2.warpAffine(pitc,np.float32([[s_,0,CX*(1-s_)],[0,s_,CY*(1-s_)]]),(w,h),flags=cv2.INTER_AREA);dk=np.exp(-np.clip(far_-143*s_,0,None)/(5+9*s_))[...,None]*.55*(far_>143*s_)[...,None];o=o*(1-dk);o=o*(1-q[...,3:])+q[...,:3]
    o=o*R;o=o*(1-al)+f*al
    return np.clip(cv2.warpAffine(o,T,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(432,768),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','closing.mp4'],stdin=subprocess.PIPE)
    for n in range(106):p.stdin.write(frame(n/30).tobytes())
    p.stdin.close();p.wait()

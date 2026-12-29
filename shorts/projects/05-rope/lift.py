"""r2: the glass cabin climbs the cable; behind it lies a clean photo of the same place without cabin and cable (r2b).  lift.py [frames ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r2.png');pl=load('r2b.png').astype('f4')
box=[(.305,.325),(.50,.322),(.70,.330),(.695,.455),(.69,.572),(.505,.616),(.335,.568),(.315,.45)]
M=cut(im,[box],out=10,inn=26);M|=cv2.fillPoly(np.zeros((H,W),'u1'),[np.int32([(x*W,y*H) for x,y in ((.33,.345),(.68,.350),(.675,.55),(.505,.59),(.345,.55))])],1)>0
F=np.zeros((H,W),bool);up=im[int(.12*H):int(.24*H),int(.49*W):int(.53*W)].astype('f4');ju=int(np.argmax(up.mean((0,2))));ux=int(.49*W)+ju;cu=np.array(up[:,max(0,ju-1):ju+2].mean((0,1)),'f4')
row=im[int(.68*H):int(.74*H),int(.4945*W)-12:int(.4945*W)+12].astype('f4');j=int(np.argmin(row.mean((0,2))));lx=int(.4945*W)-12+j;col=np.array(row[:,max(0,j-1):j+2].mean((0,1)),'f4')
ys,xs=np.where(M);yb=ys.max();xb=int(xs[ys>yb-6].mean());yt=ys[abs(xs-ux)<8].min();dy=lambda t:(lambda u:.17*H*(u*u*.6+u*.4)-.03*H)(t/1.75);print('cabin',yt,yb,xb,'cable',ux,lx)
def under(t):                                               # the cable first, the cabin hides its ends
    o=pl.copy();L=np.zeros((H,W),'f4');cv2.line(L,(ux*16,0),(ux*16,int((yt-dy(t)+14)*16)),1.,6,cv2.LINE_AA,4);L=cv2.GaussianBlur(L,(0,0),.8)[...,None];o=o*(1-L)+cu*L
    L=np.zeros((H,W),'f4');cv2.line(L,(xb*16,int((yb-dy(t)-12)*16)),(lx*16,H*16+200),1.,5,cv2.LINE_AA,4);L=cv2.GaussianBlur(L,(0,0),.8)[...,None]*.94;return o*(1-L)+col*L
A=[int(v) for v in sys.argv[1:]];gx,gy=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'));ly=np.dstack([im.astype('f4')*soft(M,.9),soft(M,.9)])
def frame(t):a=cv2.remap(ly,gx,gy+np.float32(dy(t)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);return np.clip(under(t)*(1-a[...,3:])+a[...,:3],0,255).astype('u1')
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(n/24),(400,711),interpolation=cv2.INTER_AREA) for n in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','lift.mp4'],stdin=subprocess.PIPE)
    for n in range(44):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

"""r4b: only the steel cable (the ball at its end stays below the frame), let down through the canyon without end; it is its own flat layer in front of the picture, so nothing bends it.  hang.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r4b.png').astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')
g=im.mean(2);A=[]
for y in range(int(.04*H),int(.78*H),12):
    c=g[y-3:y+4,int(.45*W):int(.55*W)].mean(0);b=np.r_[c[:20],c[-20:]].mean();d=abs(c-b);k=np.where(d>.4*d.max())[0];A.append((y,int(.45*W)+(k[0]+k[-1])/2,k[-1]-k[0]))
A=np.array(A);sl,ic=np.polyfit(A[:,0],A[:,1],1);wd=float(np.median(A[:,2]))+3;print('cable at x %.0f, width %.1f'%(ic+sl*H/2,wd));cx=ic+sl*yy
# the photo without cable and ball
m=(abs(xx-cx)<wd*.5+7)&(yy<.86*H);m|=((xx-(ic+sl*.90*H))**2+(yy-.898*H)**2)<(.112*W)**2;m|=(abs(xx-cx)<.035*W)&(yy>.81*H)&(yy<.87*H);P=im.copy();hf=im-cv2.GaussianBlur(im,(0,0),5)
for y in range(H):
    q=np.where(m[y])[0]
    if len(q):
        a,b=q[0],q[-1];n=b-a+1;l=im[y,max(0,a-n):a][::-1];r=im[y,b+1:b+1+n][::-1];l=cv2.resize(l[None],(n,1))[0] if len(l)!=n else l;r=cv2.resize(r[None],(n,1))[0] if len(r)!=n else r;w=np.linspace(0,1,n)[:,None];w=w*w*(3-2*w);P[y,a:b+1]=l*(1-w)+r*w
q=cv2.GaussianBlur(m.astype('f4'),(0,0),2)[...,None];P=P*(1-q*.35)+cv2.GaussianBlur(P,(0,0),1.6)*q*.35
# a long strip of the photographed cable, evened out in light, its ends melt into each other
n0,n1=int(.05*H),int(.74*H);hw=wd*.5;us=np.linspace(-1.12,1.12,41)[None].astype('f4');ry=np.arange(n0,n1)[:,None].astype('f4');S=cv2.remap(im,(ic+sl*ry+us*hw).astype('f4'),ry.repeat(41,1),cv2.INTER_CUBIC);Lt=cv2.GaussianBlur(S,(0,0),sigmaX=.01,sigmaY=70);T=S/np.maximum(Lt,5);k=220;w=np.linspace(0,1,k)[:,None,None];T2=T[:len(T)-k].copy();T2[:k]=T[len(T)-k:]*(1-w)+T[:k]*w;PR=len(T2);tone=Lt.mean(0,keepdims=True)
def frame(t):
    z=1.245+.030*t;B=cv2.warpAffine(P,np.float32([[z,0,.5*W*(1-z)],[0,z,0]]),(W,H),flags=cv2.INTER_LINEAR);u=(xx-cx)/hw;q=((yy-150*t)%PR).astype('f4');i=((u+1.12)/2.24*40).astype('f4');o=cv2.remap(np.concatenate([T2,T2[:4]]).astype('f4'),i,q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*cv2.remap(np.repeat(tone,4,0).astype('f4'),i,np.ones_like(i),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=np.clip((1-abs(u))*hw/1.3+.5,0,1)[...,None];return np.clip(B*(1-a)+o*a,0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(500,889),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','hang.mp4'],stdin=subprocess.PIPE)
    for i in range(82):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

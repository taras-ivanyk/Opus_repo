"""d12b: soft rock creeps into the borehole from all sides, unevenly and in surges, until almost nothing is left.  bulge.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
im=cv2.imread('d12b.png').astype('f4');h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype('f4');CX,CY,R=.515*w,.465*h,.222*w;FAR=2.75
rg=np.random.default_rng(8);n=720
def loop(k,seed):
    r=np.random.default_rng(seed);a=np.linspace(0,2*np.pi,n,endpoint=False);return sum(r.normal(0,1)/(1+.35*i)*np.sin(i*a+r.uniform(0,6.3)) for i in range(2,k))
L1,L2=loop(8,3),loop(13,5);L1/=abs(L1).max();L2/=abs(L2).max();an=np.arctan2((yy-CY)*.94,xx-CX);ia=((an%(2*np.pi))/(2*np.pi)*n).astype(int)%n;d=np.hypot(xx-CX,(yy-CY)*.94)/R;lt=np.cos(an+2.2)
S=1080/w*1.02;W,H=1080,1920;T=np.float32([[S,0,(W-w*S)/2],[0,S,(H-h*S)/2]]);ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def frame(t):
    K=.34*ez((t-.15)/.75)+.28*ez((t-.95)/.6)+.27*ez((t-1.6)/.75);amp=np.clip(1+.24*L1*(1-K*.55)+.10*L2*min(1,t/1.2),.6,1.35);r1=np.clip(1-K*amp,.07,1);r1=np.convolve(np.r_[r1[-9:],r1,r1[:9]],np.ones(19)/19,'valid').astype('f4')[ia]
    le=FAR-r1;j=np.clip((d-r1)/le,0,1);avg=(FAR-1)/le;b=np.minimum(1,avg*.8);s=1+le*(b*j+(3*avg-2*b-1)*j**2+(b+1-2*avg)*j**3);q=np.where(d<r1,1/r1,np.where(d<FAR,s/np.maximum(d,1e-3),1)).astype('f4')
    o=cv2.remap(im,CX+(xx-CX)*q,CY+(yy-CY)*q,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    e=(d-r1);lip=np.exp(-((e-.10)/.13)**2)*(e>-.02);roll=np.exp(-((e-.42)/.22)**2)*(e>0);o=o*(1+K*(.34*lt*lip-.16*lt*roll))[...,None]+(K*13*np.clip(lt,0,1)*lip)[...,None]                 # the lip that bulges out catches the light
    o=o*(1-.55*K*np.exp(-(np.clip(-e,0,None)/.05)**2)*(e<=0))[...,None]
    return np.clip(cv2.warpAffine(o,T,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','bulge.mp4'],stdin=subprocess.PIPE)
    for i in range(84):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

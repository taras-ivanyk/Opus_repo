"""Space pictures for 05 and 09 made from real NASA photos."""
import cv2,numpy as np,subprocess
def stars(w,h,n,seed):
    r=np.random.default_rng(seed);o=np.zeros((h,w,3),'f4')
    for _ in range(n):
        x,y,b,s=r.integers(0,w),r.integers(0,h),r.uniform(30,190)*r.random(),r.uniform(.5,1.3);cv2.circle(o,(int(x*16),int(y*16)),int(s*16),(b,b,b*.95),-1,cv2.LINE_AA,4)
    return cv2.GaussianBlur(o,(0,0),.7)
def disc(im,r,cx,cy,d,out):               # place a planet disc (radius r at cx,cy of im) with diameter d
    k=d/(2*r);s=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=s.shape[:2];yy,xx=np.mgrid[:h,:w].astype('f4');a=np.clip((d/2-np.hypot(xx-cx*k,yy-cy*k))/1.5+.2,0,1)[...,None]
    return s.astype('f4'),a,int(round(out[0]-cx*k)),int(round(out[1]-cy*k))
def put(c,s,a,x,y):
    h,w=s.shape[:2];X0,Y0,X1,Y1=max(0,x),max(0,y),min(c.shape[1],x+w),min(c.shape[0],y+h);q=a[Y0-y:Y1-y,X0-x:X1-x];c[Y0:Y1,X0:X1]=c[Y0:Y1,X0:X1]*(1-q)+s[Y0-y:Y1-y,X0-x:X1-x]*q
M=cv2.imread('09/PIA00407_orig.jpg');n=M.shape[0];c=stars(1620,2880,420,2);put(c,*disc(M,n/2-6,n/2,n/2,1500,(810,1330)));sh=np.clip(1.12-(np.mgrid[:2880,:1620][1]-330)/1700.,.35,1.06)[...,None];cv2.imwrite('09/mars.jpg',np.clip(c*sh,0,255).astype('u1'),[1,94])
G=cv2.imread('05/GSFC_20171208_Archive_e002012_orig.jpg');G[:60,:900]=0;g=cv2.cvtColor(G,cv2.COLOR_BGR2GRAY);ys,xs=np.where(cv2.medianBlur(g,9)>14);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;r=(xs.max()-xs.min())/2;G=cv2.rotate(G,cv2.ROTATE_90_CLOCKWISE);cx,cy=G.shape[1]-1-cy,cx;print('earth',cx,cy,r)     # turned, so that the cable leaves from the equator
W,H=1080,1920;D=430;CX,CY=540,1700;top=CY-D/2;end=top-D*35786/12742;print('cable from',top,'to',end)
E,A,ex,ey=disc(G,r-3,cx,cy,D,(CX,CY));bg=stars(W,H,260,5);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','05/scale.mp4'],stdin=subprocess.PIPE)
for i in range(62):
    t=i/24;f=bg.copy();put(f,E*1.12,A,ex,ey);q=min(1,t/1.15);q=q*q*(3-2*q);y=top+4+(end-top)*q;l=np.zeros((H,W),'f4');cv2.line(l,(int(CX*16),int((top+5)*16)),(int(CX*16),int(y*16)),1.,3,cv2.LINE_AA,4);gl=cv2.GaussianBlur(l,(0,0),7);f+=l[...,None]*np.array([235,240,245])+gl[...,None]*np.array([120,130,120])
    if q>=1:
        g=np.zeros((H,W),'f4');cv2.circle(g,(CX,int(y)),9,1.,-1,cv2.LINE_AA);f+=(g+1.6*cv2.GaussianBlur(g,(0,0),16))[...,None]*np.array([255,240,215])
    f=np.clip(f,0,255).astype('u1');p.stdin.write(f.tobytes())
p.stdin.close();p.wait();cv2.imwrite('n.jpg',np.hstack([cv2.resize(f,(450,800)),cv2.resize(cv2.imread('09/mars.jpg'),(450,800))]),[1,88])

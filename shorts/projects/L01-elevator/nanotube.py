"""A carbon nanotube, every atom in its true place (zigzag tube 20,0; 0.142 nm between neighbours), drawn like a picture from a microscope.  nanotube.py SCENE SECONDS [preview seconds ...]
tube: the perfect tube turns slowly; flaw: the camera closes in on one atom that sits in the wrong place"""
import sys,cv2,numpy as np,subprocess
W,H=1920,1080;SC,LEN=sys.argv[1],float(sys.argv[2]);N=20;C=N*2.46;R=C/2/np.pi;ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
A=np.array([(c*2.46+u,k*4.26+v) for k in range(-15,16) for c in range(N) for u,v in((0,0),(1.23,.71),(1.23,2.13),(0,2.84))]);d=A[:,None]-A[None];d[...,0]-=C*np.round(d[...,0]/C);B=np.argwhere(np.triu(np.hypot(d[...,0],d[...,1])<1.6,1))
f0=int(np.argmin(np.hypot((A[:,0]-0+C/2)%C-C/2,A[:,1])));out=np.zeros(len(A))
if SC=='flaw':A=A.copy();A[f0]+=[.68,-.39];out[f0]=.75
rn=np.random.default_rng(3)
def frame(t):
    u=t/LEN;a=A[:,0]/R+(.35*u*2-.35 if SC=='flaw' else .9*u);r=R+out;y=r*np.sin(a);z=r*np.cos(a);x=A[:,1];q=.16
    x,z=x*np.cos(q)+z*np.sin(q),-x*np.sin(q)+z*np.cos(q);k=(27+21*ez(u*1.15) if SC=='flaw' else 27+4*u);p=60/(60-z);X=W/2+(x-(x[f0]*ez(u*1.6) if SC=='flaw' else 0))*k*p;Y=600+(y-(y[f0]*.75*ez(u*1.6) if SC=='flaw' else 0))*k*p;s=np.clip((z+R)/(2*R),0,1);f=np.zeros((H,W,3),'f4');far=np.zeros((H,W),'f4');near=np.zeros((H,W),'f4')
    P=lambda i:(int(X[i]*16),int(Y[i]*16))
    for i,j in B:
        m=(s[i]+s[j])/2
        if abs(X[i]-W/2)<1500:cv2.line(near if m>.5 else far,P(i),P(j),float(.10+.42*m),max(1,int(k*(.10+.10*m))),cv2.LINE_AA,4)
    for i in np.argsort(z):
        if abs(X[i]-W/2)<1100:cv2.circle(near if s[i]>.5 else far,P(i),int(k*(.20+.17*s[i])*16),float(.18+.82*s[i]**1.3),-1,cv2.LINE_AA,4)
    far=cv2.GaussianBlur(far,(0,0),4.5)*.45;f=(far[...,None]*(1-near[...,None])+cv2.GaussianBlur(near,(0,0),1.1)[...,None]+cv2.GaussianBlur(near,(0,0),16)[...,None]*.35)*np.array([238,226,205],'f4')*.9+np.array([26,18,12],'f4')
    if SC=='flaw':
        l=np.zeros((H,W),'f4');cv2.circle(l,P(f0),int(k*.46*16),1.,-1,cv2.LINE_AA,4);l=cv2.GaussianBlur(l,(0,0),1.1)[...,None];f=f*(1-l)+l*np.array([64,86,255],'f4')+cv2.GaussianBlur(l,(0,0),26)[...,None]*np.array([50,60,255],'f4')*1.1
    yy,xx=np.mgrid[0:H,0:W];f*=(1-.45*(((xx-W/2)/W)**2*2+((yy-H/2)/H)**2))[...,None];return np.clip(f+rn.normal(0,3.2,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None],0,255).astype('u1')
T=sys.argv[3:]
if T:cv2.imwrite(f't_{SC}.jpg',np.hstack([cv2.resize(frame(float(t)),(640,360),interpolation=cv2.INTER_AREA) for t in T]))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p',f'd_{SC}.mp4'],stdin=subprocess.PIPE)
    for i in range(int(LEN*24)+6):p.stdin.write(frame(i/24).tobytes())
    p.stdin.close();p.wait()

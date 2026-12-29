"""r11b: one thin black thread is laid out next to the arm, just as long as the arm.  arm.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920;im=cv2.imread('r11b.png');s=max(W/im.shape[1],H/im.shape[0]);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);x=(im.shape[1]-W)//2;im=im[:H,x:x+W].astype('f4')
# the mark in the crease of the elbow is retouched
mk=np.zeros((H,W),'u1');cv2.ellipse(mk,(int(.243*W),int(.818*H)),(52,30),20,0,360,255,-1);sm_=cv2.inpaint(np.clip(cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),0,255).astype('u1'),cv2.resize(mk,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST),9,cv2.INPAINT_TELEA);sm_=cv2.GaussianBlur(cv2.resize(sm_,(W,H),interpolation=cv2.INTER_CUBIC).astype('f4'),(0,0),4);gr=np.random.default_rng(1).normal(0,2.1,(H,W,1)).astype('f4');k_=cv2.GaussianBlur(mk.astype('f4')/255,(0,0),11)[...,None];im=im*(1-k_)+(sm_+gr)*k_
P=np.array([(.955,.302),(.968,.372),(.905,.452),(.815,.525),(.735,.605),(.655,.690),(.560,.775),(.478,.862),(.418,.935)])*(W,H);t_=np.linspace(0,1,len(P));u=np.linspace(0,1,700)
def cr(v):                                                  # smooth line through the points
    a=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for q in v*(len(P)-1):
        i=min(int(q),len(P)-2);f=q-i;p0,p1,p2,p3=a[i],a[i+1],a[i+2],a[i+3];o.append(.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3))
    return np.array(o)
C=cr(u);C[:,0]+=3.5*np.sin(u*31)+2*np.sin(u*73+1)
def frame(t):
    e=np.clip((t-.05)/1.35,0,1);e=e*e*(3-2*e);k=max(2,int(e*700));pts=(C[:k]*16).round().astype('i4');L=np.zeros((H,W),'f4');cv2.polylines(L,[pts],False,1.,7,cv2.LINE_AA,4);sh=np.zeros((H,W),'f4');cv2.polylines(sh,[pts+np.array([5*16,7*16])],False,1.,7,cv2.LINE_AA,4);sh=cv2.GaussianBlur(sh,(0,0),3.2)[...,None]
    hi=np.zeros((H,W),'f4');cv2.polylines(hi,[pts-np.array([22,26])],False,1.,2,cv2.LINE_AA,4);o=im*(1-.62*np.clip(sh*1.25,0,1));L=cv2.GaussianBlur(L,(0,0),.6)[...,None];o=o*(1-L)+np.array([14,13,15],'f4')*L+cv2.GaussianBlur(hi,(0,0),.7)[...,None]*150*L;return np.clip(o,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','arm.mp4'],stdin=subprocess.PIPE)
    for i in range(86):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

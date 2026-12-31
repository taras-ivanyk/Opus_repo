"""ph/dropped.png: the cup lets go, falls away and gets lost in the clouds -> d_cup.mp4"""
import cv2,numpy as np,subprocess
a=cv2.imread('ph/dropped.png').astype('f4');H,W=a.shape[:2];x0,x1,y0,y1=1040,1580,470,1080
L,R=cv2.GaussianBlur(a[:,x0-60:x0-10].mean(1,keepdims=True),(1,31),0),cv2.GaussianBlur(a[:,x1+10:x1+60].mean(1,keepdims=True),(1,31),0)
k=np.linspace(0,1,x1-x0,dtype='f4')[None,:,None];bg=(L*(1-k)+R*k)[y0:y1];rn=np.random.default_rng(1);c=a[y0:y1,x0:x1];d=np.abs(c-bg).max(2)
m=(d>16).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)));n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(s[1:,4])).astype('u1')
inv=1-m;n,l,s,_=cv2.connectedComponentsWithStats(inv)                                    # small holes inside the cup are cup, the hole of the handle stays open
for i in range(1,n):
    v=c[l==i].mean(0)
    if s[i,4]<2500 or v[2]>v[0]-12:m[l==i]=1
al=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5))).astype('f4'),(0,0),1.6);clean=a.copy();clean[y0:y1,x0:x1]=bg+rn.normal(0,1.2,bg.shape)
w=cv2.GaussianBlur(cv2.dilate(m,np.ones((25,25))).astype('f4'),(0,0),8)[...,None];clean[y0:y1,x0:x1]=c*(1-w)+clean[y0:y1,x0:x1]*w;print(int(m.sum()))
cv2.imwrite('/tmp/claude-0/s/550954152888/scratchpad/clean.jpg',cv2.resize(clean,(960,549)))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','d_cup.mp4'],stdin=subprocess.PIPE)
cx,cy=(x1-x0)/2,(y1-y0)/2;S=1920/W
def draw(t):
    z=1.02+.02*t;B=np.float32([[S*z,0,960-W/2*S*z],[0,S*z,540-H/2*S*z]]);f=cv2.warpAffine(clean,B,(1920,1080),flags=cv2.INTER_AREA)
    q=max(0,t-.35)*.8;s=S*1.15/(1+.55*q*q);X,Y=940+16*q,400+40*min(t,.25)+290*q*q;an=np.deg2rad(-75*q-3*t);M=np.float32([[s*np.cos(an),-s*np.sin(an),0],[s*np.sin(an),s*np.cos(an),0]]);M[:,2]=[X-M[0,0]*cx-M[0,1]*cy,Y-M[1,0]*cx-M[1,1]*cy]
    fade=np.clip((985-Y)/170,0,1);cu=cv2.warpAffine(c,M,(1920,1080),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);aa=cv2.warpAffine(al,M,(1920,1080),flags=cv2.INTER_AREA);v=580*q/24
    if v>3:
        kk=np.zeros((int(v)|1,1),'f4');kk[:]=1/len(kk);cu=cv2.filter2D(cu,-1,kk);aa=cv2.filter2D(aa,-1,kk)
    aa=(aa*fade)[...,None];return np.clip(f*(1-aa)+cu*aa,0,255).astype('u1')
for i in range(int(4*24)):p.stdin.write(draw(i/24).tobytes())
p.stdin.close();p.wait();cv2.imwrite('/tmp/claude-0/s/550954152888/scratchpad/cupseq.jpg',np.hstack([cv2.resize(draw(t),(480,270)) for t in(0,.7,1.2,1.6)]))

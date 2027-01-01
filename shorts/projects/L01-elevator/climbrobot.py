"""ph/robotclimb.png: the robot, turned over so that its cells look down, rides up its cable; the beam from below is drawn -> d_robot.mp4"""
import cv2,numpy as np,subprocess
a=cv2.imread('ph/robotclimb.png').astype('f4');H,W=a.shape[:2];x0,x1,y0,y1=1160,1540,480,780
cl=a.copy();k=np.linspace(0,1,x1-x0,dtype='f4')[None,:,None];L,R=a[y0:y1,x0-40:x0].mean(1,keepdims=True),a[y0:y1,x1:x1+40].mean(1,keepdims=True);bg=L*(1-k)+R*k
c0=1330;c1=1376;s=np.linspace(0,1,y1-y0,dtype='f4')[:,None,None];up=a[y0-40:y0,c0:c1].mean(0,keepdims=True)-a[y0-40:y0,c0-30:c0-10].mean((0,1));dn=a[y1:y1+40,c0:c1].mean(0,keepdims=True)-a[y1:y1+40,c0-30:c0-10].mean((0,1));reg=bg.copy();reg[:,c0-x0:c1-x0]+=up*(1-s)+dn*s
m=np.zeros((H,W),'f4');m[y0+12:y1-12,x0+12:x1-12]=1;m=cv2.GaussianBlur(m,(0,0),5)[...,None];full=a.copy();full[y0:y1,x0:x1]=reg;cl=a*(1-m)+full*m
d=np.abs(a[y0:y1,x0:x1]-bg).max(2);r=(d>20).astype('u1');r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((9,9)));r[:24]=0;r[-24:]=0;n,l,st,_=cv2.connectedComponentsWithStats(r);r=(l==1+np.argmax(st[1:,4])).astype('u1')
n,l,st,_=cv2.connectedComponentsWithStats(1-r)
for i in range(1,n):
    if st[i,4]<4000:r[l==i]=1
al=cv2.GaussianBlur(cv2.erode(r,np.ones((3,3))).astype('f4'),(0,0),1.2)[::-1];c=a[y0:y1,x0:x1][::-1]          # turned over: the cells of the real machine looked down at the laser
yy,xx=np.mgrid[0:1080,0:1920].astype('f4')
def fr(t):
    u=t/4;z=1.08-.03*u;S=1920/W*z;B=np.float32([[S,0,960-1352*S],[0,S,540-790*S]]);f=cv2.warpAffine(cl,B,(1920,1080),flags=cv2.INTER_AREA);v=np.clip((t-.15)/3.6,0,1.1);oy=560-900*(v**1.15)
    M=np.float32([[S,0,B[0,2]+S*x0],[0,S,B[1,2]+S*(y0+oy)]]);cu=cv2.warpAffine(c,M,(1920,1080),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);aa=cv2.warpAffine(al,M,(1920,1080),flags=cv2.INTER_AREA)[...,None];f=f*(1-aa)+cu*aa
    ex,ey,sx,sy=S*(x0+192)+B[0,2],S*(y0+oy+186)+B[1,2],1235.,1100.;dx,dy=ex-sx,ey-sy;L=np.hypot(dx,dy);k=((xx-sx)*dx+(yy-sy)*dy)/L/L;d=np.abs((xx-sx)*dy-(yy-sy)*dx)/L;w=3+19*np.clip(k,0,1)      # the drawn beam (the real one was infrared): thin at the ground, as wide as the cells above
    b=np.clip((w-d)/(1.5+.35*w)+.5,0,1)*(k<1)*(.78-.36*np.clip(k,0,1))*(.94+.06*np.sin(t*31));g=np.exp(-((xx-ex)/44)**2-((yy-ey)/30)**2)*.55;b=np.maximum(b,g)[...,None];h=cv2.GaussianBlur(b,(0,0),12)[...,None];f=f*(1-b)+b*np.array([66,70,255.],'f4')+h*np.array([8,14,70.],'f4');return np.clip(f,0,255).astype('u1')
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','d_robot.mp4'],stdin=subprocess.PIPE)
for i in range(102):p.stdin.write(fr(i/24).tobytes())
p.stdin.close();p.wait();cv2.imwrite('/tmp/claude-0/s/550954152888/scratchpad/r4/rob.jpg',np.vstack([cv2.resize(fr(t),(960,540)) for t in(.3,2,3.3)]))

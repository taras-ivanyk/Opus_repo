"""The Mars camera filmed about 6.7 pictures a second. This fills the time between them without bending anything: the helicopter is cut out of each real picture and moved along its path, the ground comes from pictures without the helicopter."""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('ing.mp4');F=[]
while True:
    ok,f=c.read()
    if not ok:break
    F.append(f.astype('f4'))
fps=30000/1001;plate=np.median(np.stack(F[int(2.75*fps):int(4.9*fps)]),0).astype('f4');print(len(F))
U=[0]                                                     # real pictures (the file repeats each one 4-5 times)
for i in range(1,int(2.6*fps)):
    if np.abs(F[i]-F[U[-1]]).mean()>.42 and i-U[-1]>=3:U.append(i)
T=[u/fps for u in U];print([round(t,2) for t in T])
def cut(f):
    d=cv2.GaussianBlur(np.abs(f-plate).max(2),(0,0),1.2);d[:14]=0;m=(d>11).astype('u1');m[:, :430]=0;m[:, 830:]=0;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),'u1'));N,l,s,cc=cv2.connectedComponentsWithStats(m)
    if N<2:return None
    k=1+int(np.argmax(s[1:,4]));x,y,w,h,a=s[k];b=(l==k).astype('f4');b=cv2.dilate(b,np.ones((9,9),'u1'));return b,cc[k],(x,y,w,h),a
C=[cut(F[u]) for u in U];print([(round(float(q[1][0])),round(float(q[1][1])),q[2],int(q[3])) if q else None for q in C])
K=[k for k,q in enumerate(C) if q and q[3]>5000 and not(k and abs(q[1][1]-C[k-1][1][1])<2)];t=np.array([T[k] for k in K]);px=np.polyfit(t,[C[k][1][0] for k in K],2);py=np.polyfit(t,[C[k][1][1] for k in K],4)
B=[];A=[]
for k in K:
    m=cv2.GaussianBlur(C[k][0],(0,0),2.2)[...,None];big=cv2.GaussianBlur(cv2.dilate(C[k][0],np.ones((15,15),'u1')),(0,0),3)[...,None];B.append(F[U[k]]*(1-big)+plate*big);A.append(np.concatenate([F[U[k]]*m,m],2))
def place(a,k,s):
    dx,dy=np.polyval(px,s)-C[k][1][0],np.polyval(py,s)-C[k][1][1];return cv2.warpAffine(a,np.array([[1,0,dx],[0,1,dy]],'f4'),(1280,720),flags=cv2.INTER_CUBIC)
S0,S1,D=.90,1.92,3.1;n=int(D*24)+1;p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p','ing2.mp4'],stdin=subprocess.PIPE);G=[]
for j in range(n):
    s=S0+(S1-S0)*j/(n-1);i=min(len(K)-2,max(0,int(np.searchsorted(t,s))-1));f=float(np.clip((s-t[i])/(t[i+1]-t[i]),0,1));a=place(A[i],K[i],s)*(1-f)+place(A[i+1],K[i+1],s)*f;o=B[i]*(1-f)+B[i+1]*f;o=o*(1-a[...,3:])+a[...,:3];o=np.clip(o,0,255).astype('u1');p.stdin.write(o.tobytes())
    if j%12==3:G.append(cv2.resize(o[:,430:835],None,fx=.75,fy=.75))
p.stdin.close();p.wait();cv2.imwrite('qa/mars.jpg',np.hstack(G),[1,90]);print(n,len(G),[round(float(np.polyval(py,x))) for x in(S0,1.3,S1)])

"""real ant clip: every frame is moved so that the branch stands still.  writes stab.npy (one 2x3 matrix per frame, frame -> frame REF)"""
import cv2,numpy as np
c=cv2.VideoCapture('ant.mp4');F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
print(len(F),F[0].shape);REF=165;G=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]
def bark(i):                                                 # bright textured branch below the ant
    m=np.zeros(G[i].shape,'u1');hsv=cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV);m[430:,:]=255;m[(G[i]<45)]=0;return cv2.erode(m,np.ones((9,9),'u1'))
def step(a,b):
    p=cv2.goodFeaturesToTrack(G[a],600,.01,9,mask=bark(a));q,s,_=cv2.calcOpticalFlowPyrLK(G[a],G[b],p,None,winSize=(31,31),maxLevel=4);k=s[:,0]==1;M,_=cv2.estimateAffinePartial2D(p[k],q[k],method=cv2.RANSAC,ransacReprojThreshold=2);return np.vstack([M,[0,0,1]])
T=[None]*len(F);T[REF]=np.eye(3)
for i in range(REF+1,len(F)):T[i]=T[i-1]@step(i,i-1)
for i in range(REF-1,-1,-1):T[i]=T[i+1]@step(i,i+1)
np.save('stab.npy',np.array(T));o=[]
for i in range(66,len(F),12):
    w=cv2.warpAffine(F[i],T[i][:2],(1920,1080));w=cv2.resize(w,(480,270),interpolation=cv2.INTER_AREA);cv2.putText(w,f'{i} {i/29.97:.1f}s z{np.hypot(T[i][0,0],T[i][0,1]):.2f}',(6,22),0,.6,(0,255,255),2);o.append(w)
while len(o)%4:o.append(np.zeros_like(o[0]))
cv2.imwrite('t1.jpg',np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]),[1,85])

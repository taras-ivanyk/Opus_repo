"""Paints the round emblem and the letters on the tail of the red helicopter over with the red around them. Both spots are followed from frame 54 backwards and forwards."""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('red.mp4');F=[]
while True:
    ok,f=c.read()
    if not ok:break
    F.append(f)
A,B=20,min(len(F),96);S=54;h,w=F[0].shape[:2]
def follow(x,y,hw,hh):
    P={S:(x,y)}
    for step in(1,-1):
        cx,cy=x,y;T=F[S][cy-hh:cy+hh,cx-hw:cx+hw];i=S+step
        while A<=i<B:
            m=16;y0,x0=max(0,cy-hh-m),max(0,cx-hw-m);r=cv2.matchTemplate(F[i][y0:cy+hh+m,x0:cx+hw+m],T,cv2.TM_CCOEFF_NORMED);_,v,_,q=cv2.minMaxLoc(r);cx,cy=x0+q[0]+hw,y0+q[1]+hh;P[i]=(cx,cy);T=F[i][cy-hh:cy+hh,cx-hw:cx+hw];i+=step
    return P
D=follow(495,852,40,40);L=follow(576,1020,26,48);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30000/1001','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p','red2.mp4'],stdin=subprocess.PIPE);keep=[]
for i in range(A,B):
    f=F[i].copy();(x,y),(u,v)=D[i],L[i];r=26*(1+.0035*(i-S))+6;m=np.zeros((h,w),'u1');cv2.circle(m,(x,y),int(round(r)),255,-1)
    b=f[v-46:v+46,u-22:u+22].astype('i4');lum=b.max(2);mask=((b[...,1]>70)&(b[...,2]-b[...,0]>-14)).astype('u1')*255;m[v-46:v+46,u-22:u+22]|=cv2.dilate(mask,np.ones((3,3),'u1'))
    x0,x1,y0,y1=max(0,min(x,u)-90),min(w,max(x,u)+90),max(0,y-80),min(h,v+80);sub=f[y0:y1,x0:x1];mm=m[y0:y1,x0:x1];o=cv2.inpaint(sub,mm,6,cv2.INPAINT_TELEA);a=cv2.GaussianBlur(cv2.dilate(mm,np.ones((3,3),'u1')),(0,0),1.5).astype('f4')[...,None]/255;o=cv2.GaussianBlur(o,(0,0),2).astype('f4')+np.random.default_rng(i).normal(0,2.2,o.shape[:2]+(1,));f[y0:y1,x0:x1]=np.clip(sub*(1-a)+o*a,0,255).astype('u1');p.stdin.write(f.tobytes())
    if i in(24,42,60,78,92):keep.append(cv2.resize(f[max(0,y-220):max(0,y-220)+600,max(0,x-190):max(0,x-190)+400],(400,600)))
p.stdin.close();p.wait();print(B-A,'frames from',round(A/29.97,2),'s');cv2.imwrite('qa/rr.jpg',np.hstack(keep),[1,92])

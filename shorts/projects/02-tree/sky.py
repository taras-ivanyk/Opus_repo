"""AI footage draws small scribbles into a clean sky. Everything in the sky that is not connected to the tree is painted over with the sky around it."""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('B.mp4');fps=c.get(5);n0,n1=round(6.54*fps),round(9.62*fps);c.set(1,n0);w,h=int(c.get(3)),int(c.get(4))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p','B9.mp4'],stdin=subprocess.PIPE);tot=0;keep=[]
for n in range(n0,n1):
    ok,f=c.read()
    if not ok:break
    L,R=np.median(f[:,:int(w*.30)],1),np.median(f[:,int(w*.70):],1);x=np.clip((np.arange(w)/w-.15)/.70,0,1)[None,:,None];bg=cv2.GaussianBlur((L[:,None]*(1-x)+R[:,None]*x).astype('f4'),(0,0),3)
    d=np.abs(f.astype('f4')-bg).max(2);m=(d>9).astype('u1');top=int(h*.478);m[top:]=1;k=cv2.dilate(m,np.ones((5,5),'u1'));N,lab,st,_=cv2.connectedComponentsWithStats(k,connectivity=8)
    big=np.argsort(-st[1:,4])[:1]+1;bad=((k>0)&~np.isin(lab,big)).astype('u1')*255;bad[top-6:]=0;tot+=int((bad>0).sum())
    a=cv2.GaussianBlur(cv2.dilate(bad,np.ones((9,9),'u1')),(0,0),2).astype('f4')[...,None]/255;loc=cv2.inpaint(cv2.resize(f,(w//2,h//2),interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize(bad,(w//2,h//2),interpolation=cv2.INTER_NEAREST),np.ones((7,7),'u1')),5,cv2.INPAINT_TELEA);loc=cv2.resize(cv2.GaussianBlur(loc,(0,0),2),(w,h),interpolation=cv2.INTER_CUBIC).astype('f4')
    o=f*(1-a)+loc*a;o=np.clip(o,0,255).astype('u1');p.stdin.write(o.tobytes())
    if n in(n0+4,n0+20,n0+40,n0+60):keep.append(np.hstack([f[:int(h*.55)],o[:int(h*.55)]]))
p.stdin.close();p.wait();print(n1-n0,'frames, painted px per frame',tot//(n1-n0));cv2.imwrite('qa/sky.jpg',cv2.resize(np.hstack(keep),None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA))

"""the label of the water bottle in the real clip is made plain (no brand in the picture)"""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('ride1.mp4');W,H=int(c.get(3)),int(c.get(4));p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','ride2.mp4'],stdin=subprocess.PIPE);n=0
x0,x1,y0,y1=int(.20*W),int(.38*W),int(.38*H),int(.60*H);o_=None
while 1:
    ok,f=c.read()
    if not ok:break
    r=f[y0:y1,x0:x1];h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV);m=(((h[...,0]>92)&(h[...,0]<130)&(h[...,1]>38)&(h[...,2]>90))|((h[...,1]>45)&((h[...,0]>150)|(h[...,0]<4))&(h[...,2]>150))).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),'u1'));k,l,s,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((31,31),'u1')));b=(l==1+int(np.argmax(s[1:,4]))) if k>1 else m*0>0;b=cv2.GaussianBlur(cv2.dilate(b.astype('u1'),np.ones((25,25),'u1')).astype('f4'),(0,0),9)
    if o_ is not None:b=np.maximum(b*.6+o_*.4,0)
    o_=b;q=cv2.GaussianBlur(r,(0,0),26).astype('f4');g=q.mean(2,keepdims=True);q=g*.86+q*.14+cv2.subtract(r.astype('f4'),cv2.GaussianBlur(r,(0,0),5).astype('f4'))*.25;r=r*(1-b[...,None])+q*b[...,None];f[y0:y1,x0:x1]=np.clip(r,0,255).astype('u1');p.stdin.write(f.tobytes())
    if n in(20,45,66):cv2.imwrite(f'r{n}.jpg',cv2.resize(f[:, :int(.42*W)],None,fx=.33,fy=.33,interpolation=cv2.INTER_AREA))
    n+=1
p.stdin.close();p.wait();cv2.imwrite('t2.jpg',np.hstack([cv2.imread(f'r{n}.jpg') for n in(20,45,66)]),[1,86]);print(n)

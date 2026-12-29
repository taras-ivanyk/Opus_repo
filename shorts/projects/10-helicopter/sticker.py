# hide the small date sticker on the pilot's helmet, following it from frame to frame
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('cockpit.mp4');fps=c.get(5);p=None;pos=None
while True:
    ok,f=c.read()
    if not ok:break
    h,w=f.shape[:2];s=w/1920;g=cv2.cvtColor(cv2.resize(f,(1920,1080),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
    if p is None:
        x0,y0,x1,y1=1062,585,1140,715;T=g[y0:y1,x0:x1].copy();pos=(x0,y0);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24000/1001','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','cockpit2.mp4'],stdin=subprocess.PIPE);first=pos
    X,Y=pos;R=26;a=g[max(0,Y-R):Y+T.shape[0]+R,max(0,X-R):X+T.shape[1]+R];r=cv2.matchTemplate(a,T,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(r);pos=(max(0,X-R)+l[0],max(0,Y-R)+l[1]);T=g[pos[1]:pos[1]+T.shape[0],pos[0]:pos[0]+T.shape[1]].copy() if v>.9 else T
    dx,dy=pos[0]-first[0],pos[1]-first[1];q=np.array([[1090,596],[1121,600],[1106,706],[1076,700]],'f4')+[dx,dy];m=np.zeros((h,w),'f4');cv2.fillConvexPoly(m,(q*s).astype('i4'),1.,cv2.LINE_AA)
    x0,y0,x1,y1=[int(k) for k in ((1062+dx)*s,(582+dy)*s,(1138+dx)*s,(720+dy)*s)];sub=f[y0:y1,x0:x1].astype('f4');mm=cv2.GaussianBlur(cv2.dilate(m[y0:y1,x0:x1],np.ones((9,9))),(0,0),4)[...,None]
    d=np.minimum(cv2.GaussianBlur(sub,(0,0),9)*.30,np.array([42,42,42],'f4'))+np.random.default_rng(1).normal(0,2,sub.shape[:2]+(1,));f[y0:y1,x0:x1]=np.clip(sub*(1-mm)+d*mm,0,255).astype('u1');p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print('track moved',dx,dy,'last match',round(v,3))
c=cv2.VideoCapture('field.mp4');prev=None;i=0
while True:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(160,90)).astype('f4')
    if prev is not None and abs(g-prev).mean()>18:print('field cut at',i,i/23.976)
    prev=g;i+=1

"""burj2.mp4: real clip of the Burj Khalifa from below (Pexels 7169069, 0-4 s); the sign on a building at the left edge is followed and softened."""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('burj.mp4');L=[]
while len(L)<62:
    ok,f=c.read()
    if not ok:break
    L.append(f)
x0,y0,x1,y1=120,3255,330,3470;T=cv2.cvtColor(L[30][y0:y1,x0:x1],cv2.COLOR_BGR2GRAY)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','2160x3840','-r','25','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p','burj2.mp4'],stdin=subprocess.PIPE);o=[]
for f in L:
    X0,Y0=max(0,x0-90),y0-90;R=cv2.cvtColor(f[Y0:min(3840,y1+90),X0:x1+90],cv2.COLOR_BGR2GRAY);_,s,_,q=cv2.minMaxLoc(cv2.matchTemplate(R,T,cv2.TM_CCOEFF_NORMED));dx,dy=X0+q[0]-x0,Y0+q[1]-y0
    a,b,u,v=172+dx,3278+dy,288+dx,3352+dy;a=max(0,a);r=f[b-30:v+30,max(0,a-30):u+30].astype('f4');w=np.zeros(r.shape[:2],'f4');w[30:-30,(a-max(0,a-30)):-30]=1;w=cv2.GaussianBlur(w,(0,0),7)[...,None];f[b-30:v+30,max(0,a-30):u+30]=(r*(1-w)+cv2.GaussianBlur(r,(0,0),15)*w).astype('u1');p.stdin.write(f.tobytes());o.append((dx,dy,round(s,2)))
p.stdin.close();p.wait();print(o[::10])

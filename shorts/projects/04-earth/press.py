"""d14b: two diamonds close, touch and the spot between them starts to glow (this is how such pressures are really made in a laboratory).  press.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920;im=cv2.imread('d14b.png');s=W/im.shape[1]*.80;im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC).astype('f4');h,w=im.shape[:2];C=np.zeros((H,W,3),'f4');x0,y0=(W-w)//2,int(.235*H);hh=min(h,H-y0);C[y0:y0+hh,x0:x0+w]=im[:hh]
bl=C[y0+8:y0+60,x0+8:x0+60].mean((0,1));C=np.clip(C-bl,0,255);tipx,tipy=x0+.507*w,y0+.507*h;yy,xx=np.mgrid[0:H,0:W].astype('f4');r=np.hypot(xx-tipx,yy-tipy)
halo=np.exp(-(r/(.20*w))**1.2);cold=1-.86*np.exp(-(r/(.17*w))**2);edge=np.clip(np.minimum(np.minimum(xx-x0,x0+w-xx),yy-y0)/60,0,1);C*=(edge*np.clip((.76*abs(yy-tipy)+9-abs(xx-tipx))/7+.5,0,1))[...,None]                # only the stones, not the old light around them
top=C*np.clip((tipy-yy)/3+.5,0,1)[...,None];bot=C*np.clip((yy-tipy)/3+.5,0,1)[...,None]
def frame(t):
    J=.32;q=np.clip(t/J,0,1);gap=78*(1-q*q)+(5*np.exp(-(t-J)/.10)*np.sin((t-J)*60) if t>J else 0)-min(7,max(0,t-J)*4);g=0 if t<J else min(1,(t-J)/.55)**.8;fl=1+.07*np.sin(t*31)+.05*np.sin(t*47)
    sh=lambda a,d:cv2.warpAffine(a,np.float32([[1,0,0],[0,1,d]]),(W,H));o=sh(top,-gap)+sh(bot,gap);o=o*(cold[...,None]*(1-g)+g);k=1+.35*min(1,max(0,t-J)/1.6);gl=np.exp(-(r/(34*k))**1.6)[...,None]*np.array([200,235,255],'f4')*1.2+np.exp(-(r/(150*k))**1.05)[...,None]*np.array([22,92,225],'f4')*.95
    a=np.arctan2(yy-tipy,xx-tipx);ray=(np.clip(np.cos(a*7+.6),0,1)**26+.7*np.clip(np.cos(a*5-1.1),0,1)**34)*np.exp(-r/(170*k));o=o+(gl+ray[...,None]*np.array([90,150,235],'f4'))*g*fl;z=1+.05*t;return np.clip(cv2.warpAffine(o,np.float32([[z,0,tipx*(1-z)],[0,z,tipy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)+5,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','press.mp4'],stdin=subprocess.PIPE)
    for i in range(70):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

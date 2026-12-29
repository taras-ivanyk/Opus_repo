"""The cable to scale: it grows out of the equator of a real photo of the Earth while the camera pulls back.  scale.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920;G=cv2.imread('GSFC_20171208_Archive_e002012_orig.jpg');G[:60,:900]=0;g=cv2.cvtColor(G,6);ys,xs=np.where(cv2.medianBlur(g,9)>14);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;r=(xs.max()-xs.min())/2-3;G=cv2.rotate(G,cv2.ROTATE_90_CLOCKWISE);cx,cy=G.shape[1]-1-cy,cx
G=np.clip(G.astype('f4')*1.12,0,255);yy,xx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);S0=[(rn.integers(-400,W+400),rn.integers(-700,H+400),rn.uniform(90,255)*rn.random()**1.5,rn.uniform(.6,1.4)) for _ in range(420)]
D0,LEN=430.,35786/12742
ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def frame(t):
    q=ez((t-.15)/3.0);z=2.35*(1-q)+1.0*q;D=D0*z;CY=1700+(1-q)*150;top=CY-D/2;k=D/(2*r);A=np.float32([[k,0,540-cx*k],[0,k,CY-cy*k]]);src=G if k>.5 else G
    e=cv2.warpAffine(cv2.GaussianBlur(src,(0,0),max(.01,.45/k)) if k<.9 else src,A,(W,H),flags=cv2.INTER_LINEAR);a=np.clip((D/2-np.hypot(xx-540,yy-CY))/1.5+.5,0,1)[...,None]
    f=np.zeros((H,W,3),'f4')
    for x,y,b,s in S0:cv2.circle(f,(int((540+(x-540)*(1+.10*(z-1)))*16),int((900+(y-900)*(1+.10*(z-1)))*16)),int(s*16),(b,b,b*.95),-1,cv2.LINE_AA,4)
    f=cv2.GaussianBlur(f,(0,0),.7)*(1-a)+e*a;gl=np.exp(-np.clip(np.hypot(xx-540,yy-CY)-D/2,0,None)/(13*z))[...,None]*(1-a);f+=gl*np.array([90,56,22],'f4')
    y=top+3-(LEN*D)*np.clip((t-.45)/2.75,0,1)**1.25;l=np.zeros((H,W),'f4')
    if y<top:cv2.line(l,(540*16,int((top+4)*16)),(540*16,int(max(-50,y)*16)),1.,4,cv2.LINE_AA,4)
    f+=l[...,None]*235+cv2.GaussianBlur(l,(0,0),8)[...,None]*np.array([150,120,80],'f4')*1.4
    if y>-40 and y<top:d=np.exp(-((xx-540)**2+(yy-y)**2)/90.);f+=(d*255)[...,None]
    return np.clip(f,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(360,640),interpolation=cv2.INTER_AREA) for t in A]))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','scale.mp4'],stdin=subprocess.PIPE)
    for i in range(140):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

"""The Sun and the full Moon look equally big in the sky. Here the glare of the Sun goes out and the same disc turns out to be the Moon.  dim.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920;M=cv2.imread('moon4k.png').astype('f4');g=cv2.GaussianBlur(M.max(2),(0,0),3)>40;ys,xs=np.where(g);X,Y,R=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2-7;yy,xx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5)
st=np.zeros((H,W),'f4')
for _ in range(420):st[rn.integers(0,H),rn.integers(0,W)]=rn.random()**3*820
st=cv2.GaussianBlur(st,(0,0),.85)[...,None];CX,CY=540.,985.;ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def frame(t):
    RM=250*(1+.055*t);k=R/RM;A=np.float32([[1/k,0,CX-X/k],[0,1/k,CY-Y/k]]);m=cv2.warpAffine(cv2.GaussianBlur(M,(0,0),.42*k),A,(W,H),flags=cv2.INTER_LINEAR);d=np.hypot(xx-CX,yy-CY);a=np.clip((RM-d)/1.3+.5,0,1)[...,None]
    s=1-ez((t-.55)/1.35);e=s**2.2;an=np.arctan2(yy-CY,xx-CX);sky=np.array([24,16,11],'f4')*(1-e)+np.array([235,170,105],'f4')*e*(1.05-.35*(yy/H))[...,None]                      # day turns into night
    hz=np.exp(-np.clip(d-RM,0,None)/(60+230*s))[...,None]*(np.array([44,36,30],'f4')*(1-e)+np.array([200,240,255],'f4')*1.7*e);ray=(np.abs(np.cos(an*6+.5))**40*.8+np.abs(np.cos(an*4-.4))**70)*np.exp(-np.clip(d-RM*.8,0,None)/(330*s+1))*e
    o=sky+st*(1-e)*(1-a)+hz+ray[...,None]*np.array([190,235,255],'f4')*.9;disc=m*(.10+.90*np.clip(1-e*1.0,0,1))+np.array([225,248,255],'f4')*1.6*e;o=o*(1-a)+disc*a;return np.clip(o+rn.normal(0,1.5,(H,W,1)),0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','dim.mp4'],stdin=subprocess.PIPE)
    for i in range(128):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

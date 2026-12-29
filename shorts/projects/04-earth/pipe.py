"""rig2: the drill pipe goes down into the hole, a joint passes by.  pipe.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920;im=cv2.imread('rig2.png');s=max(W/im.shape[1],H/im.shape[0]);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);x=(im.shape[1]-W)//2;im=im[:H,x:x+W].astype('f4')
bw=im.shape[1];g=cv2.cvtColor(im.astype('u1'),6)
xl=lambda y:(.4335+(y/H)*.0045)*W;xr=lambda y:(.5790-(y/H)*.0095)*W;yb=.6135*H                       # the edges of the pipe, it gets a little narrower downwards
yy,xx=np.mgrid[0:H,0:W].astype('f4');c=(xl(yy)+xr(yy))/2;hw=(xr(yy)-xl(yy))/2;u=(xx-c)/hw
n=int(yb)+20;NX=220;uu=np.linspace(-1.06,1.06,NX)[None].astype('f4');ry=np.arange(n)[:,None].astype('f4');S=cv2.remap(im,((xl(ry)+xr(ry))/2+uu*(xr(ry)-xl(ry))/2).astype('f4'),ry.repeat(NX,1),cv2.INTER_CUBIC)
Lt=cv2.GaussianBlur(S,(0,0),sigmaX=5,sigmaY=95);T=S/np.maximum(Lt,4);k=140;w=np.linspace(0,1,k)[:,None,None];T2=T[:n-k].copy();T2[:k]=T[n-k:]*(1-w)+T[:k]*w;P=len(T2);V=.21*H
rim=(xx-(xl(yy)+xr(yy))/2);yrim=yb-7*np.sqrt(np.clip(1-(rim/hw)**2,0,1))+3
def frame(t):
    yj=-.16*H+V*t*1.55+.0*t;d=(yy-yj)/(.052*H);bump=np.clip(1.25-abs(d),0,.25)/.25;ww=1+.115*bump*bump*(3-2*bump)*1.0
    U=u/ww;q=((yy-V*t*1.55)%P).astype('f4');px=((U+1.06)/2.12*(NX-1)).astype('f4');tx=cv2.remap(np.concatenate([T2,T2[:4]]).astype('f4'),px,q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);li=cv2.remap(Lt.astype('f4'),px,np.clip(yy,0,n-1).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);o=tx*li
    seam=np.exp(-((abs(d)-1.02)/.05)**2)+.7*np.exp(-(d/.035)**2);o=o*(1-.55*seam)[...,None]+(np.exp(-((d+1.10)/.05)**2)*np.clip(1-abs(U+.2)*1.2,0,1)*46)[...,None]
    a=np.clip((ww-abs(u))*hw/1.5+.3,0,1)*np.clip((yrim-yy)/1.5+.5,0,1);a=a[...,None];return np.clip(im*(1-a)+o*a,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','pipe.mp4'],stdin=subprocess.PIPE)
    for i in range(92):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

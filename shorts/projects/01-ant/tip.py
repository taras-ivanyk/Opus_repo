"""a2: the ant on the fingertip breathes, turns its head and feels around with its antennae.  tip.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('a2.png');yy,xx=np.mgrid[0:H,0:W].astype('f4');X,Y=xx/W,yy/H
G=lambda cx,cy,sx,sy:np.exp(-((X-cx)/sx)**2-((Y-cy)/sy)**2)
ant=np.clip(G(.62,.480,.055,.020)+.0,0,1);head=G(.545,.512,.040,.022);tail=G(.385,.533,.055,.026);tail2=G(.36,.505,.05,.02)
def frame(t):
    a=np.sin(t*7.5)*.6+np.sin(t*12.3+1)*.4;b=np.sin(t*3.1);dx=ant*9*a+head*5*b;dy=ant*(-13*np.sin(t*9+.5)-5*b)+head*(4*np.sin(t*4.2))+tail*3.2*np.sin(t*3.6+1)
    o=cv2.remap(im,(xx-dx).astype('f4'),(yy-dy).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);z=1.06+.16*t;CX,CY=.50*W,.52*H;return cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC)
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]+[cv2.resize(frame(.5)[820:1140,250:850],(1200,640))[:711].copy() if 0 else np.vstack([cv2.resize(frame(.35)[840:1120,300:800],(630,353)),cv2.resize(frame(.60)[840:1120,300:800],(630,353)),np.zeros((5,630,3),'u1')])]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','tip.mp4'],stdin=subprocess.PIPE)
    for i in range(48):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

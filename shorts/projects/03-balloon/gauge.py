"""the pointer of the gauge falls while the air is pumped out.  gauge.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
from compose import text_layer,paste,ACC
gy,gx=np.mgrid[0:H,0:W].astype('f4');im=load('g16.png').astype('f4');CX,CY=538.8,841.;S=4
def needle(ang):                                              # thin black pointer with a counterweight, drawn four times as large; returns its mask
    n=560;m=np.zeros((n*S,n*S),'u1');c=n*S/2;a=np.deg2rad(ang);u=np.array([np.sin(a),-np.cos(a)]);v=np.array([-u[1],u[0]]);P=lambda l,w:(np.array([c,c])+(u*l+v*w)*S);cv2.fillPoly(m,[np.int32([P(-62,6.5),P(-62,-6.5),P(0,-5),P(198,-1.1),P(206,0),P(198,1.1),P(0,5)])],255);cv2.circle(m,(int(c),int(c)),int(17*S),255,-1);return cv2.resize(m,(n,n),interpolation=cv2.INTER_AREA).astype('f4')/255
def full(m,dx=0,dy=0):return cv2.warpAffine(m,np.float32([[1,0,CX-280+dx],[0,1,CY-280+dy]]),(W,H),flags=cv2.INTER_LINEAR)
hub=np.clip((19-np.hypot(gx-CX,gy-CY))/2,0,1)[...,None]
def frame(t):
    u=np.clip((t-.12)/.98,0,1);v=(1-u)**1.5;ang=-128+256*v+1.3*np.sin(t*57)*(u<1)*(.3+v);sub=[full(needle(ang+d)) for d in((-3.2*(u<1),0,3.2*(u<1)) if 0<u<1 else (0,))];m=sum(sub)/len(sub);sh=cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,9],[0,1,13]]),(W,H)),(0,0),5)
    o=im*(1-.34*sh[...,None]);o=o*(1-m[...,None])+np.float32([26,24,26])*m[...,None];o=o*(1-hub)+im*hub;j=.9*np.sin(t*61)*(u<1);z=1.10+.07*t;o=cv2.warpAffine(o.astype('f4'),np.float32([[z,0,CX*(1-z)+(540-CX)+j],[0,z,CY*(1-z)+70+j*.6]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    g=np.clip(1-np.abs(gy-330)/330,0,1);o=o*(1-.50*g*g*(3-2*g))[...,None];o=np.clip(o,0,255).astype('f4');al=min(1,t/.12);paste(o,text_layer((('AIR INSIDE',ACC['white']),),84,800,900),540,265,1,al);paste(o,text_layer(((f'{int(round(100*v))} %',ACC['yellow']),),196,800,900),540,400,1,al);return np.clip(o,0,255).astype('u1')
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','gauge.mp4'],stdin=subprocess.PIPE)
    for n in range(37):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

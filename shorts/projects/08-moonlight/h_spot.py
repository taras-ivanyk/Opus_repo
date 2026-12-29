"""opening of the moonlight video: the lens gathers the moonlight into a bright spot on the paper, the spot gets smaller and smaller, and nothing burns.  h_spot.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
D='';gy,gx=np.mgrid[0:H,0:W].astype('f4');f=load(D+'b1.png').astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);LX,LY=.49*W,.472*H;SX,SY=.665*W,.785*H
dep=cv2.GaussianBlur(cv2.resize(cv2.imread(D+'b1.depth.png',0),(W,H)).astype('f4')/255,(0,0),6);tone=f.mean(2);RL=.0925*W
mn=f[int(.10*H):int(.56*H),int(.28*W):int(.97*W)];rm=.355*W;xm,ym=.605*W,.335*H                                                # the Moon of the photo, drawn again small and upside down inside the lens
u_,v_=(gx-LX)/(RL*.80),(gy-LY)/(RL*.80);ML=cv2.remap(f,(xm-u_*rm).astype('f4'),(ym-v_*rm).astype('f4'),cv2.INTER_AREA);rl=np.hypot(gx-LX,gy-LY);ma=(np.clip((RL*.74-rl)/9,0,1)*.82)[...,None];f=f*(1-ma)+np.clip(cv2.GaussianBlur(ML,(0,0),2)*1.02+8,0,255)*ma
def frame(t):
    u=np.clip((t-.05)/1.0,0,1);u=u*u*(3-2*u);r=175*(1-u)+50*u+4*np.sin(t*9);x,y=SX+40*(1-u)*np.sin(t*4)+9*np.sin(t*5.1),SY+22*(1-u)*np.cos(t*3.3)+6*np.sin(t*6.7)
    d=np.hypot(gx-x,(gy-y)/.62)/r;k=(.35+.95*u);spot=np.exp(-d**4)*k;halo=np.exp(-(d/2.6)**2)*.16*k;o=f*(1+spot[...,None]*np.float32([1.25,1.18,1.08])*np.clip(tone/90,.25,1.2)[...,None])+(spot*22+halo*46)[...,None]*np.float32([1.,.97,.9])
    # faint cone of light from the lens to the spot
    w0,w1=RL*.62,r*.9;ax,ay=x-LX,y-LY;q=np.clip(((gx-LX)*ax+(gy-LY)*ay)/(ax*ax+ay*ay),0,1);e=np.abs((gx-LX)*ay-(gy-LY)*ax)/np.hypot(ax,ay);wd=w0*(1-q)+w1*q;c=np.exp(-(e/wd)**4)*((q>0)&(q<1))*(.95-.25*q)*np.clip((rl-RL*.9)/20,0,1);o=o+(sm(c,5)*(20+16*u)*(1+.12*np.sin(t*7)))[...,None]*np.float32([1.,.96,.88])
    g=np.exp(-((gx-LX)**2+(gy-LY)**2)/62**2)*(.25+.35*u);o=o+(g*70)[...,None]
    z=.02+.055*t;kk=1+z*(.25+.75*dep);mx,my=LX+(gx-LX)/kk-6*(t-1.2)*(dep-.4),H*.6+(gy-H*.6)/kk;return cv2.remap(np.clip(o,0,255).astype('u1'),mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
if __name__=='__main__':
    if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(324,576),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p',D+'h_spot.mp4'],stdin=subprocess.PIPE)
        for n in range(66):p.stdin.write(frame(n/24).tobytes())
        p.stdin.close();p.wait()

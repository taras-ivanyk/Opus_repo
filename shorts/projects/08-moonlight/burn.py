"""b3: the paper under the magnifying glass really burns: the hole grows with a glowing edge, smoke rises.  burn.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b3.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');FX,FY=.545*W,.655*H;rn=np.random.default_rng(4);E_=.52
def fbm(gx,gy,o,seed,wrap=0):
    r=np.random.default_rng(seed);z=np.zeros((H,W),'f4');a=1.
    for i in range(o):z+=a*cv2.resize(r.normal(0,1,(gy*2**i+2,gx*2**i+2)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);a*=.55
    return z/abs(z).max()
# the smoke that is already in the photo drifts upwards too
bp=np.zeros((H,W),'u1');cv2.fillPoly(bp,[np.int32([(x*W,y*H) for x,y in((.14,.13),(.62,.13),(.62,.262),(.47,.283),(.34,.30),(.14,.31))])],1);bp=cv2.GaussianBlur(bp.astype('f4'),(0,0),15)[...,None]
def drift(t):
    o=0
    for j in (0,1):
        ph=(t/1.5+j*.5)%1;w=1-abs(2*ph-1);o=o+w*cv2.remap(f,(xx+(10*np.sin(yy/60+t*1.4+j*2)+6*np.sin(yy/27-t*2))*(.4+ph)).astype('f4'),(yy+(ph-.5)*104).astype('f4'),cv2.INTER_LINEAR)
    return f*(1-bp)+o*bp
n1=fbm(14,24,5,1);n2=fbm(30,50,4,2);sm=[fbm(3,4,5,s) for s in(5,6,7)];d=np.hypot(xx-FX,(yy-FY)/E_)
def frame(t):
    r=26+150*np.clip(t/2.1,0,1)**1.25;q=(d-r*(1+.30*n1+.10*n2));fl=.85+.15*np.sin(t*23)+.1*np.sin(t*37)
    br=np.exp(-np.clip(q,0,None)/(26+10*n1));o=drift(t)*(1-br[...,None]*np.array([.93,.80,.62]))+br[...,None]*np.array([10,26,44],'f4')*.6                    # brown, then black towards the hole
    hole=np.clip(-q/3+.5,0,1)[...,None];o=o*(1-hole)+np.array([16,20,26],'f4')*(1+.5*n2[...,None])*hole
    ed=np.exp(-(q/(3.2+1.5*n2))**2)*(.55+.75*np.clip(n1*1.6+np.sin(t*9+n2*9)*.5+.35,0,1.4))*fl;o=o+ed[...,None]*np.array([30,120,255],'f4')*1.25+np.exp(-(q/16)**2)[...,None]*np.array([6,38,110],'f4')*.8*fl
    gl=np.exp(-((xx-FX)**2+((yy-FY)/.7)**2)/(2*(r*1.4)**2));o=o+gl[...,None]*np.array([10,46,96],'f4')*.55*fl
    # small flames at the far edge
    for k in range(9):
        a=np.pi*(1.08+.105*k);px=FX+np.cos(a)*r*1.0;py=FY+np.sin(a)*r*E_;hh=(34+46*rn_h[k])*(.5+.5*min(1,t/1.0))*(1+.35*np.sin(t*(13+k)+k*2));ww=hh*.24;v=(py-yy)/hh;sx=(xx-px-7*np.sin(yy/13+t*14+k)*np.clip(v,0,1))/ww;m=np.exp(-sx**2/np.clip(1.06-v,.05,2)**1.5)*np.clip(v*6+.6,0,1)*np.clip((1.05-v)*2.2,0,1)*(v<1.05);o=o+m[...,None]*(np.array([20,110,255],'f4')*(1-np.clip(1-v*1.6,0,1)[...,None])+np.array([120,215,255],'f4')*np.clip(1-v*1.6,0,1)[...,None])*1.05*fl
    s=0
    for j,z in enumerate(sm):s=s+cv2.remap(z,((xx+40*np.sin(yy/150+t*1.7+j)+j*170)%W).astype('f4'),((yy+t*(330+70*j)+j*400)%H).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)*(.6**j)
    up=np.clip((FY-yy)/(.62*H),0,1);w=60+330*up;pl=np.exp(-((xx-FX-60*np.sin(up*5+t*1.4)*up)/w)**2)*np.clip(up*14,0,1)*(1-up)**.7;s=np.clip(s*1.5+.18,0,1)*pl*np.clip(t/.5,0,1)*.62;o=o*(1-s[...,None])+np.array([205,205,205],'f4')*s[...,None];return np.clip(o,0,255).astype('u1')
rn_h=np.random.default_rng(9).random(9);A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','burn.mp4'],stdin=subprocess.PIPE)
    for i in range(66):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

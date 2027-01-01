"""The steel cable of the opener, seen straight from the side, wire by wire (rope.c, ropelib.py).   taper.py free|taper SECONDS [preview seconds ...]
free : free.mp4, its bare lower end hangs in front of a real sky (Pexels 6160043, the part of the picture without the hook)
taper: taper.mp4, a thread that gets thicker and thicker upwards, in front of real NASA film of the Earth (src/e67b.mp4, turned by 180 degrees).  The thickness grows from the lower end to the top; the real curve is steeper (calc.py), it would not fit into one picture"""
import sys,cv2,numpy as np,subprocess
from ropelib import *
SC,LEN=sys.argv[1],float(sys.argv[2]);PRE=[float(x) for x in sys.argv[3:]];W,H,Q=1080,1920,2;yy,xx=np.mgrid[0:H,0:W].astype('f4')
ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));N=round(LEN*24)+4
def rope(y,D,cx,yend,WI,light,flare=0.,lay=6.3,seed=3,rough=.0):
    """y from the top to the free end, D = thickness there, cx = middle of the cable there, all in picture pixels; the turns are counted from the free end"""
    rn=np.random.default_rng(seed);L=[];ds=np.gradient(y);ph0=2*np.pi*np.cumsum((ds/(lay*D))[::-1])[::-1];ph2=ph0/.40;v=(y[-1]-y)*Q
    q=np.clip(1-(yend-y)/(1.5*D[-1]),0,1) if flare else 0*y
    for k in range(7):
        ph=ph0+k*np.pi/3+.5;R=D/3*(1+flare*rn.uniform(.5,1.2)*q**2) if k<6 else 0*y;rs=D/6*(.985 if k<6 else 1.);ax,az=R*np.cos(ph),R*np.sin(ph)
        for j,(rr,an,tu,rw) in enumerate(WI):
            ps=-ph2*tu+an+ph;f=1+flare*1.2*rn.uniform(.1,1.)*q**2 if j else 1.;bx,bz=(a*rough*q**3*D[-1] for a in rn.uniform(-1,1,2));x=ax+rs*rr*f*np.cos(ps)+bx;z=az+rs*rr*f*np.sin(ps)+bz
            rad=np.hypot(ax+rs*rr*np.cos(ps),az+rs*rr*np.sin(ps))/(D/2);ao=np.clip((rad-.42)/.50,.10,1)**1.15;keep=y<=yend-rn.uniform(0,.13)*D[-1]*(flare>0)
            L.append(segs(((cx+x)*Q)[None][:,keep],(y*Q)[None][:,keep],(z*Q)[None][:,keep],(rs*rw*Q)[None][:,keep],ao[None][:,keep],[k*31+j],v[None][:,keep]))
    return small(draw(np.concatenate(L),W*Q,H*Q,light),Q)
def film(src,t0,rot):
    c=cv2.VideoCapture(src);fps=c.get(5);need={int((t0+n/24)*fps)+d for n in range(N) for d in(0,1)};o={};i=0
    while i<=max(need):
        ok,im=c.read()
        if not ok:break
        if i in need:o[i]=cv2.rotate(im,cv2.ROTATE_180) if rot else im
        i+=1
    def at(t):x=(t0+t)*fps;i=min(int(x),max(o));f=x-int(x);a=o[i].astype('f4');return a if f<.02 else a*(1-f)+o.get(i+1,o[i])*f
    return at
def crop(im,x,y,z):                                                   # x, y = middle of the crop in the source, z = scale
    return cv2.warpAffine(im,np.float32([[z,0,W/2-x*z],[0,z,H/2-y*z]]),(W,H),flags=cv2.INTER_LINEAR if z>.9 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
if SC=='free':
    B=film('src/hook.mp4',.2,False);WI=wires()
    def frame(t):
        k=1+.035*t/LEN;f=crop(B(t),2560,1180,1.0*(1+.02*t/LEN));D=196*k;e=960+12*t/LEN;y=np.arange(-60,e+4,6.);sw=9*np.sin(t*1.5+.4);cx=548+sw*np.clip((y+300)/1300,0,2)**1.5
        o=rope(y,np.full(len(y),D),cx,e,WI,(-.62,-.34,.70,2.5,.55,.62,1.25),flare=.16,rough=.05);return f*(1-o[...,3:])+o[...,:3]*255
else:
    B=film('src/e67b.mp4',.3,True);WI=wires(6,12);E,W0,TOP=1196.,14.,400.
    def frame(t):
        f=crop(B(t),1500,960,1.02+.012*t);g=f.mean(-1,keepdims=True);f=255*np.clip((g+(f-g)*1.18)/255,0,1)**1.06*1.08
        sf=E*1.10*np.clip((t-.22)/1.16,0,1)**.8;y=np.concatenate([np.arange(-40,700,5.),np.arange(700,E+2,2.)]);s=E-y;soft=70.;m=-soft*np.logaddexp(-s/soft,-sf/soft)+soft*np.logaddexp(0,-sf/soft)       # smooth smaller one of height and front
        D=W0+(TOP-W0)*np.expm1(2.1*m/E)/np.expm1(2.1);cx=540+4*np.sin(t*1.7)*np.clip(y/E,0,1)
        o=rope(y,D,cx,E,WI,(-.62,-.34,.70,2.5,.72,.62,1.30),lay=4.6);return f*(1-o[...,3:])+o[...,:3]*255
gr=np.random.default_rng(8)
def fin(t):return np.clip(frame(t)+gr.normal(0,2.,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None],0,255).astype('u1')
if PRE:cv2.imwrite(f't_{SC}.jpg',np.hstack([cv2.resize(fin(t),(540,960),interpolation=cv2.INTER_AREA) for t in PRE]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',f'{SC}.mp4'],stdin=subprocess.PIPE)
    for n in range(N):p.stdin.write(fin(n/24).tobytes())
    p.stdin.close();p.wait();print(SC,'done')

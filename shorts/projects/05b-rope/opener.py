"""The first picture: a steel cable hangs down towards the Earth and snaps.  The Earth is real NASA film from the space station (turned by 180 degrees), the cable is drawn wire by wire (rope.c, ropelib.py).
opener.py SECONDS [preview seconds ...]"""
import sys,cv2,numpy as np,subprocess
from ropelib import *
LEN=float(sys.argv[1]);PRE=[float(x) for x in sys.argv[2:]];W,H,Q=1080,1920,2;TH=np.radians(39.);F=1400.;CX,CY=540.,960.
ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));DIA=.108;X0=.085;SB=.87                                          # thickness, place beside the camera, height of the break (distance rope - camera = 1)
TB=np.array([.30,.17,.50,.41,.62,.56]);TS=.64                                                                         # moments at which the six strands give way; the cable parts at TS
BG=dict(src='src/e65a.mp4',x=1500,z=1.0)
rn=np.random.default_rng(4);S=np.concatenate([np.linspace(-.12,1.5,230),np.linspace(1.5,4.2,120)[1:]]);WI=wires();NW=len(WI)
amp=rn.uniform(.75,1.25,(7,));wa=rn.uniform(.6,1.5,(7,NW));wp=rn.uniform(-.8,.8,(7,NW));cut=np.append(rn.uniform(-.05,.05,6),0.)[:,None]+rn.uniform(-.022,.022,(7,NW))
fr_=rn.random((90,7))
def tube(k,part,t):
    """all wires of strand k (6 = the core), part 0 above the break, 1 below it -> segments in picture pixels"""
    tb=TB[k] if k<6 else TS;tau=max(0,t-tb);ts=max(0,t-TS);RS=DIA/3 if k<6 else 0.;rs=DIA/6*(.985 if k<6 else 1.);LR=6.3*DIA;LW=.40*LR
    s=S;ph=2*np.pi*s/LR+(k*np.pi/3)+.9*min(t,TS)*.25;grow=1-np.exp(-tau/.055);ell=(.10+.30*amp[k])*grow+1e-4
    d=(SB-s) if part==0 else (s-SB);q=np.clip(1-d/ell,0,1) if tau>0 else np.zeros_like(s)                               # 1 at the torn end, 0 where the rope is still whole
    wig=np.sin(t*26+k)*np.exp(-tau/.35)*.18 if tau>0 else 0;out=amp[k]*(.115+.03*wig)*grow
    R=RS+out*q**1.7;ph=ph-(1.15+.25*amp[k])*q*grow*(1 if part==0 else -1)
    ux,uh=np.cos(ph),np.sin(ph);ax=R*ux;ah=R*uh;ds=-(.05+.05*amp[k])*q**2*grow*(1 if part==0 else -1)                     # springs back along its own length
    if part==0:
        sw=.115*np.sin(ts*5.2)*np.exp(-ts/1.1)+.02*np.sin(ts*31)*np.exp(-ts/.22);ax=ax+sw*np.clip(s+.25,0,None)**1.35;ds=ds-.085*(1-np.exp(-ts/.05))*np.clip(s/SB,0,1)*(1-.35*np.sin(ts*16)*np.exp(-ts/.3))
    else:
        fall=1.6*ts+8.5*ts*ts;ds=ds+fall;ax=ax+(.10*np.sin(9*(s-SB)-17*ts)*np.exp(-(s-SB)*.5)*np.clip(ts*7,0,1))*min(1,ts*6+.0);ah=ah+.05*np.sin(7*(s-SB)-15*ts+1)*np.clip(ts*7,0,1)
    o=[]
    for j,(rr,an,tu,rw) in enumerate(WI):
        c=SB+cut[k,j];keep=(np.ones(len(s),bool) if part==0 else np.zeros(len(s),bool)) if tau<=0 else (s<=c) if part==0 else (s>=c)   # a strand that still holds is one piece
        if keep.sum()<2:continue
        ps=-2*np.pi*s/LW*tu+an+ph;f=1+(3.0*wa[k,j])*q**2*grow if j else 1.;cu=.055*wa[k,j]*q**3*grow                       # the wires of a torn strand stand apart and curl
        x=ax+rs*rr*f*np.cos(ps)+cu*np.cos(an*1.7+wp[k,j]+4*q);h=ah+rs*rr*f*np.sin(ps)+cu*np.sin(an*1.7+wp[k,j]+4*q);dn=s+ds
        dep=np.hypot(x-ax*(1-np.minimum(1,q*3)*0),h-ah)
        rad=np.hypot(R*ux+rs*rr*np.cos(ps),R*uh+rs*rr*np.sin(ps))/(DIA/2);ao=np.clip((rad-.42)/.50,.10,1)**1.15;ao=ao+(1-ao)*np.clip(q*2.2,0,1)*.75
        X=X0+x;HH=1+h;z=HH*np.cos(TH)+dn*np.sin(TH);y=-HH*np.sin(TH)+dn*np.cos(TH);z=np.maximum(z,.05)
        o.append(np.stack([CX+F*X/z,CY+F*y/z,z*F,F*rs*rw/z,ao])[:,keep])
        o[-1]=(o[-1],k*31+j+part*400,s[keep])
    return o
def rope(t,jit):
    L=[]
    for part in (0,1):
        for k in range(7):
            if part==1 and False:pass
            for a,i,s in tube(k,part,t):
                v=s*F*1.0;x,y,z,r,ao=a;L.append(segs(x[None]*Q,y[None]*Q,z[None]*Q,r[None]*Q,ao[None],[i],v[None]))
    return draw(np.concatenate(L),W*Q,H*Q,(-.62,-.34,.70,2.5,.72,.62,1.35))
def bits(t):                                                             # small pieces of steel fly off, drawn as short bright strokes
    l=np.zeros((H,W),'f4')
    for a in fr_:
        b=TB[int(a[0]*6)%6] if a[1]<.55 else TS;u=t-b
        if not 0<u<.75:continue
        sp=.25+1.5*a[2]**2;an=a[3]*2*np.pi;vx,vh,vd=sp*np.cos(an),sp*np.sin(an)*.8,(a[4]-.35)*1.6
        P=[]
        for w in (u-.016,u+.016):
            x,h_,d_=X0+.02*np.cos(an)+vx*w,1+vh*w,SB+vd*w+.6*w*w;z=h_*np.cos(TH)+d_*np.sin(TH);y=-h_*np.sin(TH)+d_*np.cos(TH)
            if z<.15:break
            P.append((int((CX+F*x/z)*16),int((CY+F*y/z)*16)))
        if len(P)==2:cv2.line(l,P[0],P[1],float(np.clip(1.5*a[5]*(1-u/.75)*(.6+.4*np.sin(u*60*a[6]+6*a[5])),0,1)),1+int(a[5]*2.4),cv2.LINE_AA,4)
    return l
cap=cv2.VideoCapture(BG['src']);N=int(LEN*24)+6;fps=cap.get(5);bgf={};need={int(.15*fps+n/24*fps) for n in range(N)}|{int(.15*fps+n/24*fps)+1 for n in range(N)};i=0
while i<=max(need):
    ok,im=cap.read()
    if not ok:break
    if i in need:bgf[i]=cv2.rotate(im,cv2.ROTATE_180)
    i+=1
def back(t):
    x=.15*fps+t*fps;i=min(int(x),max(bgf));f=x-int(x);a=bgf[i].astype('f4');b=bgf.get(i+1,bgf[i]).astype('f4');im=a*(1-f)+b*f;h,w=im.shape[:2];k=H/h*BG['z']*(1+.012*t);A=np.float32([[k,0,540-BG['x']*k],[0,k,960-(h/2)*k]]);im=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    g=im.mean(-1,keepdims=True);im=g+(im-g)*1.18;im=255*np.clip(im/255,0,1)**1.06*1.08;return im
gr=np.random.default_rng(8)
def frame(t):
    fast=TB.min()-.03<t<TS+.55;M=[t+(j+.5)/9/24*.6 for j in range(9)] if fast else [t];o=sum(small(rope(u,0),Q) for u in M)/len(M);f=back(t)
    f=f*(1-o[...,3:])+o[...,:3]*255;sh=cv2.GaussianBlur(np.clip(o[...,:3]-.72,0,1),(0,0),11);f+=sh*255*.9;b=bits(t);f+=(b+cv2.GaussianBlur(b,(0,0),5)*1.6)[...,None]*np.array([215,232,245],'f4')
    return np.clip(f+gr.normal(0,2.2,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None],0,255).astype('u1')
if PRE and '--crop' in sys.argv:pass
if PRE:cv2.imwrite('t_opener.jpg',np.hstack([cv2.resize(frame(t),(540,960),interpolation=cv2.INTER_AREA) for t in PRE]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','opener.mp4'],stdin=subprocess.PIPE)
    for n in range(N):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait();print('opener.mp4',N)

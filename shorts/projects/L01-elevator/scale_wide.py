"""The cable to scale beside a real photo of the Earth, 1920x1080.  scale_wide.py SCENE SECONDS [preview seconds ...]
reach: the distance to the satellite; both: one cable down, one out; mark: a cabin rides up, a mark at 23,500 km; cut: cut low down, the lower end falls, the rest flies off; layer: the layer of the low satellites;
taper: the cable grows thicker towards the stationary orbit (length to scale, width exaggerated); wrap: a cable of 100,000 km winds around the Earth, as in the films"""
import sys,cv2,numpy as np,subprocess
W,H=1920,1080;G=cv2.imread('GSFC_20171208_Archive_e002012_orig.jpg');G[:60,:900]=0;g=cv2.cvtColor(G,6);ys,xs=np.where(cv2.medianBlur(g,9)>14);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;r=(xs.max()-xs.min())/2-3
G=np.clip(G.astype('f4')*1.12,0,255);yy,xx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);S0=[(rn.integers(-300,W+900),rn.integers(-300,H+300),rn.uniform(70,235)*rn.random()**1.6,rn.uniform(.6,1.4)) for _ in range(1300)]
ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));KM=12742.
SC,LEN=sys.argv[1],float(sys.argv[2])
def cam(t):
    u=ez(t/LEN)
    if SC=='layer':return 900+260*u,120-40*u,640.           # diameter of the Earth in pixels, x and y of its centre
    if SC=='cut':return 300-20*u,250.,560.
    if SC=='reach':q=ez((t-.2)/(LEN*.55));return 900*(1-q)+300*q,300*(1-q)+250*q,560.
    if SC=='wrap':return 470+20*u,960.,600.
    return 296+26*u,250.,560.
def frame(t):
    D,X,Y=cam(t);k=D/(2*r);R=D/2;px=D/KM;top=X+R;f=np.zeros((H,W,3),'f4')
    for x,y,b,s in S0:cv2.circle(f,(int((x-(300-X)*.05-t*14)*16),int(y*16)),int(s*16),(b*1.5,b*1.5,b*1.42),-1,cv2.LINE_AA,4)
    f=cv2.GaussianBlur(f,(0,0),.7);A=np.float32([[k,0,X-cx*k],[0,k,Y-cy*k]]);e=cv2.warpAffine(cv2.GaussianBlur(G,(0,0),max(.01,.45/k)) if k<.9 else G,A,(W,H),flags=cv2.INTER_LINEAR)
    d=np.hypot(xx-X,yy-Y);a=np.clip((R-d)/1.5+.5,0,1)[...,None];f=f*(1-a)+e*a;f+=np.exp(-np.clip(d-R,0,None)/(R*.05))[...,None]*(1-a)*np.array([90,56,22],'f4')
    P=lambda km:top+km*px
    def line(x0,x1,b=1.,y=Y,col=(235,235,235),w=3,glow=1.4):
        if x1-x0<1:return
        l=np.zeros((H,W),'f4');cv2.line(l,(int(x0*16),int(y*16)),(int(min(x1,W+60)*16),int(y*16)),b,w,cv2.LINE_AA,4);f[:]=f+l[...,None]*np.array(col,'f4')+cv2.GaussianBlur(l,(0,0),8)[...,None]*np.array([150,120,80],'f4')*glow
    def dot(x,y=Y,s=5.,c=(255,255,255)):f[:]=f+(np.exp(-((xx-x)**2+(yy-y)**2)/(2*s*s))*1.3)[...,None]*np.array(c,'f4')
    S=P(35786)
    if SC=='reach':
        e_=P(35786*ez((t-LEN*.3)/(LEN*.45)));n=int((e_-top)//26)
        for i in range(n):cv2.line(f,(int(top+i*26),int(Y)),(int(top+i*26+13),int(Y)),(90,214,255),3,cv2.LINE_AA)
        dot(S,s=6)
    elif SC=='both':
        u=ez((t-.3)/(LEN*.33));dot(S,s=7);line(S-(S-top+2)*u,S);line(S,S+(W+80-S)*u)
        q=t-LEN*.42                                          # a pulse of light runs down, then out
        if q>0:
            v=(q%2.6)/2.6;m=np.sin(np.pi*v)
            if q<LEN*.2:dot(S-(S-top)*v,s=9,c=(60*m,90*m,255*m))
            elif q<LEN*.4:dot(S+(W-S)*v,s=9,c=(255*m,190*m,60*m))
            else:dot(S-(S-top)*v,s=9,c=(60*m,90*m,255*m));dot(S+(W-S)*v,s=9,c=(255*m,190*m,60*m))
    elif SC=='mark':
        line(top-2,W+60);x=P(23500);cv2.line(f,(int(x),int(Y-46)),(int(x),int(Y+46)),(90,214,255),4,cv2.LINE_AA);c=P(23500*1.12*ez(t/LEN*.98));f[int(Y-9):int(Y+9),int(c-14):int(c+14)]=250;dot(S,s=5)
    elif SC=='cut':
        x=P(1500);tc=.9;q=max(0,t-tc);line(top-2,x-9*q-4*q*q,b=max(0,1-.22*q));dx=16*q+26*q*q;line(x+dx+(3 if q else 0),W+60)
        if 0<=q<.5:dot(x,s=26*(1-q*1.6)+2,c=(150,210,255))
    elif SC=='layer':
        h=400*px;m=np.exp(-((d-R-h)/1.6)**2)*np.clip(t/.8,0,1);f+=m[...,None]*np.array([90,214,255],'f4')*.9;line(top-2,W+60,w=4)
        for i in range(46):
            an=rn0[i,0]*6.28+t*(.10+.05*rn0[i,1])*(1 if i%2 else -1);h=(380+rn0[i,2]*900)*px;x,y=X+(R+h)*np.cos(an),Y+(R+h)*np.sin(an)*(.35+.65*rn0[i,3]);dot(x,y,1.8,(230,235,255)) if x>0 and np.hypot(x-X,y-Y)>R else None
    elif SC=='taper':
        h=np.linspace(0,66000,600);r0=6378.;pot=lambda q:398600/(r0+q)+.5*(7.292e-5*(r0+q))**2;g=(pot(0)-pot(h))/(pot(0)-pot(35786));w=1.6+ez((t-1.6)/2.2)*46*np.exp(3.2*(g-1))
        xs=top-2+h*px;poly=np.concatenate([np.stack([xs,Y-w],1),np.stack([xs,Y+w],1)[::-1]]);l=np.zeros((H,W),'f4');cv2.fillPoly(l,[np.int32(poly*16)],1.,cv2.LINE_AA,4)
        sh=np.clip(1-np.abs(yy-Y)/(1e-3+np.interp(xx[0],xs,w))[None],0,1)**.5;f[:]=f*(1-l[...,None])+(l*(70+165*sh))[...,None]*np.array([1.,.97,.93],'f4')+cv2.GaussianBlur(l,(0,0),9)[...,None]*np.array([60,45,28],'f4');sat(f,S,Y)
    elif SC=='wrap':
        L=15.7;ph=ez((t-.1)/(LEN*.95))*L;n=900;q=np.linspace(0,L,n);th=np.minimum(q,ph);fr=np.maximum(q-ph,0);an=-1.2+th;rr=1.02+.012*th/6.28
        X3=rr*np.cos(an)-fr*np.sin(an);Z3=rr*np.sin(an)+fr*np.cos(an);x=X+R*X3;y=Y+R*Z3*.34+(th/6.28-1)*13;hid=(Z3<0)&(np.hypot(x-X,y-Y)<R*.995);l=np.zeros((H,W),'f4')
        for i in range(n-1):
            if not(hid[i] or hid[i+1]) and max(abs(x[i]),abs(y[i]))<9000:cv2.line(l,(int(x[i]*16),int(y[i]*16)),(int(x[i+1]*16),int(y[i+1]*16)),1.,4,cv2.LINE_AA,4)
        f=f*(1-l[...,None])+l[...,None]*np.array([90,214,255],'f4')+cv2.GaussianBlur(l,(0,0),8)[...,None]*np.array([40,90,130],'f4')
    v=1-.28*(((xx-W/2)/W)**2+((yy-H/2)/H)**2)[...,None];return np.clip(f*v+4+rg.normal(0,3.4,(H//2,W//2)).repeat(2,0).repeat(2,1)[...,None],0,255).astype('u1')
_s=None
def sat(f,x,y):                                                           # the satellite as in the other drawings: an orange dot, with its name
    global _s
    if _s is None:
        from PIL import Image,ImageDraw,ImageFont
        F=ImageFont.truetype('../../.cache/fonts/BarlowCondensed-800.ttf',76);w=int(F.getlength('SATELLITE'))+20;im=Image.new('L',(w,100),0);ImageDraw.Draw(im).text((10,6),'SATELLITE',255,font=F);_s=np.asarray(im).astype('f4')[...,None]/255
    c=(40.,150.,255.);l=np.zeros((H,W),'f4');cv2.circle(l,(int(x*16),int(y*16)),int(15*16),1.,-1,cv2.LINE_AA,4);o=np.zeros((H,W),'f4');cv2.circle(o,(int(x*16),int(y*16)),int(21*16),1.,-1,cv2.LINE_AA,4);f[:]=f*(1-o[...,None])+l[...,None]*np.array(c,'f4');h,w=_s.shape[:2];a,b=int(x-w/2),int(y+70);r=f[b:b+h,a:a+w];r[:]=r*(1-_s)+_s*np.array(c,'f4')
rg=np.random.default_rng(4);rn0=np.random.default_rng(8).random((46,4));A=sys.argv[3:]
if A:cv2.imwrite(f't_{SC}.jpg',np.hstack([cv2.resize(frame(float(t)),(640,360),interpolation=cv2.INTER_AREA) for t in A]))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f'd_{SC}.mp4'],stdin=subprocess.PIPE)
    for i in range(int(LEN*24)+6):p.stdin.write(frame(i/24).tobytes())
    p.stdin.close();p.wait()

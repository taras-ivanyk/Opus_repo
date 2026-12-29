"""m16: the rock tower sinks behind its own foot, the foot spreads, the houses and the field do not move. squash.py [frames of a] writes a preview, without arguments m16a.mp4 and m16b.mp4"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('m16.png');sc=1/(1920*768/1344/1080);pts=lambda L:np.array([[((x/100-.5)*sc_+.5)*W,y/100*H] for x,y in L],'f4')
sc_=H*768/1344/W                                            # the photo is a little wider than the frame
poly=lambda L:cv2.fillPoly(np.zeros((H,W),'u1'),[np.round(pts(L)*8).astype('i4')],1,cv2.LINE_AA,3)>0
foot=[(8,72.7),(12,71.3),(16,69.7),(23,66.4),(25,65.0),(30,63.8),(34,64.8),(37.5,63.2),(40,63.1),(42.5,64.6),(45,66.2),(47,67.0),(48.5,67.2),(50.5,68.4),(53,69.3),(56.5,68.9),(58.7,67.6),(58.8,65.4),(61,66.2),(64,66.6),(66,65.3),(68,65.1),(70,65.6),(72,67.0),(76,69.0),(80,71.0),(84,72.5),(84,75),(8,75)]
houses=[[(34.2,72.6),(34.2,71.9),(35.8,71.9),(36.0,71.7),(37.2,70.95),(39.5,71.0),(39.95,71.9),(39.8,72.6)],[(45,72.9),(45.1,71.9),(46.3,70.95),(50.2,70.9),(50.9,71.9),(50.8,72.9)],[(58.2,72.6),(58.3,72.0),(59.6,71.3),(60.9,72.0),(60.95,72.6)],[(74.2,73),(74.4,72.3),(75.2,71.95),(77.5,71.95),(78.6,72.6),(78.6,73)]]
yy,xx=np.mgrid[0:H,0:W].astype('f4');base=.7235*H
rough=poly([(20,72),(22,62),(35,34),(49,33),(66,34),(72,62),(84,72)]);P0=plate(im,rough|poly(foot),grain=0,pad=75)
d=np.abs(cv2.GaussianBlur(im,(0,0),.7).astype('f4')-cv2.GaussianBlur(P0.astype('f4'),(0,0),3)).sum(2);S=(d>62)&rough&(yy<.685*H)
S=cv2.morphologyEx(S.astype('u1'),cv2.MORPH_CLOSE,np.ones((7,7),'u1'));n,lab,st,_=cv2.connectedComponentsWithStats(S);S=lab==1+st[1:,4].argmax()
f=cv2.floodFill(S.astype('u1').copy(),None,(0,0),2)[1];S=(f!=2);S=cv2.erode(S.astype('u1'),np.ones((3,3),'u1'))>0
slope=poly([(8,72.7),(16,69.7),(23,66.4),(25,65.6),(30,64.6),(68,65.6),(70,65.9),(80,71.0),(84,72.5)]);S=(S|slope)&(yy<base+2);A=S
# the mound: everything under a rough cone line, it gets bigger and hides the sinking tower
rg=np.random.default_rng(11);jag=sum(cv2.resize(rg.normal(0,1,(1,n)).astype('f4'),(W,1),interpolation=cv2.INTER_CUBIC)[0]*w for n,w in ((14,.55),(40,.35),(110,.2)))
Lx=((np.array([0,22,30,36,42,49,56,62,68,76,100])/100-.5)*sc_+.5)*W;Ly=np.array([64,64,63.6,61.8,60.0,58.9,60.1,62.0,64.4,66,66])/100*H
top_=np.interp(np.arange(W),Lx,Ly)+jag*.0055*H*np.exp(-((np.arange(W)-W*.5)/(.24*W))**4);B=S&(yy>top_[None])
F=(yy>=base);
for h in houses:F|=poly(h)
P=plate(im,A|B|F&(yy<base),grain=1.2,pad=75);
# the sky: a smooth surface through the free sky, no outline of the old tower is left
far_=cv2.dilate(((A|B)&(yy<.70*H)).astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(171,171)))>0;ok=~far_&(yy<.655*H);ys,xs=np.where(ok);i_=rng_=np.random.default_rng(1).choice(len(ys),60000,replace=False);ys,xs=ys[i_],xs[i_]
bas=lambda x,y:np.stack([(x/W-.5)**a*(y/H-.33)**b_ for a in range(4) for b_ in range(6) if a+b_<=6],-1)
co=np.linalg.lstsq(bas(xs.astype('f8'),ys.astype('f8')),cv2.GaussianBlur(im,(0,0),4)[ys,xs].astype('f8'),rcond=None)[0];sky=(bas(xx.astype('f8'),yy.astype('f8'))@co).astype('f4')+np.random.default_rng(4).normal(0,1.1,(H,W,1)).astype('f4')
w_=cv2.GaussianBlur((far_|False).astype('f4'),(0,0),22)*np.clip((.675*H-yy)/(.03*H),0,1);w_=w_[...,None];P=P*(1-w_)+sky*w_
gx,gy=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'))
im4=im.astype('f4');La=np.dstack([im4*soft(A,.8),soft(A,.8)]);Lb=np.dstack([im4*soft(B&~(F&(yy<base)),1.0),soft(B,1.0)]);Fs=soft(F,.9)
# the houses leave holes in the foot: fill them from around, the foot moves behind them
hol=np.zeros((H,W),'u1')
for h in houses:hol|=cv2.dilate(poly(h).astype('u1'),np.ones((7,7),'u1'))
fil=cv2.inpaint(im,hol*255,7,cv2.INPAINT_TELEA).astype('f4');Lb=np.dstack([fil*soft(B,1.0),soft(B,1.0)])
rng=np.random.default_rng(5);N=[cv2.resize(rng.normal(0,1,(H//s+4,W//s+4)).astype('f4'),(W+300,H+300),interpolation=cv2.INTER_CUBIC) for s in (150,70,34)]
def cloud(t,v):return sum(cv2.warpAffine(n,np.float32([[1,0,-140-v*t*(1+.5*i)],[0,1,-140+26*t*(1+.4*i)]]),(W,H))*w for i,(n,w) in enumerate(zip(N,(1,.6,.35))))
cx=((49/100-.5)*sc_+.5)*W
def frame(D,s,t,q):
    a=cv2.remap(La,gx,(gy-D*H).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);b=cv2.remap(Lb,(cx+(gx-cx)/s).astype('f4'),(base+(gy-base)/s).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    o=P*(1-a[...,3:])+a[...,:3]
    ln0=base+(top_[np.clip((cx+(np.arange(W)-cx)/s),0,W-1).astype(int)]-base)*s;sh=np.clip(1-(ln0[None]-yy)/(.03*H),0,1)*a[...,3];o*=(1-.30*sh*min(1,D/.02))[...,None]
    # dust where the tower meets its foot and along the ground, it drifts to both sides
    wdt=.21*s;ln=base+(top_[np.clip((cx+(np.arange(W)-cx)/s),0,W-1).astype(int)]-base)*s;e=np.exp(-((yy-ln[None]+.004*H)/(.030*H))**2)*np.exp(-((xx-cx)/(wdt*W))**4);m=np.clip((np.where(xx<cx,cloud(t,-46),cloud(t,46))*.55+.35),0,1)*e*q;m=cv2.GaussianBlur(m,(0,0),7)[...,None]
    c=np.array([196,206,214],'f4');o=o*(1-.62*m)+c*.62*m
    o=o*(1-b[...,3:])+b[...,:3]
    e=np.exp(-((yy/H-.712)/.017)**2)*np.exp(-((xx-cx)/((wdt+.10)*W))**4);m=np.clip((np.where(xx<cx,cloud(t+9,-60),cloud(t+9,60))*.5+.3),0,1)*e*q;m=cv2.GaussianBlur(m,(0,0),6)[...,None];o=o*(1-.55*m)+c*.55*m
    return np.clip(o*(1-Fs)+im4*Fs,0,255).astype('u1')
E3=lambda t:t*t*(3-2*t)
def st_a(t):u=np.clip((t-.2)/2.7,0,1);u=E3(u);return .105*u,1+.18*u,min(1,t/.9)
def st_b(t):u=np.clip(t/1.5,0,1);u=1-(1-u)**2;return .105+.045*u,1.18+.14*u,1
if len(sys.argv)>1:
    K=[frame(*(lambda r:(r[0],r[1],t,r[2]))(st_a(t))) for t in map(float,sys.argv[1:])]+[frame(*(lambda r:(r[0],r[1],3+1.4,r[2]))(st_b(1.4)))]
    cv2.imwrite('t4.jpg',np.hstack([cv2.resize(k,(486,864),interpolation=cv2.INTER_AREA) for k in K]),[1,90])
else:
    for name,fn,sec,t0 in (('m16a',st_a,2.95,0),('m16b',st_b,1.55,3)):
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','11','-preset','fast','-pix_fmt','yuv420p',name+'.mp4'],stdin=subprocess.PIPE)
        for n in range(int(round(sec*24))+2):r=fn(n/24);p.stdin.write(frame(r[0],r[1],t0+n/24,r[2]).tobytes())
        p.stdin.close();p.wait();print(name)

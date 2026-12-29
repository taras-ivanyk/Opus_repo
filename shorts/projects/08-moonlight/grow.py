"""b5: the lens in the desert grows from the size of a truck to a giant, the trucks stay for scale.  grow.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b5.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');X,Y=xx/W,yy/H;CX,CY,R=.5075*W,.461*H,.313*W;GY=.772
reg=np.zeros((H,W),'u1');cv2.circle(reg,(int(CX),int(CY)),int(R*1.025),1,-1);cv2.fillPoly(reg,[np.int32([(x*W,y*H) for x,y in((.20,.445),(.82,.445),(.845,.52),(.838,.60),(.855,GY),(.155,GY),(.17,.60),(.165,.52))])],1)
for x0,x1,y0,y1 in((.496,.520,.278,.31),(.268,.292,.318,.36),(.725,.748,.312,.36),(.80,.86,.44,.49),(.165,.215,.44,.49)):reg[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]=1
reg=reg>0
P=f.copy();gm=cv2.dilate(reg.astype('u1'),np.ones((7,25),'u1'))>0
for y in range(H):
    q=np.where(gm[y])[0]
    if len(q)<2:continue
    a,b=q[0],q[-1]
    if a<30 or b>W-31:a,b=max(a,40),min(b,W-41)
    l=f[y,max(0,a-36):a].mean(0);r=f[y,b+1:b+37].mean(0);k=np.linspace(0,1,b-a+1)[:,None];P[y,a:b+1]=l*(1-k)+r*k
ya,yb_=int(.268*H),int(.385*H);T1=cv2.GaussianBlur(f[ya-14:ya].mean(0,keepdims=True),(0,0),sigmaX=9,sigmaY=.1);a_,b_=int(.215*W),int(.395*W);T1[0,a_:b_]=np.linspace(T1[0,a_-3],T1[0,b_+3],b_-a_);B1=cv2.GaussianBlur(P[yb_:yb_+14].mean(0,keepdims=True),(0,0),sigmaX=9,sigmaY=.1);kk=np.linspace(0,1,yb_-ya)[:,None,None];kk=kk*kk*(3-2*kk);V_=T1*(1-kk)+B1*kk;gg=cv2.GaussianBlur((gm&(np.hypot(xx-.305*W,yy-.262*H)>.064*W)).astype('f4'),(0,0),4)[ya:yb_,:,None];P[ya:yb_]=P[ya:yb_]*(1-gg)+V_*gg
sand=Y>.745;tl=np.roll(f,int(.40*W),1);hf=f-cv2.GaussianBlur(f,(0,0),6);nb=np.roll(hf,int(.13*H),0);m=cv2.GaussianBlur(gm.astype('f4'),(0,0),3)[...,None];rn=np.random.default_rng(2);low=cv2.GaussianBlur(hf[int(.84*H):int(.97*H)],(0,0),.8);tile=np.concatenate([low,low[::-1]]*8)[:H];P=P+np.where(sand[...,None],tile,0)*m+rn.normal(0,1.8,(H,W,1))*m
for _ in range(60):
    a,b=rn.uniform(.15,.86),rn.uniform(.16,.66);P+=np.exp(-((xx-a*W)**2+(yy-b*H)**2)/2.2)[...,None]*rn.random()**3*170*m
# the free sky is built again: colour of every row from both sides plus the glow of the Moon as it is on its undisturbed side
MX,MY,MR=.305*W,.262*H,.060*W;row=cv2.GaussianBlur(np.median(np.concatenate([f[:,int(.02*W):int(.09*W)],f[:,int(.92*W):int(.98*W)]],1),1)[:,None],(0,0),sigmaX=.01,sigmaY=14);dm=np.hypot(xx-MX,yy-MY);side=(xx<MX+.02*W)&(yy<MY+.03*H);ex=f-row;pr=np.array([np.median(ex[side&(abs(dm-r)<2.5)],0) if r<330 else np.zeros(3) for r in range(0,420,5)],'f4');pr=np.clip(cv2.GaussianBlur(pr[:,None],(0,0),sigmaX=.01,sigmaY=1.2)[:,0],0,None);pr=pr*(np.clip((330-np.arange(0,420,5))/210.,0,1)**1.4)[:,None];i_=np.clip(dm/5,0,82);j_=i_.astype(int);w_=(i_-j_)[...,None];gls=pr[j_]*(1-w_)+pr[j_+1]*w_
nz=np.random.default_rng(9).normal(0,1.7,(H,W,1));SKY=row+gls+nz
for _ in range(230):
    a_,b_=rn.uniform(.03,.97),rn.uniform(.02,.66);SKY=SKY+np.exp(-((xx-a_*W)**2+(yy-b_*H)**2)/2.2)[...,None]*rn.random()**3*170
k_=np.clip((.70*H-yy)/60,0,1)*np.clip((dm-MR-3)/10,0,1);P=P*(1-k_[...,None])+SKY*k_[...,None]
df=abs(cv2.GaussianBlur(f,(0,0),.7)-cv2.GaussianBlur(P,(0,0),2)).max(2);al=np.clip((df-13)/22,0,1);inside=np.hypot(xx-CX,yy-CY)<R*1.0;al=np.where(inside,1,al)*cv2.GaussianBlur(reg.astype('f4'),(0,0),2);al*=np.clip((GY-Y)/.004,0,1)
tr=np.zeros((H,W),'u1');cv2.fillPoly(tr,[np.int32([(x*W,y*H) for x,y in((.10,.770),(.16,.7535),(.205,.7505),(.279,.7505),(.285,.7665),(.306,.769),(.345,.785),(.352,.774),(.40,.775),(.418,.79),(.465,.79),(.465,.832),(.10,.832))])],1);cv2.fillPoly(tr,[np.int32([(x*W,y*H) for x,y in((.60,.795),(.642,.768),(.690,.7665),(.693,.7485),(.76,.7465),(.88,.7545),(.888,.80),(.905,.80),(.905,.832),(.60,.832))])],1);T_=cv2.GaussianBlur(cv2.erode(tr,np.ones((3,3),'u1')).astype('f4'),(0,0),1.2)*np.clip((df-9)/14+(Y>.80),0,1);T_=cv2.morphologyEx(T_,cv2.MORPH_CLOSE,np.ones((9,9)))[...,None]
lay=np.dstack([f*al[...,None],al]).astype('f4');ax,ay=CX,GY*H
ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def frame(t):
    s=.21+.79*ez((t-1.05)/1.75)**1.1+(.02*np.exp(-(t-2.8)/.18)*np.sin((t-2.8)*24) if t>2.8 else 0)+.006*max(0,t-2.8);M=np.float32([[s,0,ax*(1-s)],[0,s,ay*(1-s)]]);src=lay if s>.7 else cv2.GaussianBlur(lay,(0,0),.42/s);l=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LINEAR if s>.5 else cv2.INTER_AREA)
    shd=np.exp(-((xx-ax)/(.36*W*s+30))**2-((yy-ay)/(14+16*s))**2)[...,None]*.42;o=P*(1-shd);o=o*(1-l[...,3:])+l[...,:3];o=o*(1-T_)+f*T_;return np.clip(o,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','grow.mp4'],stdin=subprocess.PIPE)
    for i in range(124):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

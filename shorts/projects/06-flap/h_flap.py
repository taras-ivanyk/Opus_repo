"""the man with wings: flap = he runs to the edge and beats his wings, span = how wide they would have to be, heavy = giant wooden wings that cannot be lifted.  wings.py flap|span|heavy [seconds ... preview]"""
import os,sys;mode=sys.argv[1];A_=sys.argv[2:];sys.argv=['x','glide','0'];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(3);SEC=dict(flap=3.0,weak=1.7,span=3.4,heavy=2.15)[mode];G='photos/'
def poly(P,s=1.):m=np.zeros((H,W),'u1');cv2.fillPoly(m,[np.int32(P)],255,cv2.LINE_AA);return cv2.GaussianBlur(m.astype('f4')/255,(0,0),s)
def lay(im,a):                                               # premultiplied, edge colour from inside
    a=np.clip((cv2.GaussianBlur(a,(0,0),.8)-.35)/.5,0,1);k=(a>.97).astype('f4');c=im.astype('f4');ci=cv2.GaussianBlur(c*k[...,None],(0,0),3)/(cv2.GaussianBlur(k,(0,0),3)[...,None]+1e-3);e=(1-k)[...,None]*(cv2.GaussianBlur(k,(0,0),3)>.02)[...,None];c=c*(1-e*.8)+ci*e*.8;return np.dstack([c*a[...,None],a]).astype('f4')
def turn(L,px,py,ang,lag=0.,t=0.,s=1.,ox=0.,oy=0.,f=None):   # turn a wing about its shoulder; the tip comes a little later (f = angle as a function of time)
    X,Y=(gx-ox-px)/s,(gy-oy-py)/s;r=np.hypot(X,Y);th=np.deg2rad(f(t-lag*r) if f is not None else ang);c,n=np.cos(th),np.sin(th);return cv2.remap(L,(px+c*X+n*Y).astype('f4'),(py-n*X+c*Y).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
over=lambda o,L:o*(1-L[...,3:])+L[...,:3]
def cam(o,z,cx,cy):return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
def photo(f,s,ox,oy):                                        # a photo of 1080x1890 (any size on disk) drawn at scale s, its corner at ox,oy
    u=cv2.imread(f);w,h=int(round(1080*s)),int(round(1890*s));r=cv2.resize(u,(w,h),interpolation=cv2.INTER_AREA if w<u.shape[1] else cv2.INTER_CUBIC);M=np.float32([[1,0,ox],[0,1,oy]]);return cv2.warpAffine(r,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
if mode in('flap','weak'):
    k=1920/1890.;Z,CX,CY=(1.55,556,930) if mode=='weak' else (1.,540,905);S_=k*Z;OX,OY=(-8-CX)*Z+540,-CY*Z+905;PT=lambda P:[(x*S_+OX,y*S_+OY) for x,y in P]
    im=photo(G+('up_06/f1a4.png' if mode=='weak' else 'up_06/f1a.png'),S_,OX,OY);a=photo(G+'cut_06/f1a.png',S_,OX,OY).max(2).astype('f4')/255       # arm and wing are one piece: he moves the wings with his own arms
    wl=poly(PT([(0,480),(100,480),(330,640),(450,790),(474,826),(480,840),(482,858),(486,880),(490,902),(492,925),(484,944),(474,952),(466,968),(430,968),(400,962),(300,925),(180,860),(0,780)]))*a;wr=poly(PT([(1080,480),(980,480),(760,650),(660,785),(633,826),(640,838),(645,852),(656,865),(661,880),(666,892),(682,903),(664,914),(642,913),(640,925),(648,945),(657,960),(676,961),(724,946),(800,930),(1080,780)]))*a;man=np.clip(a-np.maximum(wl,wr),0,1)
    n_,l_,st_,_=cv2.connectedComponentsWithStats((man>.3).astype('u1'));keep=cv2.GaussianBlur(np.isin(l_,[i for i in range(1,n_) if st_[i,4]>.02*st_[1:,4].max()]).astype('f4'),(0,0),2)>.02;man=man*keep
    arm=np.maximum(poly(PT([(478,829),(462,842),(456,890),(464,936),(482,948),(494,930),(488,880)]),2),poly(PT([(632,829),(652,846),(668,888),(664,930),(652,944),(638,925),(638,870)]),2));shirt=np.float32([112,96,72]);gr=cv2.GaussianBlur(rn.normal(0,1,(H,W)).astype('f4'),(0,0),1.2)*9;im_=im.astype('f4')*(1-arm*(1-man))[...,None]+(shirt*(.72+gr[...,None]/255))*(arm*(1-man))[...,None];MI=lay(np.clip(im_,0,255),np.maximum(man,arm))
    WL,WR=lay(im,wl),lay(im,wr);SL,SR=PT([(477,848)])[0],PT([(641,848)])[0];FY=1440*S_+OY;SH=PT([(482,1437),(611,1446)])
    P=photo(G+('up_06/f1p4.png' if mode=='weak' else 'up_06/f1p.png'),S_,OX,OY).astype('f4');sea=cv2.GaussianBlur(((P[...,0]>P[...,2]+10)&(P[...,0]>P[...,1]-4)&(gy>655*S_+OY)).astype('f4'),(0,0),3);sea=np.clip(cv2.GaussianBlur(cv2.erode(sea,np.ones((9,9),'u1')),(0,0),5)*1.2,0,1)
    dp=np.clip((gy-(655*S_+OY))/(700*S_),0,1)
    def water(t):k=sea*(1.2+7*dp)*Z;return (k*(np.sin(gy/(13+30*dp)+t*2.3)+.6*np.sin(gx/41.+gy/23.-t*1.7))).astype('f4'),(k*.55*np.sin(gx/33.+gy/(9+20*dp)+t*2.9)).astype('f4')
    def feet(o,d=0.):S=sum(np.exp(-((gx-x-6*Z)/(40*Z))**2-((gy-y-3*Z)/(8*Z))**2) for x,y in SH).clip(0,1)*.50;return o*(1-S[...,None])
if mode=='flap':
    w_=2*np.pi*2.5
    hf=lambda t:(19.+3*np.sin(t*2.3))*np.sin(w_*t+2.6)-4.0
    def frame(t):
        lift=.0135*max(0.,np.sin(w_*t+3.4));wx,wy=wind(W,H,t,1);q=np.clip((gy-1150)/500,0,1)*4;ax,ay=water(t);o=feet(cv2.remap(P,(gx-wx*q-ax).astype('f4'),(gy-wy*q*.4-ay).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101))
        up=lambda y:FY+(y-FY)/(1+lift);M=cv2.remap(MI,gx,up(gy).astype('f4'),cv2.INTER_LINEAR);o=over(o,M);dy=(SL[1]-FY)*lift
        for L,X,sg in((WL,SL,1),(WR,SR,-1)):o=over(o,turn(L,X[0],X[1],0,lag=.00026,t=t,oy=dy,f=(lambda v,sg=sg:sg*hf(v))))
        z=1.0+.022*t;return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,.52*W*(1-z)],[0,z,.55*H*(1-z)+34]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
if mode=='weak':                                            # close view of his back: he pulls, arms and wings come up a little, tremble and sink
    fk=np.clip((1235*S_+OY-gy)/(120*Z),0,1)[...,None];P=cv2.GaussianBlur(P,(0,0),3)*fk+P*(1-fk);P0=P
    hf=lambda t:-19+15*np.clip((t-.10)/.45,0,1)**.8*(1-np.clip((t-.78)/.45,0,1)**1.5)+.85*np.sin(t*52)*((t>.12)&(t<.98))
    def frame(t):
        ax,ay=water(t);o=over(feet(cv2.remap(P0,(gx-ax).astype('f4'),(gy-ay).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)),MI)
        for L,X,sg in((WL,SL,1),(WR,SR,-1)):o=over(o,turn(L,X[0],X[1],0,lag=.00013,t=t,f=(lambda v,sg=sg:sg*hf(v))))
        return cam(o,1.0+.03*t,.5*W,905+3*np.sin(t*50)*(.12<t<.95))
if mode in('span','heavy'):                                 # 25 m: his real size against the wings; the camera pulls back, ground, hills and man together
    ph=cv2.resize(cv2.imread('EC87-0014-8_orig.jpg'),(2400,1920),interpolation=cv2.INTER_AREA).astype('f4');src=open('fly.py').read();blk=src[src.index("    ph=cv2.resize("):src.index("    def shade(")];exec('if 1:\n'+blk)
    GX,GY=gx.copy(),gy.copy();FX,FY0,HOR,FEET=540.,1190.,1190.,1238.;SM=.1014;big=photo(G+'up_06/f1s4.png',2.844,0,0) if 0 else None
    u4=cv2.imread(G+'up_06/f1s4.png');u4=cv2.resize(u4,(3072,5376));q4=3072/1080.;pt=lambda P:[(x*q4,y*q4) for x,y in P]            # full size photo: 2.84 layer pixels for one of 1080x1890
    a4=cv2.resize(cv2.imread(G+'cut_06/f1s.png').max(2),(3072,5376),interpolation=cv2.INTER_CUBIC).astype('f4')/255;h4,w4=a4.shape
    def poly4(P,sg=2.5):m=np.zeros((h4,w4),'u1');cv2.fillPoly(m,[np.int32(pt(P))],255,cv2.LINE_AA);return cv2.GaussianBlur(m.astype('f4')/255,(0,0),sg)
    wl=poly4([(0,500),(100,500),(320,650),(440,770),(472,827),(481,850),(484,880),(490,905),(491,930),(484,945),(470,966),(430,966),(400,963),(300,925),(180,860),(0,780)])*a4;wr=poly4([(1080,500),(980,500),(760,650),(660,780),(636,827),(641,848),(656,872),(664,888),(676,904),(668,912),(640,916),(641,930),(650,948),(662,964),(690,964),(712,952),(730,942),(800,930),(1080,780)])*a4
    man=np.clip(a4-np.maximum(wl,wr),0,1);n_,l_,st_,_=cv2.connectedComponentsWithStats((man>.3).astype('u1'));man=man*(cv2.GaussianBlur(np.isin(l_,[i for i in range(1,n_) if st_[i,4]>.012*st_[1:,4].max()]).astype('f4'),(0,0),4)>.02)
    def lay4(m):                                              # premultiplied, only as big as needed
        ys,xs=np.where(m>.02);y0,y1,x0,x1=max(0,ys.min()-6),ys.max()+7,max(0,xs.min()-6),xs.max()+7;c=u4[y0:y1,x0:x1].astype('f4');m=np.clip((m[y0:y1,x0:x1]-.3)/.5,0,1);return np.dstack([c*m[...,None],m]),x0,y0
    ua=cv2.imread(G+'up_06/f1a4.png');aa=cv2.resize(cv2.imread(G+'cut_06/f1a.png').max(2),(3072,5376),interpolation=cv2.INTER_CUBIC).astype('f4')/255          # the photo with his arms in the wings: body and, while they are small, the wings
    wla=poly4([(0,480),(100,480),(330,640),(450,790),(474,826),(480,840),(482,858),(486,880),(490,902),(492,925),(484,944),(474,952),(466,968),(430,968),(400,962),(300,925),(180,860),(0,780)])*aa;wra=poly4([(1080,480),(980,480),(760,650),(660,785),(633,826),(640,838),(645,852),(656,865),(661,880),(666,892),(682,903),(664,914),(642,913),(640,925),(648,945),(657,960),(676,961),(724,946),(800,930),(1080,780)])*aa
    ma=np.clip(aa-np.maximum(wla,wra),0,1);n_,l_,st_,_=cv2.connectedComponentsWithStats((ma>.3).astype('u1'));ma=ma*(cv2.GaussianBlur((l_==1+int(np.argmax(st_[1:,4]))).astype('f4'),(0,0),4)>.02);us,u4=u4,ua;MI,WA,WB=lay4(ma),lay4(wla),lay4(wra);u4=us;WL,WR=lay4(wl),lay4(wr);SL,SR=(474*q4,850*q4),(640*q4,850*q4);MF=(551*q4,1440*q4);HS=(1430-850)*q4
    def pyr(L):                                               # smaller copies, so that a far wing does not flicker
        o=[(L[0],1.)];
        while o[-1][1]>.04:o.append((cv2.resize(o[-1][0],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),o[-1][1]*.5))
        return o
    PY_={k:(pyr(v),v[1],v[2]) for k,v in dict(M=MI,L=WL,R=WR,A=WA,B=WB).items()}
    def draw(o,k,P,at,A,op=1.):                          # layer k, its point P (photo pixels) lands at `at`, A = 2x2 matrix photo pixel -> frame pixel
        pr,x0,y0=PY_[k];sc=np.sqrt(abs(np.linalg.det(A)));lv=min(len(pr)-1,max(0,int(np.floor(np.log2(1/max(sc,1e-3))+.35))));I,f=pr[lv];B=A/f;M=np.float32([[B[0,0],B[0,1],0],[B[1,0],B[1,1],0]]);off=np.array(at)-A@(np.array(P)-np.array([x0,y0]));M[:,2]=off;q=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR)*op
        return o*(1-q[...,3:])+q[...,:3]
    AX=np.deg2rad(33.)
    def wing(sx,sy,rot,sg):                                  # long and slender: sx along the wing, sy across it; rot lifts the tip
        ax=-(np.pi-AX) if sg<0 else -AX;c,n=np.cos(ax),np.sin(ax);R0=np.array([[c,-n],[n,c]]);th=np.deg2rad(rot)*(1 if sg<0 else -1);Rt=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]);return Rt@R0@np.diag([sx,sy])@R0.T/q4
    def ground(t,z,v=0.):                                    # lake(), seen through a lens that zooms by z about FX,FY0
        global gx,gy
        sv=gx,gy;gx,gy=(FX+(GX-FX)/z).astype('f4'),(FY0+(GY-FY0)/z).astype('f4')
        try:o=lake(0,.62,300,HOR,v,-600)
        finally:gx,gy=sv
        return cv2.GaussianBlur(o,(0,0),max(.01,.35*(z-1)))
    def scene(t,z,sx,sy,rot,lift=0.,sink=0.,dx=0.,dy=0.,arms=0.):
        o=ground(t,z);X=lambda x,y:np.array([FX+(x-FX)*z+dx,FY0+(y-FY0)*z+dy]);S=np.exp(-((GX-FX-dx)/(470*sx/1.0*z))**2-((GY-X(0,FEET)[1]-5)/(9+9*sy*z))**2)*.40+np.exp(-((GX-FX-dx)/(26*z))**2-((GY-X(0,FEET)[1]-2)/(5*z))**2)*.35;o=o*(1-np.clip(S,0,.6)[...,None]);sh=FEET-HS/q4*SM+sink
        for k,ka,P,sg in(('L','A',SL,-1),('R','B',SR,1)):
            if arms<1:o=draw(o,k,P,X(FX+(P[0]-MF[0])/q4*SM,sh),wing(sx*z,sy*z,rot,sg))
            if arms>0:o=draw(o,ka,P,X(FX+(P[0]-MF[0])/q4*SM,sh),wing(sx*z,sy*z,rot,sg),arms)
        return draw(o,'M',MF,X(FX,FEET),np.diag([SM*z,SM*z*(1-lift)])/q4)
if mode=='span':
    def frame(t):
        u=np.clip((t-.45)/1.65,0,1);u=u*u*(3-2*u);z=4.6*(1/4.6)**u;g=np.clip((t-.35)/1.9,0,1);g=g*g*(3-2*g);sx=SM*(1.06/SM)**g;sy=SM*(.47/SM)**g;return np.clip(scene(t,z,sx,sy,4*np.sin(t*4.4)*(1-g)-5*g+1.6*np.sin(t*4)*g,arms=float(np.clip(1-(g-.02)/.10,0,1))),0,255).astype('u1')
if mode=='heavy':                                            # he pulls with all his strength, the tips come up a little, tremble and fall into the dust
    gn=[cv2.GaussianBlur(rn.normal(0,1,(H//4,W//4)).astype('f4'),(0,0),s_)*s_*2.2 for s_ in(5,11,24)];gn=cv2.resize(sum(gn)/3,(W,H),interpolation=cv2.INTER_CUBIC)
    def frame(t):
        z=2.35+.05*t;T1=1.18;up=np.clip((t-.22)/.62,0,1)**1.3*(1-np.clip((t-T1+.10)/.12,0,1)**2);b=(np.exp(-(t-T1)/.12)*np.sin((t-T1)*34)*1.1 if t>T1 else 0);tr=.28*np.sin(t*49)*((t>.25)&(t<T1-.05));kick=np.exp(-(t-T1)/.10)*np.sin((t-T1)*60) if t>T1 else 0
        o=scene(t,z,1.06,.47,-13+7.0*up+b+tr,lift=.012*up*np.sin(t*49)-.02*up,dx=5*kick,dy=9*kick)
        if t>T1-.02:                                         # dust
            v=t-T1+.02;ry=FY0+(FEET-FY0)*z;f_=np.clip(1-np.abs(GY-ry+(26+70*v)*.8)/((22+95*v)*1.6),0,1)*(.35+.65*np.clip(np.abs(GX-540)/190,0,1));n_=np.clip(.5+.55*cv2.remap(gn,((GX-540)/(1+.5*v)+540).astype('f4'),(GY+60*v).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,1.3);D=np.clip(f_*n_*1.25*np.exp(-v/.85)*min(1,v/.05),0,.85)[...,None];o=o*(1-D)+np.float32([150,186,212])*D
        return np.clip(o,0,255).astype('u1')
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','h_'+mode+'.mp4'],stdin=subprocess.PIPE)
    for n in range(int(SEC*24)+1):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

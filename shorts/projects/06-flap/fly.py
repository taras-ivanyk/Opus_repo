"""the real aircraft (NASA photos, cut out) in flight.  fly.py glide|cab|desert|open|wide|ter|sun [seconds ... preview]
glide, cab, desert: the Light Eagle over the dry lake where the photo was taken; open, wide, ter, sun: Daedalus with a faceless silhouette in the cabin over real sea footage"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
mode=sys.argv[1];A_=sys.argv[2:];SEC=dict(glide=2.7,cab=2.9,desert=2.8,open=2.8,wide=2.4,ter=2.5,sun=3.6,engine=2.6,fly88=3.0,shadow=2.6)[mode]
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(7)
def bgra(f):x=cv2.imread(f,-1).astype('f4');a=x[...,3:]/255;return np.dstack([x[...,:3]*a,a])
EAG=mode in('glide','cab','desert');PL=bgra('eag.png' if EAG else 'dae.png');PR=bgra('eag_prop.png' if EAG else 'dae_prop.png');HUB=(1913,850,113,280) if EAG else (1711,1087,111,237);CX0,CY0=(1450,900) if EAG else (1350,1090)
LAKE=EAG or mode in('fly88','shadow')
if EAG:                                                      # the pilot of 1987 stays a passer-by: his face is only a soft shape behind the foil
    f_=np.exp(-(((np.mgrid[0:PL.shape[0],0:PL.shape[1]][1]-1579)/27.)**2+((np.mgrid[0:PL.shape[0],0:PL.shape[1]][0]-1030)/24.)**2)**2).astype('f4')[...,None];PL=PL*(1-f_)+cv2.GaussianBlur(PL,(0,0),3.2)*np.float32([.50,.46,.44,1])*f_
CAB=None if EAG else cv2.imread('dae_cab.png',0).astype('f4')/255
def rider(c,t):                                              # a faceless dark shape behind the foil, its legs turn the pedals (real proportions, 87 turns a minute)
    S=6;X0,Y0=1380,1180;L=np.zeros((160*S,240*S),'u1');P=lambda q:np.array([(q[0]-X0)*S,(q[1]-Y0)*S])
    def limb(a,b,w0,w1):
        a,b=P(a),P(b);d=b-a;n=np.array([-d[1],d[0]])/np.hypot(*d);cv2.fillPoly(L,[np.round(np.array([a+n*w0*S/2,b+n*w1*S/2,b-n*w1*S/2,a-n*w0*S/2])).astype('i4')],255,cv2.LINE_AA)
        for p,w in((a,w0),(b,w1)):cv2.circle(L,tuple(int(round(v)) for v in p),int(round(w*S/2)),255,-1,cv2.LINE_AA)
    cv2.ellipse(L,tuple(int(v) for v in P((1450,1221))),(int(9.8*S),int(12.2*S)),14,0,360,255,-1,cv2.LINE_AA);limb((1446,1211),(1462,1216),5,3.2);limb((1457,1224),(1461,1226),6,4);limb((1447,1229),(1444,1243),11,15);limb((1441,1247),(1452,1262),19,25);limb((1450,1258),(1468,1288),25,25);limb((1446,1249),(1480,1270),11.5,8.5);limb((1480,1270),(1515,1260),8.5,6);limb((1515,1260),(1521,1257),7,6)
    hip=np.array([1477,1289.]);ph=t*2*np.pi*1.45;C=np.array([1556,1276.]);cv2.circle(L,tuple(int(v) for v in P(C)),int(6.5*S),255,2*S,cv2.LINE_AA)
    for k in(0,np.pi):
        f=C+12.5*np.array([np.cos(ph+k),np.sin(ph+k)]);an_=f+np.array([-6.5,1.5]);d=an_-hip;l=np.hypot(*d);a,b=43.,39.;q=np.arccos(np.clip((a*a+l*l-b*b)/(2*a*l),-1,1));an=np.arctan2(d[1],d[0])-q;kn=hip+a*np.array([np.cos(an),np.sin(an)]);limb(hip,kn,17,11.5);limb(kn,an_,11,6.5);limb(an_,f+np.array([5,-5.5]),6.5,5);limb(C,f,2.6,2.6)
    s_=cv2.resize(L,(240,160),interpolation=cv2.INTER_AREA).astype('f4')/255;m=np.zeros(c.shape[:2],'f4');m[Y0:Y0+160,X0:X0+240]=s_;a=(cv2.GaussianBlur(m,(0,0),RB)*CAB*RD)[...,None];o=c.copy();o[...,:3]=c[...,:3]*(1-a)+np.array([50,42,38],'f4')*a*c[...,3:];return o
def rider2(t,S=8):                                           # the same faceless rider for the close shot: smooth outline, helmet, seat, shoes; returns the shape in the pixels of the photo at S times the size
    X0,Y0=1380,1180;w,h=240,160;P=lambda q:np.array([(q[0]-X0)*S,(q[1]-Y0)*S],'f4');B=np.zeros((h*S,w*S),'u1');T=np.zeros_like(B)
    def limb(a,b,w0,w1,L=B):
        a,b=P(a),P(b);d=b-a;n=np.array([-d[1],d[0]])/max(1e-3,np.hypot(*d));cv2.fillPoly(L,[np.round(np.array([a+n*w0*S/2,b+n*w1*S/2,b-n*w1*S/2,a-n*w0*S/2])).astype('i4')],255,cv2.LINE_AA)
        for p,w_ in((a,w0),(b,w1)):cv2.circle(L,tuple(int(round(v)) for v in p),int(round(w_*S/2)),255,-1,cv2.LINE_AA)
    def poly(Q,L=B):cv2.fillPoly(L,[np.round(np.array([P(q) for q in Q])).astype('i4')],255,cv2.LINE_AA)
    def ell(c,ax,an,L=B):cv2.ellipse(L,tuple(int(v) for v in P(c)),(int(ax[0]*S),int(ax[1]*S)),an,0,360,255,-1,cv2.LINE_AA)
    nod=.5*np.sin(t*2*np.pi*1.45);ell((1450+nod,1222),(9.0,11.2),12);poly([(1457+nod,1217),(1462.6+nod,1224.5),(1458+nod,1226),(1459+nod,1231),(1451+nod,1234)]);limb((1447+nod,1229),(1447,1243),9.5,12)
    poly([(1438,1243),(1447,1239),(1456,1242),(1465,1254),(1477,1268),(1486,1282),(1488,1297),(1470,1300),(1457,1290),(1446,1272),(1439,1256)]);limb((1453,1248),(1474,1265.5),10.5,8);limb((1474,1265.5),(1501,1251),7.6,5.2);ell((1503.5,1249.6),(4.2,3.6),-25)
    hip=np.array([1478,1290.]);ph=t*2*np.pi*1.45;C=np.array([1556,1276.])
    for k in(0,np.pi):
        f=C+12.5*np.array([np.cos(ph+k),np.sin(ph+k)]);an_=f+np.array([-7.,2.5]);d=an_-hip;l=np.hypot(*d);a,b=43.,39.;q=np.arccos(np.clip((a*a+l*l-b*b)/(2*a*l),-1,1));an=np.arctan2(d[1],d[0])-q;kn=hip+a*np.array([np.cos(an),np.sin(an)]);limb(hip,kn,18,12.2);mid=kn+(an_-kn)*.38;limb(kn,mid,11.2,11.6);limb(mid,an_,11.4,6.4);poly([an_+(-4,3.5),an_+(1.5,6),f+(3.2,2),f+(4.6,-8),f+(1.2,-11),f+(-3,-7),an_+(-2.5,-3)]);limb(C,f,2.2,2.2,T)
    G_=cv2.GaussianBlur(B.astype('f4')/255,(0,0),1.5*S);B2=np.clip((G_-.46)/.08,0,1)                    # smooth union: round joints instead of a stick figure
    hel=np.zeros_like(B);poly([(1438.6+nod,1221),(1438.2+nod,1215),(1440.5+nod,1209.5),(1445+nod,1206.3),(1451+nod,1205.8),(1456.5+nod,1208.5),(1460+nod,1213.2),(1464.5+nod,1216.6),(1460+nod,1217.6),(1450+nod,1217),(1444+nod,1219.5)],hel);hel=(np.clip((cv2.GaussianBlur(hel.astype('f4')/255,(0,0),.9*S)-.42)/.12,0,1)*255).astype('u1')
    cv2.circle(T,tuple(int(v) for v in P(C)),int(7.5*S),255,int(1.3*S),cv2.LINE_AA)
    for q in np.arange(6)*np.pi/3+ph:cv2.line(T,tuple(int(v) for v in P(C)),tuple(int(v) for v in P(C+7.5*np.array([np.cos(q),np.sin(q)]))),255,int(.7*S),cv2.LINE_AA)
    limb((1432.5,1240),(1436,1258),2.6,2.6,T);limb((1436,1258),(1455,1294),2.6,2.6,T);limb((1455,1294),(1476,1303),2.6,2.6,T);limb((1431,1243.5),(1558,1236),1.5,1.5,T);limb((1505.5,1239),(1504,1257),2.2,2.2,T);limb((1470,1200),(1590,1262),3.0,3.0,T)
    return np.maximum(np.maximum(B2,hel.astype('f4')/255),T.astype('f4')/255),X0,Y0,S
RD,RB=(.80,1.0) if mode!='engine' else (.0,2.3)
def aircraft(t,s,x,y,rot=0,rps=1.75,flex=7,flip=False,tint=(1,1,1),haze=0,dark=1.,blur=0):
    """BGRA layer in the frame; (x,y) = where the cabin is; the propeller is turned about its hub, the wing gives a little"""
    P=PL if CAB is None else rider(PL,t)
    if flex:
        h,w=P.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype('f4');base=(870 if EAG else 1080);k=np.clip((base-yy)/(430 if EAG else 700),0,1)**2;P=cv2.remap(P,xx,yy-(flex*k*np.sin(t*2*np.pi*.55)).astype('f4'),cv2.INTER_LINEAR)
    R=cv2.getRotationMatrix2D((CX0,CY0),rot,s);R[:,2]+=np.array([x-CX0,y-CY0]);F=np.diag([-1.,1.,1.]) if flip else np.eye(3)
    if flip:F[0,2]=2*x
    M=(F@np.vstack([R,[0,0,1]]))[:2].astype('f4');src=cv2.GaussianBlur(P,(0,0),max(.01,.40/s-.35)) if s<.7 else P;L=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LINEAR);B=np.zeros((H,W,4),'f4');n=6;hx,hy,px,py=HUB
    for j in range(n):                                       # propeller: seen from the side the disc is a narrow ellipse
        th=2*np.pi*rps*(t+j/n*.6/24)+.35;c_,s_=np.cos(th),np.sin(th);Q=np.float32([[1,.085*s_*np.sign(c_),hx-px-.085*s_*np.sign(c_)*py],[0,abs(c_) if abs(c_)>.04 else .04,hy-py*max(abs(c_),.04)],[0,0,1]]);T=(F@np.vstack([R,[0,0,1]])@Q)[:2].astype('f4');B+=cv2.warpAffine(PR,T,(W,H),flags=cv2.INTER_LINEAR)/n
    if rps==0:B=cv2.warpAffine(PR,(F@np.vstack([R,[0,0,1]])@np.float32([[1,0,hx-px],[0,1,hy-py],[0,0,1]]))[:2].astype('f4'),(W,H),flags=cv2.INTER_LINEAR)
    O=L*(1-B[...,3:])+B;O[...,:3]=O[...,:3]*np.array(tint,'f4')*dark+O[...,3:]*haze
    return cv2.GaussianBlur(O,(0,0),blur) if blur else O
def over(o,L):return o*(1-L[...,3:])+L[...,:3]
def clip(f):
    c=cv2.VideoCapture(f);F=[]
    while 1:
        ok,x=c.read()
        if not ok:break
        F.append(x)
    return F
def reflection(o,L,wy,k=.35,b=(3,16)):                       # soft broken mirror image on the water below the line wy
    m=cv2.warpAffine(L,np.float32([[1,0,0],[0,-.55,wy*1.55]]),(W,H));m=cv2.GaussianBlur(m,(0,0),sigmaX=b[0],sigmaY=b[1]);w=np.clip((gy-wy)/20,0,1)*k*(.7+.3*np.sin(gy/7.+gx/60.));return o*(1-(m[...,3]*w)[...,None])+(m[...,:3]*.7)*w[...,None]
if LAKE:
    ph=cv2.resize(cv2.imread('EC87-0014-8_orig.jpg'),(2400,1920),interpolation=cv2.INTER_AREA).astype('f4');row=np.median(np.concatenate([ph[:,20:330],ph[:,2150:2390]],1),1);row=cv2.GaussianBlur(row[:,None],(0,0),sigmaX=.1,sigmaY=6)[:,0]          # clean sky, hills and lake of the same photo
    SK=ph.copy();kk=np.clip((np.arange(1920)-1196)/44,0,1)[:,None,None];kk=kk*kk*(3-2*kk);cn=np.arange(2400)[None,:,None]/2400.;L0=cv2.GaussianBlur(ph[:,20:330].mean(1)[:,None],(0,0),sigmaX=.1,sigmaY=6);R0=cv2.GaussianBlur(ph[:,2150:2390].mean(1)[:,None],(0,0),sigmaX=.1,sigmaY=6);SM=L0*(1-cn)+R0*cn+rn.normal(0,2.2,(1920,2400,1));SK=SM*(1-kk)+ph*kk;gl=ph[1400:1920];med=cv2.GaussianBlur(np.median(gl,1)[:,None],(0,0),sigmaX=.1,sigmaY=5);shw=np.clip((med.mean(2)-gl.mean(2)-16)/40,0,1);SHW=np.zeros((1920,2400),'f4');SHW[1400:1920]=cv2.GaussianBlur(shw,(0,0),1.6);shw=np.clip(cv2.GaussianBlur(cv2.dilate(shw,np.ones((15,15),'u1')),(0,0),3)*1.6,0,1);gl=gl*(1-shw[...,None])+(med+rn.normal(0,4,gl.shape[:2]+(1,)))*shw[...,None];SK[1400:1920]=gl
    if mode=='fly88':                                        # a thin dark line on the far ground ends in the middle of the picture: taken out
        a_,b_=SK[1452:1460].mean(0,keepdims=True),SK[1496:1504].mean(0,keepdims=True);w_=np.linspace(0,1,34)[:,None,None];q_=np.sin(np.linspace(0,np.pi,34))[:,None,None]**.4;fill=a_*(1-w_)+b_*w_+cv2.GaussianBlur(rn.normal(0,1,(34,2400)).astype('f4'),(0,0),sigmaX=5,sigmaY=.8)[...,None]*9;SK[1461:1495]=SK[1461:1495]*(1-q_)+fill*q_
    def lake(t,z,x0,yh,v,g0=None,tri=False):                                   # yh = where the edge of the lake is in the frame, z = scale of the sky and the hills, v = speed of the ground in the foreground
        o=np.zeros((H,W,3),'f4');u=(gx/z+x0+v*.02*t)%2399;w=1400+(gy-yh)/z;far=cv2.remap(SK,u.astype('f4'),np.clip(np.abs(w),0,1919).astype('f4'),cv2.INTER_LINEAR);d=np.clip((gy-yh)/(H-yh),0,1);gw=1402+505*d**.72;gu=(540+(gx-540)/(z*(1+2.6*d))+(x0 if g0 is None else g0)+v*t*(.05+.95*d)+600);gu=1425+np.abs((gu%1500)-750) if tri else np.abs((gu%4796)-2398);near=cv2.remap(SK,gu.astype('f4'),gw.astype('f4'),cv2.INTER_LINEAR);tp=np.clip((8-w)/8,0,1)[...,None];cx_=(u/2400.)[...,None];far=far*(1-tp)+(L0[2]*(1-cx_)+R0[2]*cx_+rn.normal(0,1.6,(H,W,1)))*tp;k=np.clip((gy-yh)/3,0,1)[...,None];return far*(1-k)+near*k
    def shade(o,x,yh):                                       # its real shadow, taken from the photo, travels with it over the moving ground
        d=np.clip((gy-yh)/(H-yh),0,1);m=cv2.remap(SHW,((gx-x)/.60+1450+260).astype('f4'),(1402+505*d**.72).astype('f4'),cv2.INTER_LINEAR);return o*(1-(m*.46*(gy>yh+4))[...,None])
if mode=='shadow':
    NEAR=cv2.imread('EC87-0014-8_orig.jpg').astype('f4');h_=NEAR.shape[0];s_=h_/1920.;NEAR=NEAR[int(1496*s_):int(1902*s_),int(1420*s_):int(1985*s_)];lo=cv2.GaussianBlur(NEAR,(0,0),50);NEAR=(NEAR-lo)*1.3+NEAR.mean((0,1))
if mode=='open':C=clip('low.mp4')
if mode=='wide':C=[cv2.resize(x,(3413,1920),interpolation=cv2.INTER_AREA) for x in clip('sea.mp4')]
if mode=='ter':
    C=clip('ter.mp4');G=[cv2.cvtColor(cv2.resize(x,(540,960)),cv2.COLOR_BGR2GRAY) for x in C];off=[0.]
    for a,b in zip(G[45:125],G[46:126]):p=cv2.goodFeaturesToTrack(a[300:560],300,.01,7);q,st,_=cv2.calcOpticalFlowPyrLK(a[300:560],b[300:560],p,None,winSize=(25,25));off.append(off[-1]+2*float(np.median((q-p)[st[:,0]==1][:,0,0])))
if mode in('sun','engine'):C=clip('sunset.mp4')
def cam(o,z,cx,cy):return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
def frame(t):
    bob=9*np.sin(t*2.0)+4*np.sin(t*3.7+1)
    if mode in('glide','desert'):
        v=260 if mode=='glide' else 620;x,y,s=690,(840 if mode=='glide' else 930-60*np.clip(t/2.4,0,1))+bob,.60;o=lake(t,.62,300,1190,v);o=shade(o,x,1190);return cam(over(o,aircraft(t,s,x,y,rot=.8*np.sin(t*1.3)+(1.2 if mode=='desert' else 0),rps=0 if mode=='glide' else 1.75,flex=10)),1+.025*t,.5*W,.45*H)
    if mode=='cab':
        s=1.16;o=lake(t,1.0,520,1500,900);return cam(over(o,aircraft(t,s,300,930+bob*.8,rot=.5*np.sin(t*1.4),flex=5)),1+.03*t,.62*W,.50*H)
    if mode=='fly88':                                        # Daedalus 88 lifts off over the same lake, near the camera
        u=np.clip(t/3,0,1);s=.54+.14*u;x,y=330+230*u,1060-70*u*u*(3-2*u)+bob*.6;o=lake(t,.62,300,1190,500,-600,True);o=shade(o,x+190,1190);return cam(over(o,aircraft(t,s,x,y,rot=-2.2+2.6*u+.5*np.sin(t*1.5),flex=9,tint=(1.02,1.0,.98))),1+.02*t,.5*W,.45*H)
    if mode=='open':
        f=C[min(len(C)-1,int(t*24)+2)].astype('f4');z=1920/1080;yh0=np.interp(t,[0,.5,1,1.5,2,2.5,3],[400,402,312,240,235,240,250]);yh=690.;d=np.clip((gy-yh)/(H-yh),0,1);sy=np.where(gy>yh,yh0+(1079-yh0)*d,yh0-(yh-gy)/z);sx=(gx/z+90+330*t*d**1.1);o=cv2.remap(f,sx.astype('f4'),np.clip(sy,0,1079).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);top=np.clip((2-sy)/6,0,1);o=o*(1-top[...,None])+(cv2.GaussianBlur(o[int((sy<3).any(1).sum())+4][None],(0,0),sigmaX=70,sigmaY=.1).repeat(H,0)+rn.normal(0,1.5,(H,W,1)))*top[...,None]
        L=aircraft(t,.80,600,960+bob*1.2,rot=.9*np.sin(t*1.2)+.6,flex=10,tint=(.98,.95,.93),haze=10);o=reflection(o,L,1190,.42,(4,20));return cam(over(o,L),1+.03*t,.5*W,.5*H)
    if mode=='shadow':                                       # its shadow runs over the lake bed: the plan of Daedalus 88 at its real proportions (span 34 m, length 8.8 m)
        n1,n0=NEAR.shape[1]-1,NEAR.shape[0]-1;til=lambda z,ox,oy,fl:cv2.remap(NEAR,np.abs(((fl*(gx+900*t)/z+ox)%(2*n1))-n1).astype('f4'),np.abs(((gy/z+oy)%(2*n0))-n0).astype('f4'),cv2.INTER_LINEAR);gv=til(1.45,0,0,1)*.5+til(1.8,310,205,-1)*.5;mu=NEAR.mean((0,1));gv=mu+(gv-mu)*1.45;gv=cv2.blur(gv,(19,1))*(1.10-.16*(gy/H))[...,None]                    # two different pieces of the real ground, so that nothing repeats
        x,y=430+90*t,1010+10*np.sin(t*1.9);an=np.deg2rad(9+1.2*np.sin(t*1.1));c_,s_=np.cos(an),np.sin(an);k_=57.;M=np.float32([[c_*k_,(-s_+.16)*k_,x],[s_*k_,c_*k_,y]])/1.;Q=lambda P:np.int32(np.round((np.c_[np.array(P,'f4'),np.ones(len(P))]@M.T)*16));m=np.zeros((H,W),'u1');fp=lambda P:cv2.fillPoly(m,[Q(P)],255,cv2.LINE_AA,4)
        fp([(.55,-1),(.52,-7.5),(.28,-13),(.02,-17),(-.30,-17),(-.42,-13),(-.50,-7.5),(-.52,-1),(-.52,1),(-.50,7.5),(-.42,13),(-.30,17),(.02,17),(.28,13),(.52,7.5),(.55,1)]);fp([(3.0,-.05),(3.0,.05),(-5.8,.06),(-5.8,-.06)]);fp([(2.5,-.1),(2.3,-.3),(1.2,-.38),(-.6,-.34),(-1.3,0),(-.6,.34),(1.2,.38),(2.3,.3),(2.5,.1)]);fp([(-4.9,-2.1),(-5.05,-2.15),(-5.45,-2.1),(-5.5,0),(-5.45,2.1),(-5.05,2.15),(-4.9,2.1),(-4.85,0)]);fp([(-5.5,-.05),(-5.5,.05),(-6.6,.04),(-6.6,-.04)])
        p_=1.7*abs(np.cos(t*2*np.pi*1.75));fp([(3.02,-p_),(3.12,-p_),(3.16,0),(3.12,p_),(3.02,p_),(2.98,0)]);m=cv2.GaussianBlur(m.astype('f4')/255,(0,0),3.2);return cam(gv*(1-m*.56)[...,None]+m[...,None]*np.array([14,6,0],'f4'),1+.02*t,.5*W,.5*H)
    if mode=='wide':
        f=C[min(len(C)-1,int(t*30)+2)].astype('f4');sh_=400;yh=600.+sh_;d=np.clip((gy-yh)/(H-yh),0,1);o=cv2.remap(f,(gx+1000+60*t+420*t*d).astype('f4'),np.maximum(gy-sh_,0),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);up_=np.clip((sh_+26-gy)/26,0,1)[...,None];row=cv2.GaussianBlur(o[sh_+4:sh_+24].mean(0,keepdims=True),(0,0),sigmaX=160,sigmaY=.1);o=o*(1-up_)+row*up_;v_=np.clip((sh_+30-gy)/(sh_+30),0,1)[...,None];o=o*(1-.34*v_)+rn.normal(0,1.2,(H,W,1))*(v_>0);L=aircraft(t,.44,330+150*t,808+bob*.6,rot=.8,flex=6,tint=(.74,.62,.70),dark=.74,haze=9);o=reflection(o,L,1035,.16,(5,12));return cam(over(o,L),1+.02*t,.5*W,.4*H)
    if mode=='ter':
        i=min(125,45+int(t*30));o=C[i].astype('f4');L=aircraft(t,.30,400+95*t,800+bob*.4-10*t,rot=.6,flex=5,tint=(1.0,.97,.95),haze=6);o=reflection(o,L,1010,.18,(3,8));return cam(over(o,L),1+.02*t,.5*W,.45*H)
    if mode=='sun':
        f=C[min(len(C)-1,int(t*24)+2)].astype('f4');z=1920/1080*1.12;xs,ys=1138.,472.;o=cv2.remap(f,(xs+(gx-540)/z).astype('f4'),np.clip(ys+(gy-760)/z,0,1079).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);L=aircraft(t,.50,150+215*t,790+bob*.6,rot=1.0,flex=8);L=np.dstack([L[...,:3]*.05+L[...,3:]*np.array([4,9,26],'f4'),L[...,3]]);gw=cv2.GaussianBlur(np.clip(o.mean(2)-150,0,105)/105,(0,0),22)[...,None];L[...,3:]*=(1-.25*gw);L[...,:3]*=(1-.25*gw);return cam(over(o,L),1+.03*t,.5*W,.42*H)
    if mode=='engine':                                       # the last picture: everything is black in front of the Sun, only the foil of the cabin lets light through, and there the legs turn the propeller
        sc=1.66;x,y=330,770+bob*1.1;f=cv2.GaussianBlur(C[min(len(C)-1,int(t*24)+20)].astype('f4'),(0,0),1.6);z=1920/1080*1.35;xs,ys=1138.,472.;o=cv2.remap(f,(xs+(gx-565+26*t)/z).astype('f4'),np.clip(ys+(gy-985)/z,0,1079).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
        L=aircraft(t,sc,x,y,rot=.7*np.sin(t*1.3)+.5,flex=5);rot_=cv2.getRotationMatrix2D((CX0,CY0),.7*np.sin(t*1.3)+.5,sc);rot_[:,2]+=np.array([x-CX0,y-CY0]);M=rot_.astype('f4');full=cv2.morphologyEx(CAB,cv2.MORPH_CLOSE,np.ones((15,15),'u1'));cb=np.clip((cv2.GaussianBlur(cv2.warpAffine(full,M,(W,H),flags=cv2.INTER_CUBIC),(0,0),1.2)-.32)/.36,0,1)[...,None]
        rs,rx,ry,q_=rider2(t);S2=np.vstack([M,[0,0,1]])@np.float32([[1/q_,0,rx],[0,1/q_,ry],[0,0,1]]);rm=cv2.warpAffine(cv2.GaussianBlur(rs,(0,0),q_/sc*.6),S2[:2].astype('f4'),(W,H),flags=cv2.INTER_LINEAR)[...,None]
        al=np.clip((cv2.GaussianBlur(L[...,3],(0,0),1.1)-.25)/.5,0,1)[...,None];cl=cv2.morphologyEx((al[...,0]*255).astype('u1'),cv2.MORPH_CLOSE,np.ones((9,9),'u1'))[...,None].astype('f4')/255;al=np.maximum(al,cl*.0);gw=cv2.GaussianBlur(cv2.resize(np.clip(o.mean(2)-150,0,105)/105,(270,480),interpolation=cv2.INTER_AREA),(0,0),9);gw=cv2.resize(gw,(W,H))[...,None]
        dark=np.array([5,10,24],'f4')+gw*np.array([4,20,58],'f4');glass=o*np.array([.30,.66,.97],'f4')+np.array([2,8,10],'f4');inside=glass*(1-rm)+np.array([6,9,20],'f4')*rm;body=dark*(1-cb)+inside*cb;o=o*(1-al)+body*al;return cam(o,1+.035*t,.42*W,.50*H)
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','fly_'+mode+'.mp4'],stdin=subprocess.PIPE)
    for n in range(int(SEC*24)+1):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

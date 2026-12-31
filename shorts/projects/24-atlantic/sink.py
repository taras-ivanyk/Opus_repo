"""The Hood Canal Bridge from space: real satellite picture (Landsat 8, 29 May 2021, public domain, USGS/NASA; made by sat.py, close-up four times enlarged with Real-ESRGAN).
On it our drawing: the bridge as a thick line exactly on the real (rebuilt) bridge; at the word "sank" its west half breaks, drifts with the storm and goes down; then the camera pulls back to the whole fjord, whose water lights up.
West half: historylink.org/file/5501.  -> sink.mp4;  sink.py 0.2 0.8 = only pictures"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
N=67;E0,N0=528200.,5300700.;S0,S1=2.95,44.4;B0,B1=np.array([540.,770.]),np.array([905.,425.]);rnd=np.random.default_rng(4)
NR,NE,NN=3.75,E0-6000,N0+10000                                    # the close-up: metres per pixel, its upper left corner
sm=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
rd=lambda f,k=1:cv2.imread(f,k).astype('f4')
PI=[[rd('src/l8_near_x4.jpg'),NR,NE,NN,None],[rd('src/l8_mid.png'),15.,E0-13000,N0+21000,None],[rd('src/l8_far.png'),20.,482000.,5322000.,None]]
for q,f in zip(PI,('near','mid','far')):                           # water from the infrared band; in the close-up its edge is made smooth and sharp
    w=rd(f'src/l8_{f}_w.png',0)/255
    if f=='near':w=cv2.resize(w,q[0].shape[1::-1],interpolation=cv2.INTER_CUBIC);w=sm(cv2.GaussianBlur(w,(0,0),3.),.30,.70)
    q[4]=w.astype('f4')
# where the real bridge lies in the picture: brightest ridge across the straight line from shore to shore
near=PI[0][0];g=cv2.GaussianBlur(near.mean(2),(0,0),1.2);p2=lambda q:np.array([(q[0]+E0-NE)/NR,(NN-N0-q[1])/NR]);px2g=lambda p:np.array([p[0]*NR+NE-E0,NN-N0-p[1]*NR]);A,Z=p2((-981.,823.)),p2((927.,-763.));d=(Z-A)/np.linalg.norm(Z-A);n=np.array([-d[1],d[0]]);P=[]
for u in np.linspace(.06,.94,110):
    p=A+(Z-A)*u;q=np.arange(-12,13);v=[g[int(round(p[1]+n[1]*k)),int(round(p[0]+n[0]*k))] for k in q];P.append((u,q[int(np.argmax(v))]))
P=np.array(P);c=np.polyfit(P[:,0],P[:,1],1)
for _ in range(4):k=P[:,1]-np.polyval(c,P[:,0]);c=np.polyfit(P[abs(k)<4,0],P[abs(k)<4,1],1)
k=P[:,1]-np.polyval(c,P[:,0]);print('bridge found, deviation of the line',round(float(abs(k[abs(k)<4]).mean()*NR),1),'m over',int((abs(k)<4).sum()),'of 110 points')
W_,M_,O_=[px2g(A+(Z-A)*u+n*np.polyval(c,u)) for u in (0,.512,1.)]          # west shore, middle of the draw span, east shore
print('west',W_.round(),'middle',M_.round(),'east',O_.round(),'length',round(float(np.linalg.norm(W_-O_))),'m')
# the picture shows the rebuilt bridge of today: its west half is taken out (water from both sides of it), or it would lie under the gap
def erase(im,r,E,N_,hw=60.):
    a=W_+(M_-W_)*.075;ln=np.linalg.norm(M_-a);e=(M_-a)/ln;k=np.array([-e[1],e[0]]);n_=int(ln/r*1.5);m_=int(2*hw/r*1.5)+3;u,v=np.meshgrid(np.linspace(0,ln+40,n_),np.linspace(-hw,hw,m_))
    G=lambda v_:(((E0+a[0]+e[0]*u+k[0]*v_-E)/r-.5).astype('f4'),((N_-N0-a[1]-e[1]*u-k[1]*v_)/r-.5).astype('f4'))
    A_,B_=[cv2.remap(im,*G(q),cv2.INTER_LINEAR) for q in (-2*hw-v,2*hw-v)];w=sm(v,-hw*.7,hw*.7)[...,None].astype('f4');S_=A_*(1-w)+B_*w                                    # strip, written back into the picture
    x,y=G(v);x0,x1,y0,y1=int(x.min())-1,int(x.max())+2,int(y.min())-1,int(y.max())+2;yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4');gx,gy=E+(xx+.5)*r-E0-a[0],N_-(yy+.5)*r-N0-a[1];U_,V_=gx*e[0]+gy*e[1],gx*k[0]+gy*k[1]
    q=cv2.remap(S_.astype('f4'),(U_/(ln+40)*(n_-1)).astype('f4'),((V_+hw)/(2*hw)*(m_-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f_=(sm(hw-np.abs(V_),0,hw*.12)*sm(U_,0,2.5*r)*(U_<ln+40-r))[...,None].astype('f4');im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-f_)+q*f_
LV=[]
for im,r,E,N_,w in PI:
    erase(im,r,E,N_);to=lambda q:(int((E0+q[0]-E)/r*16),int((N_-N0-q[1])/r*16));cv2.line(w,to(W_+(M_-W_)*.10),to(O_-(O_-W_)*.05),1.,max(2,int(130/r)),cv2.LINE_AA,4)         # under the bridge is water, too
    L=im.mean(2,keepdims=True);k=w[...,None];wa=im*.22+.78*(L*np.array([1.30,.90,.52],'f4')+np.array([16,3,0],'f4'));la=np.clip((L+(im-L)*1.18)*1.20,0,255);LV.append([la*(1-k)+wa*k,r,E,N_,w])
del PI,near
# the fjord: all water south of the bridge that hangs together
f=LV[2];m=(f[4]>.5).astype('u1');to=lambda q:(int((E0+q[0]-f[2])/20),int((f[3]-N0-q[1])/20));D=(O_-W_)/np.linalg.norm(O_-W_);cv2.line(m,to(W_-D*500),to(O_+D*500),0,4);k,l=cv2.connectedComponents(m,connectivity=4);sd=to(M_+np.array([-900.,-1500.]));fj=(l==l[sd[1],sd[0]]).astype('f4') if m[sd[1],sd[0]] else m*0.;print('fjord',round(float(fj.sum()*.0004)),'km2');fj=cv2.GaussianBlur(cv2.morphologyEx(fj,cv2.MORPH_CLOSE,np.ones((3,3),'u1')),(0,0),1.)
MIP=[]
for im,r,E,N_,w in LV:
    MIP.append((im,r,E,N_));h=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);MIP.append((h,r*2,E,N_))
fj2=cv2.resize(fj,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def noise(h,w,a,b,o=5):q=sum(cv2.resize(rnd.random((max(2,int(a*2**k)),max(2,int(b*2**k)))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*.55**k for k in range(o));return (q-q.mean())/q.std()
NZ=noise(512,512,9,9,6);STR=noise(1400,1400,60,7,5)                 # foam; wind streaks
def cam(t):
    q=ease((t-1.30)/1.12);S=S0*(1+.05*min(t,1.3)/1.3);S=S*(S1/(S0*1.05))**q*(1+.012*max(0,t-2.2));f=(1-S0/S)/(1-S0/S1);return S,B0+(B1-B0)*f
def look(im,r,E,N_,S,b,flag=cv2.INTER_LINEAR):                      # part of a level on the screen
    k=r/S;return cv2.warpAffine(im,np.float32([[k,0,(E-E0)/S+b[0]+(k-1)/2],[0,k,(N0-N_)/S+b[1]+(k-1)/2]]),(1080,1920),flags=flag,borderMode=cv2.BORDER_REPLICATE)
def pick(i,S):return MIP[2*i] if S<MIP[2*i][1]*2 else MIP[2*i+1]
def ground(S,b):
    a,c_=sm(S,5.8,7.),sm(S,11.5,14.)
    if a<=0:return look(*pick(0,S),S,b,cv2.INTER_CUBIC)
    if c_<=0:
        m_=look(*pick(1,S),S,b);return m_ if a>=1 else m_*a+look(*pick(0,S),S,b)*(1-a)
    f_=look(*pick(2,S),S,b);return f_ if c_>=1 else f_*c_+look(*pick(1,S),S,b)*(1-c_)
WHITE,ROAD,YEL=(255,250,236),(92,98,106),(255,214,64);bgr=lambda c:tuple(float(v) for v in c[::-1])
def deck(L,w):                                                     # a piece of the bridge from above, premultiplied BGRA, 2 pixels per output pixel
    h=int(2*w+24);W=int(2*L+24);o=np.zeros((h,W,4),'f4');x0,x1,y0,y1=12,12+2*L,12,12+2*w
    def r(a,b,c_,d_,col):
        m_=np.zeros((h,W),'f4');cv2.rectangle(m_,(int(a*16),int(b*16)),(int(c_*16),int(d_*16)),1.,-1,cv2.LINE_AA,4);m_=m_[...,None];o[...,:3]=o[...,:3]*(1-m_)+np.array(bgr(col),'f4')*m_;o[...,3:]=o[...,3:]*(1-m_)+m_
    r(x0,y0,x1,y1,(28,34,44));r(x0+3,y0+4,x1-3,y1-4,WHITE)
    if w>16:c_=(y0+y1)/2;r(x0+3,c_-w*.36,x1-3,c_+w*.36,(150,156,160));r(x0+3,c_-2.2,x1-3,c_+2.2,YEL)
    return o
def lay(im,o,c_,ang,k=1.,al=1.,tint=None,ti=0.,bl=0.):             # put a piece with its middle at c_
    if al<=.01:return
    if bl>.3:o=cv2.GaussianBlur(o,(0,0),bl*2)
    h,w=o.shape[:2];s=k/2;ca,sa=np.cos(ang)*s,np.sin(ang)*s;R=int(np.hypot(h,w)*s/1+8);x,y=int(c_[0])-R,int(c_[1])-R;q=2*R
    p=cv2.warpAffine(o,np.float32([[ca,-sa,c_[0]-x-ca*w/2+sa*h/2],[sa,ca,c_[1]-y-sa*w/2-ca*h/2]]),(q,q),flags=cv2.INTER_AREA)
    X0,Y0,X1,Y1=max(0,x),max(0,y),min(1080,x+q),min(1920,y+q)
    if X1<=X0 or Y1<=Y0:return
    p=p[Y0-y:Y1-y,X0-x:X1-x]*al;col=p[...,:3]
    if tint is not None:col=col*(1-ti)+np.array(tint,'f4')*p[...,3:]*ti
    r=im[Y0:Y1,X0:X1];r*=1-p[...,3:];r+=col
SEG=4;T0=.27;TI=[T0,T0+.10,T0+.19,T0+.27];RO=[-.42,.34,-.30,.46];DR=[1.0,.62,1.15,.7];STUB=.10
def frame(t):
    S,b=cam(t);im=ground(S,b);scr=lambda q:np.array([b[0]+q[0]/S,b[1]-q[1]/S]);w,m_,o=scr(W_),scr(M_),scr(O_);ang=float(np.arctan2(*(o-w)[::-1]));nx=np.array([np.sin(ang),-np.cos(ang)]);wd=max(12.,42*(S0/S)**.45)
    pull=sm(S,3.6,6.5)
    if pull<1:                                                     # wind over the water: soft bright streaks, driven to the north-east
        k=look(LV[0][4],NR,NE,NN,S,b)[...,None];x,y=np.meshgrid(np.arange(1080,dtype='f4'),np.arange(1920,dtype='f4'));a_=.70;u=(x*np.cos(a_)-y*np.sin(a_))-210*t;v=(x*np.sin(a_)+y*np.cos(a_));s_=cv2.remap(STR,(v*.9).astype('f4'),(u*.55).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);im+=(np.clip(s_-.9,0,1.6)*7*(1-pull))[...,None]*k*np.array([1.,.95,.86],'f4')
    gl=sm(t,1.75,2.3)
    if gl>0:
        k=look(fj2 if S>=40 else fj,40. if S>=40 else 20.,482000.,5322000.,S,b);e=cv2.GaussianBlur(k,(0,0),9);k=k[...,None];im=im*(1-.50*gl*k)+np.array([228,158,52],'f4')*.50*gl*k;im+=(e*(1-k[...,0]))[...,None]*np.array([90,60,16],'f4')*gl
    sh=np.zeros((1920,1080),'f4');L=np.linalg.norm(m_-w)*(1-STUB);u=(w-m_)/np.linalg.norm(w-m_);l=L/SEG
    # east half and the short piece on the west shore stay
    P=[((m_+o)/2,np.linalg.norm(o-m_)),(w-u*np.linalg.norm(m_-w)*STUB/2,np.linalg.norm(m_-w)*STUB)]
    if t<T0:P=[((w+o)/2,np.linalg.norm(o-w))]
    for c_,ln in P:cv2.line(sh,tuple(int(v*16) for v in c_-u*ln/2+(7,10)),tuple(int(v*16) for v in c_+u*ln/2+(7,10)),1.,int(wd),cv2.LINE_AA,4)
    im*=1-.5*cv2.GaussianBlur(sh,(0,0),6)[...,None]*(1-pull*.6)
    if t>=T0:
        dk=(62.,38.,14.)
        for i in range(SEG):
            p=(t-TI[i])/.80;q=min(1,max(0,p));z_=S0/S;c0=m_+u*l*(i+.5);e_=1-(1-q)**2;c_=c0+nx*(118*DR[i]*e_)*z_+u*(16*np.sin(i*2.1+1)*q)*z_;ro=ang+RO[i]*e_
            if p<=0:lay(im,deck(l+1,wd),c0,ang);continue
            lay(im,deck(l,wd),c_,ro,1-.26*sm(q,.2,1),1-sm(p,.62,1.05),dk,sm(q,.28,.85)*.92,4.5*sm(q,.35,1.))
            if p<1.9 and S<9:                                      # white water: first around the piece, then over it, then where it went down
                R=int(l*1.15);x,y=int(c_[0]),int(c_[1]);X0,Y0=max(0,x-R),max(0,y-R);X1,Y1=min(1080,x+R),min(1920,y+R)
                if X1>X0 and Y1>Y0:
                    yy,xx=np.mgrid[Y0:Y1,X0:X1].astype('f4');dx,dy=xx-c_[0],yy-c_[1];ca,sa=np.cos(ro),np.sin(ro);k_=1-.45*sm(p,.5,1.3);al,ac=np.abs(dx*ca+dy*sa)-l/2*k_,np.abs(-dx*sa+dy*ca)-wd/2*k_;ds=np.hypot(np.maximum(al,0),np.maximum(ac,0))+np.minimum(np.maximum(al,ac),0)
                    nz=cv2.remap(NZ,(xx*2.3+i*97+40*t).astype('f4'),(yy*2.3-34*t).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);w_=9+17*sm(p,.05,.7);out_=np.exp(-(np.maximum(ds,0)/w_)**2)*(ds>0);in_=(ds<=0)*sm(p,.22,.62);a=(out_*sm(p,.02,.22)+in_)*np.clip(.62+.55*nz,0,1)*(1-sm(p,.72,1.75))*.95
                    r=im[Y0:Y1,X0:X1];r*=1-a[...,None];r+=np.array([252,248,240],'f4')*a[...,None]
        g_=sm(t,1.05,1.3)*(1-.0*pull)
        if g_>0:                                                   # what is missing: a thin dashed line
            ln=np.linalg.norm(m_-w)*(1-STUB);k=0.;st=max(13.,30*(S0/S)**.5)
            while k<ln:a,z=m_+u*k,m_+u*min(ln,k+st*.55);cv2.line(im,tuple(int(v*16) for v in a),tuple(int(v*16) for v in z),tuple(float(v)*g_+(1-g_)*110 for v in (225,240,255)),4 if S<9 else 3,cv2.LINE_AA,4);k+=st
    for c_,ln in P:lay(im,deck(ln,wd),c_,ang)
    im=im*(1+.10*pull);r=sm(t,2.0,2.3)
    if r>0:cv2.circle(im,tuple(int(v*16) for v in scr((W_+O_)/2)),int((70-18*r)*16),(255.,255.,255.),6,cv2.LINE_AA,4)
    return im
if __name__=='__main__':
    if len(sys.argv)>1:
        for t in sys.argv[1:]:cv2.imwrite(f'sink_{float(t):.2f}.jpg',np.clip(frame(float(t)),0,255).astype('u1'),[1,92])
    else:
        from concurrent.futures import ProcessPoolExecutor
        cv2.setNumThreads(1);v=Out('sink.mp4')
        with ProcessPoolExecutor(3) as p:
            for im in p.map(frame,[n/24 for n in range(N)]):v.add(im)
        v.end();print('sink.mp4')

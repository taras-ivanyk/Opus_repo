"""Shots 2 and 12: a tunnel through a real photo of the Earth. The camera dives in, the walls rush past, the man falls ahead towards the light.  dive.py fall|core [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
mode=sys.argv[1];A=sys.argv[2:];yy,xx=np.mgrid[0:H,0:W].astype('f4')
d=load('d2b.png')
# the wall: stone slabs of the borehole photo, laid around the shaft ring by ring, every ring turned by another angle, so that nothing repeats in a row
t0=cv2.imread('d12b.png').astype('f4');th_,tw_=t0.shape[:2];PV,CF=350,80;pc=[t0[int(.605*th_):int(.605*th_)+PV+CF],t0[4:4+PV+CF],np.roll(t0[int(.60*th_):int(.60*th_)+PV+CF],311,1)[:,::-1],t0[:PV+CF,::-1]];XF=90
row=pc[0]
for q in pc[1:]+[pc[0][:,:XF]]:
    k=np.linspace(0,1,XF)[None,:,None];row=np.concatenate([row[:,:-XF],row[:,-XF:]*(1-k)+q[:,:XF]*k,q[:,XF:]],1)
TW=row.shape[1]-XF;row[:,:XF]=row[:,TW:TW+XF] if row.shape[1]>=TW+XF else row[:,:XF];row=row[:,:TW]
g0=row.mean(2);g0=g0/np.maximum(cv2.GaussianBlur(np.concatenate([g0]*3,1),(0,0),sigmaX=120,sigmaY=60)[:,TW:2*TW],10);g0=np.clip(1+(g0-1)*1.15,.08,1.9).astype('f4');LV=[cv2.GaussianBlur(np.concatenate([g0]*3,1),(0,0),q)[:,TW:2*TW] if q else g0 for q in (0,1.6,4,9,20)];LV=[np.concatenate([q,q[:,:4]],1).astype('f4') for q in LV]
off=np.random.default_rng(21).integers(0,TW,400)
E=cv2.imread('earth14.jpg').astype('f4');EX,EY,ER=960.,540.,985.
g=cv2.GaussianBlur(E.max(2),(0,0),2)>60;ys,xs=np.where(cv2.morphologyEx(g.astype('u1'),cv2.MORPH_OPEN,np.ones((25,25),'u1')));EX,EY,ER=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2;E=np.clip(E*1.12,0,255)
rng=np.random.default_rng(4);nz=np.interp(np.arange(3600)/10,np.arange(0,361,3),np.r_[(q:=cv2.GaussianBlur(np.tile(rng.normal(0,1,120).astype('f4'),3)[None],(0,0),1.1)[0,120:240]),q[0]])
box=[(.432,.505),(.47,.498),(.495,.492),(.515,.495),(.575,.500),(.572,.515),(.53,.520),(.535,.558),(.52,.572),(.49,.578),(.478,.545),(.475,.522),(.43,.517)]
M=cut(d,[box],out=5,inn=7,it=8);hs=cv2.cvtColor(cv2.GaussianBlur(d,(0,0),1.0),cv2.COLOR_BGR2HSV);kp=(hs[...,2]<92)|(((hs[...,0]<6)|(hs[...,0]>168))&(hs[...,1]>130));M&=cv2.morphologyEx(kp.astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5),'u1'))>0;M=cv2.morphologyEx(M.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3),'u1'));n_,l_,st_,_=cv2.connectedComponentsWithStats(M);M=np.isin(l_,[i for i in range(1,n_) if st_[i,4]>60]);
K=W/768*1.0159;px=lambda x,y:(((x-.5)*768*K+W/2),y*1344*K);add=np.zeros((H,W),'u1')
def pol(L):cv2.fillPoly(add,[np.int32([[round(v) for v in px(*q)] for q in L])],1,cv2.LINE_AA)
cv2.ellipse(add,tuple(int(v) for v in px(.507,.5038)),(int(.0088*768*K),int(.0060*1344*K)),0,0,360,1,-1)
pol([(.445,.5045),(.434,.5055),(.4345,.5072),(.445,.5095)]);pol([(.571,.5035),(.581,.5035),(.5815,.5055),(.572,.5075)])
pol([(.4915,.536),(.527,.5345),(.536,.5455),(.5325,.5555),(.5335,.5645),(.527,.5655),(.518,.555),(.5215,.5455),(.510,.5415),(.505,.553),(.5045,.572),(.499,.577),(.4935,.5765),(.4935,.560)]);M=(M|(add>0));m=cv2.GaussianBlur(M.astype('f4'),(0,0),1.0);y_,x_=np.where(M);X0,X1,Y0,Y1=x_.min()-8,x_.max()+8,y_.min()-8,y_.max()+8;man=np.dstack([d.astype('f4')*np.array([.8,.85,.95],'f4')*m[...,None],m])[Y0:Y1,X0:X1];mh,mw=man.shape[:2]
stars=np.zeros((H,W),'f4')
for _ in range(260):stars[rng.integers(0,H),rng.integers(0,W)]=rng.random()**4*900
stars=cv2.GaussianBlur(stars,(0,0),.8)[...,None]
def tunnel(cx,cy,R,adv,glow,ox=0.,oy=0.,sun=1.):            # rho 1 at the rim, 0 far ahead; (ox, oy) = how far the far end lies off the middle, in radii
    qx,qy=xx-cx-ox*R,yy-cy-oy*R;o2=(ox*ox+oy*oy)*R*R;B=qx*ox*R+qy*oy*R;rho=np.maximum((B+np.sqrt(np.maximum(B*B+(R*R-o2)*(qx*qx+qy*qy),0)))/(R*R-o2),2e-3);an=np.arctan2(qy+oy*R*rho,qx+ox*R*rho)%(2*np.pi)
    z=1/np.minimum(rho,1.5);s_=z*430+adv*489+4000;n=np.floor(s_/PV).astype(int);v=s_-n*PV;lev=np.clip(np.log2(np.maximum(489/np.maximum(rho*R,1),.35)),0,3.99);out=0
    for k_ in range(5):
        w=np.clip(1-abs(lev-k_),0,1)
        if w.max()<=0:continue
        u=an/(2*np.pi)*TW;A_=cv2.remap(LV[k_],((u+off[n%400])%TW).astype('f4'),v.astype('f4'),cv2.INTER_LINEAR);B_=cv2.remap(LV[k_],((u+off[(n-1)%400])%TW).astype('f4'),(v+PV).astype('f4'),cv2.INTER_LINEAR);c_=np.clip(v/CF,0,1);out=out+w*(A_*c_+B_*(1-c_))
    dep=z-1;lit=.5+.5*np.cos(an-.80);day=sun*(.10+1.05*lit**1.5)*np.exp(-dep/1.5)*(1-(1-lit)**1.2*.72*np.exp(-dep/.8));dark=.13*np.exp(-dep/6);fire=.95*np.exp(-(rho/.23)**1.15)+.16*np.exp(-(rho/.6)**2)
    o=(out*day)[...,None]*np.array([112,114,118],'f4')+(out*dark)[...,None]*np.array([90,84,80],'f4')+(out*fire)[...,None]*np.array([34,96,235],'f4')
    gl=np.exp(-(rho/glow)**1.35)[...,None];halo=np.exp(-(rho/(glow*2.6))**1.1)[...,None];return o+halo*np.array([30,105,235],'f4')*.85+gl*np.array([190,235,255],'f4')*1.35,rho,an
def fall(t):
    z=np.exp(1.10*min(t/3.5,1.05));R=462*z;cx,cy=540,905+30*(z-1);hr=.40*R;k=R/ER
    e=cv2.warpAffine(E if k>.55 else cv2.GaussianBlur(E,(0,0),.42/k),np.float32([[k,0,cx-EX*k],[0,k,cy-EY*k]]),(W,H),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_LINEAR);q=np.hypot(xx-cx,yy-cy);a=np.clip((R-q)/1.6+.5,0,1)[...,None]
    o=stars*(1-a)+e*a+(np.exp(-np.clip(q-R,0,None)/(15*z))*(q>R))[...,None]*np.array([120,70,26],'f4')
    ox,oy=-.10,-.085;T,rho,an=tunnel(cx,cy,hr,t*1.15,.050+.010*t,ox,oy);edge=1+.030*nz[(an*1800/np.pi).astype(int)%3600];b=np.clip((edge-rho)*hr/1.8+.5,0,1)[...,None]
    T=T*(1-.55*np.exp(-np.clip(edge-rho,0,None)*hr/(3.2*z)))[...,None]
    o=o*(1-b)+T*b
    s=max(1.18/(1+1.75*max(0,t-.2))*z,.10);ang=-12-26*t;off_=np.array([.20*hr,.05*hr])*np.exp(-t*.75);c=np.float32([[1,0,-mw/2],[0,1,-mh/2]]);G=cv2.getRotationMatrix2D((0,0),ang,s);G=G@np.vstack([c,[0,0,1]]);G[:,2]+=(cx+ox*hr+off_[0],cy+oy*hr+off_[1]);w=cv2.warpAffine(man,G,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);dim=1-.30*np.clip(t/3.5,0,1)
    return o*(1-w[...,3:])+w[...,:3]*dim
def core(t):
    q=t/2.0;T,rho,an=tunnel(540,930,1150,6+t*3.2,.045+.16*q**1.7,0.,0.,.10);n=np.exp(-(rho/(.05+.13*q**1.7))**4)[...,None];o=T*(1-n*.25)+n*np.array([225,248,255],'f4')*.6;return o
fn=dict(fall=fall,core=core)[mode]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(np.clip(fn(float(t)),0,255).astype('u1'),(360,640),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    n=dict(fall=116,core=62)[mode];g_=rng.normal(0,1.6,(8,H,W,1)).astype('f4')
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',mode+'.mp4'],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(np.clip(fn(i/30)+g_[i%8],0,255).astype('u1').tobytes())
    p.stdin.close();p.wait()

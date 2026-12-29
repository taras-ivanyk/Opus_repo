"""Shots 2 and 12: a tunnel through a real photo of the Earth. The camera dives in, the walls rush past, the man falls ahead towards the light.  dive.py fall|core [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
mode=sys.argv[1];A=sys.argv[2:];yy,xx=np.mgrid[0:H,0:W].astype('f4')
# the wall: only the relief of the rock layers from d2b, without its light, unrolled around the axis
d=load('d2b.png');f=cv2.GaussianBlur(d,(0,0),.6).astype('f4');k0=W/768*1.0159;ax,ay=.504*W,.4985*H;r0,r1=118*k0,330*k0;NU,NT=520,2048
u=np.linspace(0,np.log(r1/r0),NU)[:,None];th=np.linspace(0,2*np.pi,NT,endpoint=False)[None];rr=r1*np.exp(-u);tex=cv2.remap(f,(ax+rr*np.cos(th)).astype('f4'),(ay+rr*np.sin(th)).astype('f4'),cv2.INTER_LINEAR).max(2)
low=cv2.GaussianBlur(np.concatenate([tex]*3,1),(0,0),sigmaX=60,sigmaY=34)[:,NT:2*NT];rel=np.clip(tex/np.maximum(low,6),.35,2.0)
# the layers are bent, broken and rough like real rock (noise that closes around the axis, nothing is mirrored)
rs=np.random.default_rng(12)
def noise(gu,gt,o=5,p=.55,ridge=0):
    z=np.zeros((NU,NT),'f4');w=0
    for i in range(o):
        n=rs.normal(0,1,(gu*2**i+3,gt*2**i)).astype('f4');n=np.concatenate([n[:,-2:],n,n[:,:3]],1);sx=NT/(gt*2**i);y=(np.arange(NU)/NU*(gu*2**i)+1).astype('f4')[:,None].repeat(NT,1);x=(np.arange(NT)/sx+2).astype('f4')[None].repeat(NU,0);q=cv2.remap(n,x,y,cv2.INTER_CUBIC);z+=(1-abs(q)*1.6 if ridge else q)*p**i;w+=p**i
    return z/w
bu,bt=noise(3,9,4),noise(3,9,4);gy,gx=np.mgrid[0:NU,0:NT].astype('f4');rel=cv2.remap(np.concatenate([rel,rel,rel],1),(gx+NT+bt*46).astype('f4'),np.clip(gy+bu*44,0,NU-1).astype('f4'),cv2.INTER_LINEAR)
crack=noise(5,22,5,.6,1);crack=np.clip((crack-crack.mean())/crack.std(),-2.5,2.5);chunk=noise(4,14,5,.62);chunk=chunk/chunk.std();fade_=np.clip(.55+.45*noise(3,7,3)/.6,.15,1)
rel=np.clip((1+(rel-1)*fade_*.75)*(1+.17*chunk)*(1+.10*crack),.28,1.8)
rel=np.concatenate([rel,rel[::-1]],0);rel=np.concatenate([rel,rel[:,:8]],1);UM=2*np.log(r1/r0)
E=cv2.imread('GSFC_20171208_Archive_e001016_orig.jpg').astype('f4');EX,EY,ER=960.,540.,985.
g=cv2.GaussianBlur(E.max(2),(0,0),2)>60;ys,xs=np.where(cv2.morphologyEx(g.astype('u1'),cv2.MORPH_OPEN,np.ones((25,25),'u1')));EX,EY,ER=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2;E=np.clip(E*1.12,0,255)
rng=np.random.default_rng(4);nz=np.interp(np.arange(3600)/10,np.arange(0,361,3),np.r_[(q:=cv2.GaussianBlur(np.tile(rng.normal(0,1,120).astype('f4'),3)[None],(0,0),1.1)[0,120:240]),q[0]])
box=[(.425,.505),(.47,.498),(.495,.492),(.515,.495),(.575,.500),(.572,.515),(.53,.520),(.535,.558),(.52,.572),(.49,.578),(.478,.545),(.475,.522),(.43,.517)]
M=cut(d,[box],out=5,inn=7,it=8);hs=cv2.cvtColor(cv2.GaussianBlur(d,(0,0),1.0),cv2.COLOR_BGR2HSV);kp=(hs[...,2]<92)|(((hs[...,0]<6)|(hs[...,0]>168))&(hs[...,1]>130));M&=cv2.morphologyEx(kp.astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5),'u1'))>0;M=cv2.morphologyEx(M.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3),'u1'));n_,l_,st_,_=cv2.connectedComponentsWithStats(M);M=np.isin(l_,[i for i in range(1,n_) if st_[i,4]>60]);m=cv2.GaussianBlur(M.astype('f4'),(0,0),1.0);y_,x_=np.where(M);X0,X1,Y0,Y1=x_.min()-8,x_.max()+8,y_.min()-8,y_.max()+8;man=np.dstack([d.astype('f4')*np.array([.8,.85,.95],'f4')*m[...,None],m])[Y0:Y1,X0:X1];mh,mw=man.shape[:2]
stars=np.zeros((H,W),'f4')
for _ in range(260):stars[rng.integers(0,H),rng.integers(0,W)]=rng.random()**4*900
stars=cv2.GaussianBlur(stars,(0,0),.8)[...,None]
def tunnel(cx,cy,R,adv,glow,heat):                          # what is inside the hole: rho 1 at the rim, 0 far ahead
    dx,dy=xx-cx,yy-cy;rho=np.maximum(np.hypot(dx,dy)/R,1e-3);an=np.arctan2(dy,dx)%(2*np.pi);dep=np.log(1/np.minimum(rho,1.6))
    U=(dep+adv+.0)%UM;t=cv2.remap(rel.astype('f4'),(an/(2*np.pi)*NT).astype('f4'),(U/UM*(rel.shape[0]-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    det=1+(t-1)*np.clip(1.15-dep*.16,.25,1.15);l=np.clip(dep/2.6,0,1)[...,None];base=np.array([78,92,112],'f4')*(1-l)+np.array([18,60,170],'f4')*l;shade=np.clip((.34+.55*np.exp(-dep*1.0))*(1-.62*np.exp(-np.clip(dep,0,None)/.11))+.85*np.exp(-((dep-2.35*heat)/.85)**2),0,1.6)
    o=base*(det*shade)[...,None];gl=np.exp(-(rho/glow)**1.35)[...,None];halo=np.exp(-(rho/(glow*2.9))**1.1)[...,None]
    return o+halo*np.array([30,105,235],'f4')*.95+gl*np.array([190,235,255],'f4')*1.35,rho,an
def fall(t):
    z=np.exp(1.10*min(t/3.5,1.05));R=462*z;cx,cy=540,905+30*(z-1);hr=.40*R;k=R/ER
    e=cv2.warpAffine(E if k>.55 else cv2.GaussianBlur(E,(0,0),.42/k),np.float32([[k,0,cx-EX*k],[0,k,cy-EY*k]]),(W,H),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_LINEAR);q=np.hypot(xx-cx,yy-cy);a=np.clip((R-q)/1.6+.5,0,1)[...,None]
    o=stars*(1-a)+e*a+(np.exp(-np.clip(q-R,0,None)/(15*z))*(q>R))[...,None]*np.array([120,70,26],'f4')
    T,rho,an=tunnel(cx,cy,hr,t*.62,.075+.012*t,1.0);edge=1+.030*nz[(an*1800/np.pi).astype(int)%3600];b=np.clip((edge-rho)*hr/1.8+.5,0,1)[...,None]
    sun=np.clip(.5+.5*np.cos(an-2.3),0,1);rim=(np.exp(-((rho-edge+.010)/.009)**2)*sun)[...,None];T=T*(1-.4*rim)+rim*np.array([150,175,205],'f4')*.8
    o=o*(1-b)+T*b
    s=max(1.18/(1+1.75*max(0,t-.2))*z,.10);ang=-12-26*t;off=np.array([.17*hr,-.12*hr])*np.exp(-t*.75);c=np.float32([[1,0,-mw/2],[0,1,-mh/2]]);G=cv2.getRotationMatrix2D((0,0),ang,s);G=G@np.vstack([c,[0,0,1]]);G[:,2]+=(cx+off[0],cy+off[1]);w=cv2.warpAffine(man,G,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);dim=1-.30*np.clip(t/3.5,0,1)
    return o*(1-w[...,3:])+w[...,:3]*dim
def core(t):
    q=t/2.0;T,rho,an=tunnel(540,930,1150,2.4+t*1.25,.045+.16*q**1.7,1.0);n=np.exp(-(rho/(.05+.13*q**1.7))**4)[...,None];o=T*(1-n*.25)+n*np.array([225,248,255],'f4')*.6;return o
fn=dict(fall=fall,core=core)[mode]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(np.clip(fn(float(t)),0,255).astype('u1'),(360,640),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    n=dict(fall=116,core=62)[mode];g_=rng.normal(0,1.6,(8,H,W,1)).astype('f4')
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',mode+'.mp4'],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(np.clip(fn(i/30)+g_[i%8],0,255).astype('u1').tobytes())
    p.stdin.close();p.wait()

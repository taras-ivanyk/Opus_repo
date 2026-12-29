"""A satellite in the foreground lowers a cable to the Earth far below.  sat.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
S=cv2.imread('sat.png').astype('f4');g=cv2.GaussianBlur(S.max(2),(0,0),1.);m=(g>17).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),'u1'));n,l,s_,_=cv2.connectedComponentsWithStats(m);m=np.isin(l,[i for i in range(1,n) if s_[i,4]>.04*s_[1:,4].max()]).astype('u1')
ff=cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT);fl=ff.copy();cv2.floodFill(fl,None,(0,0),2);m=((ff>0)|(fl==0))[1:-1,1:-1].astype('u1')                                    # holes inside belong to the satellite
hh,ww=m.shape;m[:int(.343*hh),int(.512*ww)-16:int(.512*ww)+16]=0;ys,xs=np.where(m);X0,X1,Y0,Y1=xs.min(),xs.max(),ys.min(),ys.max();a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1')).astype('f4'),(0,0),.8);sat=np.dstack([S*a[...,None],a])[Y0:Y1+1,X0:X1+1];sh,sw=sat.shape[:2];DY=805-sh;print('satellite',sw,sh)
col=np.where(m[Y0:Y1+1,X0+int(.46*sw):X0+int(.54*sw)].any(1))[0];low=col[-1]                                                                                       # lowest point of its body
G=cv2.imread('geo.jpg').astype('f4');GX,GY,GR=810.,1480.,690.;yy,xx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);st=np.zeros((H,W),'f4')
for _ in range(360):st[rn.integers(0,H),rn.integers(0,W)]=rn.random()**3*760
st=cv2.GaussianBlur(st,(0,0),.85)[...,None];ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def frame(t):
    R=300+7*t;cx,cy=540.,1432.;k=R/GR;d=np.hypot(xx-cx,yy-cy);e=cv2.warpAffine(cv2.GaussianBlur(G,(0,0),max(.01,.42/k)),np.float32([[k,0,cx-GX*k],[0,k,cy-GY*k]]),(W,H));q=np.clip((R-d)/1.4+.5,0,1)[...,None];o=st*(1-q)+e*1.06*q+(np.exp(-np.clip(d-R,0,None)/16)*(d>R-1))[...,None]*np.array([104,62,24],'f4')*(1-q)
    w=735+20*t;z=w/sw;sx=540+7*np.sin(t*.9);sy=668+.5*DY*w/sw+6*np.sin(t*.7+1)+6*t;M=cv2.getRotationMatrix2D((sw/2,sh/2),1.6*np.sin(t*.6),z);M[:,2]+=(sx-sw/2,sy-sh/2);bx,by=M@np.array([357.,626.-DY,1.])
    u=ez((t-1.15)/1.7)                                          # the cable goes down, thinner and thinner with the distance
    if u>0:
        ey=by+(cy-.12*R-by)*u;ex=bx+(cx-bx)*u;n_=60;L=np.zeros((H,W),'f4')
        f_=np.linspace(0,1,n_);w_=(9.5*(1-f_*u)**1.25+1.6)/2;px_,py_=bx+(ex-bx)*f_,by+(ey-by)*f_;cv2.fillPoly(L,[(np.r_[np.c_[px_-w_,py_],np.c_[px_+w_,py_][::-1]]*16).round().astype('i4')],1.,cv2.LINE_AA,4)
        L=cv2.GaussianBlur(L,(0,0),.7)[...,None];ux_=bx+(ex-bx)*np.clip((yy-by)/max(1.,ey-by),0,1);hi=np.clip(1-abs(xx-ux_+1.8)/2.6,0,1)[...,None];o=o*(1-L)+(np.array([150,146,142],'f4')+hi*np.array([90,92,94],'f4'))*L
    v=cv2.warpAffine(sat if z<1 else sat,M,(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);return np.clip(o*(1-v[...,3:])+v[...,:3],0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','sat.mp4'],stdin=subprocess.PIPE)
    for i in range(98):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

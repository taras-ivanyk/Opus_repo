"""the last picture: a full balloon high above the clouds, the Sun shines through it. White: the air pushes in; yellow: the helium pushes back; its name comes with the word.  fin.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
from compose import text_layer,paste,ACC
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(3);im0=load('fin.png').astype('f4');im=load('fin2.png').astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);k=1.9048;X=lambda x:x*k-8.6;Y=lambda y:y*k;sm3=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
g=sm(im0.mean(2),1.2)                                   # the outline comes from the first version of the photo, where the sky is black
m=((g>30)&(gy<Y(487))&(gx>X(90))&(gx<X(490))).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),'u1'));c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea);body=np.zeros((H,W),'u1');cv2.drawContours(body,[c],-1,1,-1)
C=c[:,0].astype('f8');n_=len(C);w_=61;ker=np.ones(w_)/w_;Cs=np.stack([np.convolve(np.r_[C[-w_:,j],C[:,j],C[:w_,j]],ker,'same')[w_:-w_] for j in(0,1)],1);T=np.roll(Cs,-8,0)-np.roll(Cs,8,0);N=np.c_[T[:,1],-T[:,0]];N/=np.linalg.norm(N,axis=1)[:,None];cen=C.mean(0);N*=np.sign(((Cs-cen)*N).sum(1).mean())
hang=np.zeros((H,W),'u1');cv2.fillPoly(hang,[np.int32([(X(262),Y(470)),(X(314),Y(470)),(X(312),Y(528)),(X(292),Y(534)),(X(292),Y(842)),(X(306),Y(852)),(X(306),Y(900)),(X(266),Y(900)),(X(266),Y(852)),(X(283),Y(842)),(X(283),Y(534)),(X(264),Y(528))])],1)
A=np.maximum(cv2.dilate(body,np.ones((13,13),'u1')),cv2.dilate(hang,np.ones((7,7),'u1')));P=im.copy()                      # the sky and the Earth without the balloon
HZ_=int(Y(655))
for y in range(HZ_):
    q=~(A[y]>0);q[:4]=q[-4:]=False;xs=np.where(q)[0];l,r=xs[xs<W/2],xs[xs>W/2];a,b=im[y,l[-60:]].mean(0),im[y,r[:60]].mean(0);z=np.where(A[y]>0)[0]
    if len(z):u=np.clip((np.arange(z[0],z[-1]+1)-z[0])/max(1,z[-1]-z[0]),0,1)[:,None];P[y,z[0]:z[-1]+1]=a*(1-u)+b*u
P[:HZ_]=np.where(A[:HZ_,:,None]>0,cv2.GaussianBlur(P,(0,0),5)[:HZ_]+rn.normal(0,1.,(HZ_,W,1)),P[:HZ_]);e=np.zeros_like(A);e[HZ_-2:]=A[HZ_-2:];P=cv2.inpaint(np.clip(P,0,255).astype('u1'),cv2.dilate(e,np.ones((5,5),'u1')),7,cv2.INPAINT_TELEA).astype('f4')
S=sm(A,1.5)[...,None];D=(im-P)*S;SX,SY=X(258),Y(278);DY=64
def arr(m,p,u,l,w,al):v=np.array([-u[1],u[0]]);h=w*2.1;q=[p,p-u*h+v*w*1.55,p-u*h+v*w/2,p-u*l+v*w/2,p-u*l-v*w/2,p-u*h-v*w/2,p-u*h-v*w*1.55];z=np.zeros((H,W),'u1');cv2.fillPoly(z,[np.int32(np.round(np.array(q)*16))],int(255*np.clip(al,0,1)),cv2.LINE_AA,4);return np.maximum(m,z)
def paint(o,m,c,k=1.):s=cv2.GaussianBlur(m,(0,0),7).astype('f4')[...,None]/255;m=m.astype('f4')[...,None]/255*k;o=o*(1-.35*s);return o*(1-m)+np.float32(c)*m
IX=[int(i) for i in np.linspace(0,n_,15)[:-1]];IX=[i for i in IX if Cs[i,1]<Y(452)]
def frame(t):
    zb=1.0+.010*t;o=cv2.warpAffine(P,np.float32([[zb,0,540*(1-zb)-7*t],[0,zb,1920*(1-zb)+DY*.5+3*t]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    s=.93+.013*t;an=np.deg2rad(.75*np.sin(t*.9-.4));c_,n=np.cos(an)*s,np.sin(an)*s;px,py=X(290),Y(270);dx,dy=5*np.sin(t*.9+.6),DY-10*t+3*np.sin(t*1.7);M=np.float64([[c_,-n,px-c_*px+n*py+dx],[n,c_,py-n*px-c_*py+dy]]);o=o+cv2.warpAffine(D.astype('f4'),np.float32(M),(W,H),flags=cv2.INTER_LINEAR)
    sx,sy=M@np.array([SX,SY,1.]);d=np.hypot(gx-sx,gy-sy);o=o+(np.exp(-(d/(120+10*np.sin(t*3.1)))**2)*(20+9*np.sin(t*4.3)))[...,None]*np.float32([.78,.92,1.])
    a,b=np.zeros((H,W),'u1'),np.zeros((H,W),'u1');k1,k2,k3=sm3((t-.80)/.35),sm3((t-1.80)/.3),sm3((t-3.80)/.22)
    for j,i in enumerate(IX):
        q=M@np.r_[Cs[i],1.];u=M[:,:2]@N[i];u/=np.hypot(*u);ph=(t*1.25+j*.31)%1;a=arr(a,q+u*(14+44*(1-ph)**1.6),-u,92,15,k1*min(1,ph/.2)*min(1,(1-ph)/.25))
        if Cs[i,1]<Y(292):ph=(t*1.25+j*.31+.5)%1;b=arr(b,q-u*(16+34*(1-ph)**1.6),u,70,14,k2*min(1,ph/.2)*min(1,(1-ph)/.25))       # none where the word stands
    o=paint(o,a,(255,255,255));o=paint(o,b,(64,214,255));o=np.clip(o,0,255).astype('f4')
    if k1>0:paste(o,text_layer((('AIR',(255,255,255)),),104,800,900),188,905,.8+.2*k1,k1)
    if k3>0:x,y=M@np.array([X(290),Y(345),1.]);paste(o,text_layer((('HELIUM',ACC['yellow']),),124,800,900),x,y,.75+.25*k3,k3)
    return np.clip(o,0,255).astype('u1')
if __name__=='__main__':
    if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','fin.mp4'],stdin=subprocess.PIPE)
        for n in range(138):p.stdin.write(frame(n/24).tobytes())
        p.stdin.close();p.wait()

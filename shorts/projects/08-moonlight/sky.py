"""b7: the real Moon grows behind the man on the hill until it fills the whole sky.  sky.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('b7.png');f=im.astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');g=cv2.GaussianBlur(f.max(2),(0,0),.8)
# hill and man: everything darker than the Moon that hangs together with the ground
d=(g<96).astype('u1');d[:int(.70*H)]=0;band=np.zeros((H,W),'u1')
hill=np.interp(np.arange(W)/W,[0,.10,.20,.30,.40,.47,.53,.60,.68,.75,.82,.90,1],[.885,.860,.838,.823,.811,.806,.806,.812,.824,.838,.853,.866,.892])*H
fg=np.zeros((H,W),'u1');tops=np.zeros(W,'f4')
for x in range(W):
    c=np.where((g[:,x]<92)&(np.arange(H)>hill[x]-22))[0];top=c[0] if len(c) and abs(c[0]-hill[x])<40 else hill[x];tops[x]=top
med=np.array([np.median(tops[max(0,x-45):x+46]) for x in range(W)]);tops=np.where((abs(tops-med)>7)|(np.arange(W)<.36*W)|(np.arange(W)>.80*W),np.nan,tops);ok=~np.isnan(tops);co=np.polyfit((np.arange(W)[ok]/W-.5),tops[ok],4);sm=np.polyval(co,np.arange(W)/W-.5);sm=np.where(np.arange(W)<.34*W,hill+2,np.where(np.arange(W)>.82*W,hill+2,sm));sm=cv2.GaussianBlur(sm[None].astype('f4'),(0,0),22)[0];rg=np.random.default_rng(8);jag=sum(cv2.resize(rg.normal(0,1,(1,q)).astype('f4'),(W,1),interpolation=cv2.INTER_LINEAR)[0]*a for q,a in((90,1.6),(260,1.5),(700,1.2)));sm=sm+jag
fg[np.arange(H)[:,None]>=sm[None]]=1
man=np.zeros((H,W),'u1');bx=(slice(int(.718*H),int(.815*H)),slice(int(.455*W),int(.545*W)));man[bx]=(g[bx]<104).astype('u1');n,l,s_,_=cv2.connectedComponentsWithStats(np.maximum(man,fg));fg=(l==l[int(.95*H),int(.5*W)]).astype('u1');F=cv2.GaussianBlur(fg.astype('f4'),(0,0),.9)[...,None];dark=np.minimum(f,38)*np.array([1.0,.95,.95],'f4')
M=cv2.imread('moon4k.png').astype('f4');k=cv2.GaussianBlur(M.max(2),(0,0),3)>40;ys,xs=np.where(k);X,Y,R=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2-7
R4=cv2.resize(M[int(Y-R)-4:int(Y+R)+4,int(X-R)-4:int(X+R)+4],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);R4=np.clip(R4+1.1*(R4-cv2.GaussianBlur(R4,(0,0),3)),0,255);rn=np.random.default_rng(3);nz=sum(cv2.resize(rn.normal(0,1,(q,q)).astype('f4'),(R4.shape[1],R4.shape[0]),interpolation=cv2.INTER_CUBIC)*a for q,a in((420,3.2),(900,2.6),(1700,2.2)));R4=np.clip(R4+nz[...,None]*np.clip(R4/150,0,1),0,255);RX,RY,RR=R4.shape[1]/2,R4.shape[0]/2,R*2-1
st=np.zeros((H,W),'f4')
for _ in range(420):st[rn.integers(0,H),rn.integers(0,W)]=rn.random()**3*820
st=cv2.GaussianBlur(st,(0,0),.85)[...,None];ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));edge=np.clip(cv2.GaussianBlur(F[...,0],(0,0),5)-F[...,0],0,1)[...,None]
hz_=cv2.GaussianBlur(cv2.dilate(fg.argmax(0).astype('f4')[None],np.ones((1,131),'u1')),(0,0),30)[0]
def frame(t):
    q=np.clip(t/2.5,0,1);q=q*q*(3-2*q)*.72+q*.28;r=160*np.exp(np.log(1750/160)*q)*(1+.012*max(0,t-2.5));cy=(.37*(1-q)+.50*q)*H;cx=.5*W;kk=r/RR;A=np.float32([[kk,0,cx-RX*kk],[0,kk,cy-RY*kk]]);src=R4 if kk>.8 else cv2.GaussianBlur(R4,(0,0),min(9,.42/kk));m=cv2.warpAffine(src,A,(W,H),flags=cv2.INTER_LINEAR)
    d=np.hypot(xx-cx,yy-cy);a=np.clip((r-d)/1.4+.5,0,1)[...,None];sky=np.array([26,18,13],'f4')*(1.05-.3*(yy/H))[...,None]+st+(np.exp(-np.clip(d-r,0,None)/(40+.18*r))*(d>r-2))[...,None]*np.array([56,46,38],'f4');sky=sky+(np.exp(-np.clip(hz_[None]-yy,0,None)/230)*.9)[...,None]*np.array([86,52,27],'f4');o=sky*(1-a)+m*a*.98
    w=min(1.,(r/620)**1.2);fgc=dark*(.30+.70*w)+edge*np.array([120,118,112],'f4')*w*1.1*(1-F);o=o*(1-F)+fgc*F;o=o+edge*np.array([80,78,74],'f4')*w*.8*F;return np.clip(o+rn.normal(0,1.4,(H,W,1)),0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','sky.mp4'],stdin=subprocess.PIPE)
    for i in range(100):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

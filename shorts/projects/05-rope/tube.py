"""A carbon nanotube as an electron microscope would show it: the real lattice (armchair 9,9), bright edges, shallow focus, grain.  tube.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920;Q=1;a=1.42;n=9;rad=3*n*a/(2*np.pi)*1.0;L=46.
# graphene sheet, rolled: x around, y along the axis
pts=[];C=3*n*a
for i in range(-1,2*n+2):
    for j in range(-1,int(L/(a*np.sqrt(3)))+2):
        for bx,by in((0,0),(a,0)):
            x=1.5*a*i+bx;y=np.sqrt(3)*a*(j+.5*(i%2))+by
            if -1e-6<=x<C-1e-4 and 0<=y<=L:pts.append((x,y))
P=np.array(pts);th=P[:,0]/C*2*np.pi;X=np.stack([rad*np.cos(th),P[:,1]-L/2,rad*np.sin(th)],1)
D=np.linalg.norm(X[:,None]-X[None],axis=2);B=np.argwhere((D>.5)&(D<a*1.12));B=B[B[:,0]<B[:,1]];print(len(X),'atoms',len(B),'bonds')
rg=np.random.default_rng(2);dust=np.stack([rg.uniform(-26,26,60),rg.uniform(-44,44,60),rg.uniform(-14,34,60)],1);ds=rg.uniform(.12,.5,60)
def rot(ax,g):
    c,s=np.cos(g),np.sin(g);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def frame(t):
    R=rot('z',-.42)@rot('x',.62)@rot('y',.35+.42*t);V=X@R.T;S=dust@rot('z',-.1).T;cam=30-2.6*t;f=1500.
    pr=lambda v:(np.stack([W/2+v[:,0]*f/(cam-v[:,2]),H*.46+v[:,1]*f/(cam-v[:,2])],1),f/(cam-v[:,2]))
    p,k=pr(V);nrm=(X*[1,0,1]/rad)@R.T;im=np.zeros((H,W,3),'f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');bg=30+26*np.exp(-(((xx-W*.5)/W)**2+((yy-H*.45)/H)**2)*5);im[:]=(bg[...,None]*np.array([1.06,1.0,.94]))
    lay=[];z=V[:,2]
    for i,j in B:lay.append((min(z[i],z[j])*.5+max(z[i],z[j])*.5,0,i,j))
    for i in range(len(V)):lay.append((z[i]+.02,1,i,i))
    for q in range(len(dust)):lay.append((S[q,2],2,q,q))
    lay.sort(key=lambda r:r[0]);groups=[[],[],[],[],[]];zs=np.array([l[0] for l in lay]);foc=4.
    ed=np.quantile(zs,[.2,.42,.62,.86]);ps,ks=pr(S)
    for gi in range(5):
        lo=-1e9 if gi==0 else ed[gi-1];hi=1e9 if gi==4 else ed[gi];sub=[l for l,q in zip(lay,zs) if lo<=q<hi];c=np.zeros((H,W),'f4');al=np.zeros((H,W),'f4')
        for d,ty,i,j in sub:
            if ty==0:
                u,v=p[i],p[j];w=max(2,int(.46*(k[i]+k[j])/2));face=abs((nrm[i,2]+nrm[j,2])/2);lum=52+150*(1-face)**1.4+70*max(0,(nrm[i]+nrm[j])[0]*-.32+(nrm[i]+nrm[j])[1]*-.22+.12)+(d+8)*2.2;lum=float(np.clip(lum,26,245))
                A_=(int(u[0]*8),int(u[1]*8));B_=(int(v[0]*8),int(v[1]*8));cv2.line(al,A_,B_,1.,w+3,cv2.LINE_AA,3);cv2.line(c,A_,B_,lum*.62,w+3,cv2.LINE_AA,3);cv2.line(c,A_,B_,lum,max(1,int(w*.72)),cv2.LINE_AA,3);cv2.line(c,(A_[0]-w,A_[1]-w*2),(B_[0]-w,B_[1]-w*2),min(255.,lum*1.32),max(1,int(w*.25)),cv2.LINE_AA,3)
            elif ty==1:
                r=.42*k[i];face=abs(nrm[i,2]);lum=float(np.clip(66+150*(1-face)**1.4+(d+8)*2.4,30,250));cc=(int(p[i,0]*8),int(p[i,1]*8));cv2.circle(al,cc,int((r+1)*8),1.,-1,cv2.LINE_AA,3);cv2.circle(c,cc,int((r+1)*8),lum*.74,-1,cv2.LINE_AA,3);cv2.circle(c,cc,int(r*.82*8),lum,-1,cv2.LINE_AA,3);cv2.circle(c,(int((p[i,0]-r*.28)*8),int((p[i,1]-r*.32)*8)),int(r*.30*8),min(255.,lum*1.45),-1,cv2.LINE_AA,3)
            else:
                cc=(int(ps[i,0]*8),int(ps[i,1]*8));r=max(1.5,ds[i]*ks[i]*.5);cv2.circle(al,cc,int(r*8),.5,-1,cv2.LINE_AA,3);cv2.circle(c,cc,int(r*8),130.,-1,cv2.LINE_AA,3)
        m=np.mean([l[0] for l in sub]);s=.6+abs(m-foc)*.42;c=cv2.GaussianBlur(c*1.,(0,0),s);al=cv2.GaussianBlur(al,(0,0),s)[...,None];im=im*(1-al)+(c[...,None]*np.array([1.05,1.0,.95],'f4'))*np.where(al>.02,1,al*50)
    v=1-.5*np.clip((((xx-W/2)/W)**2+((yy-H/2)/H)**2)*2.1,0,1);im=im*v[...,None];im+=cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype('f4'),(0,0),.8)[...,None]*13;im=im+cv2.GaussianBlur(np.clip(im-150,0,None),(0,0),14)*.5
    return np.clip(im,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(480,853),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','tube.mp4'],stdin=subprocess.PIPE)
    for i in range(88):p.stdin.write(frame(i/24).tobytes())
    p.stdin.close();p.wait()

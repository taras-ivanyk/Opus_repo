"""the flying ship of Francesco Lana di Terzi (1670): it floats over the town, then its four copper balls crumple one after another and it sinks.  boat.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
from metal import Shell
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);im=load('g9.png').astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);k=2.2857;X=lambda x:x*k-8.6;Y=lambda y:y*k
a=load('../../gen/cut_03/g9.png').max(2).astype('f4')/255;a=np.clip((sm(a,.8)-.3)/.5,0,1);line=np.clip(1-np.abs(gx-X(243.5))/3.2,0,1)*(gy<Y(60));a=np.maximum(a,line*.8)*(1-0*line)
EL=[((310.3,415.4),(308.5,339.3),164.9,0),((760.1,402.2),(325.2,346.0),4.3,1),((402.4,319.0),(253.0,280.3),178.2,0),((423.4,544.),(212.6,212.6),0,0)]   # ellipse of every ball in the photo, whose reflections it shows
def emat(e):
    q=np.deg2rad(e[2]);r=np.float64([[np.cos(q),-np.sin(q)],[np.sin(q),np.cos(q)]]);return r@np.diag([e[1][0]/2,e[1][1]/2])@r.T
EM=[emat(e) for e in EL];RR=[np.sqrt(abs(np.linalg.det(m))) for m in EM]
def rad(i):
    v=np.linalg.inv(EM[i]);dx,dy=gx-EL[i][0][0],gy-EL[i][0][1];return np.hypot(v[0,0]*dx+v[0,1]*dy,v[1,0]*dx+v[1,1]*dy)
P=load('g9bg2.png').astype('f4')                                                          # the same town without the ship (edited by the picture model)
ALL=np.dstack([im*a[...,None],a]).astype('f4');cir=np.zeros((H,W),'f4')
for i in range(4):cir=np.maximum(cir,np.clip((1+9/RR[i]-rad(i))*RR[i]/2,0,1))
arm=((im.mean(2)<78)&(im[...,2]-im[...,0]<30)&(np.hypot((gx-548)/1.3,gy-388)<82)).astype('u1');n_,lb,st,_=cv2.connectedComponentsWithStats(arm);arm=np.isin(lb,[i for i in range(1,n_) if st[i,4]>400]);arm=np.clip((sm(arm,.9)-.25)/.4,0,1)
sail=((gx-120>413-(gy-480)*.309-1)&(gy>480)&(gx<585)).astype('f4');keep=np.maximum(arm,sm(sail,.8));b=a*(1-cir*(1-keep));SHIP=np.dstack([im*b[...,None],b]).astype('f4')
src=sm(im,1.0);Z=[]
for i,e in enumerate(EL):                                                             # the egg-shaped ball of the photo is pulled into a circle, drawn as a real 3D shell and pushed back into its own shape
    m=e[3];c0=np.float64(EL[m][0]);T=EM[m]/RR[m];A=np.dstack([src]);Q=np.float32(np.c_[T,c0-T@c0]);w=cv2.warpAffine(A,Q,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101);Z.append(Shell('shell_crush.npz',w,(c0[0],c0[1]),RR[m]))
def rot(i):
    q=np.random.default_rng(40+i).normal(0,1,4);q/=np.linalg.norm(q);w,x,y,z=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]],'f4')
RO=[rot(i) for i in range(4)];T1=2.70;DT=[0.,.34,.17,.50];ORD=[2,3,0,1]
def ball(i,k):
    S=Z[i];r=RR[i];n=int(2.3*r)+40;f=S.R/r;return S.draw(k,int(n*f),1 if f>1.3 else 2,RO[i]),EM[i]/S.R
def frame(t):
    v=t-T1;fall=0 if v<.12 else .5*860*(v-.12)**2*min(1,.45+(v-.12)/.8);dx,dy=13*np.sin(t*.95+.3),-9*np.sin(t*1.35)+fall;an=np.deg2rad(.7*np.sin(t*.95-.6)+(7.5*np.clip(v/1.1,0,1)**1.6*-1 if v>0 else 0));c,s=np.cos(an),np.sin(an);px,py=X(243),Y(300);G=np.float32([[c,-s,px-c*px+s*py+dx],[s,c,py-s*px-c*py+dy]])
    if v<0:l=cv2.warpAffine(ALL,G,(W,H),flags=cv2.INTER_LINEAR);o=P*(1-l[...,3:])+l[...,:3]
    else:
        o=P.copy();rear=np.zeros((H,W),"f4")
        for i in ORD:
            u=v-DT[i];kk=2+np.clip(u/.16,0,1)**.8*64+np.clip((u-.16)/.5,0,1)*50 if u>0 else 2.;L,E_=ball(i,kk);g_=np.clip(u/.3,0,1) if u>0 else 0;c0=np.float64(EL[i][0]);c1=c0+g_*np.float64([(30,8),(-50,2),(30,-22),(26,-8)][i]);sh=[1,1,.86-.20*g_,.84-.24*g_][i]
            L=L.copy();L[...,:3]*=sh;n=L.shape[0];A=np.float32(np.zeros((2,3)));A[:,:2]=G[:,:2]@E_;A[:,2]=G@np.array([*c1,1.])-A[:,:2]@np.array([n/2,n/2]);l=cv2.warpAffine(L,A,(W,H),flags=cv2.INTER_AREA)
            if i>1:rear=np.maximum(rear,l[...,3])
            if i==0:o=o*(1-.62*(cv2.GaussianBlur(l[...,3],(0,0),13)*rear*g_)[...,None])
            o=o*(1-l[...,3:])+l[...,:3]
        l=cv2.warpAffine(SHIP,G,(W,H),flags=cv2.INTER_LINEAR);o=o*(1-l[...,3:])+l[...,:3]
    j=sum(np.exp(-(v-d)/.08)*(v>=d) for d in DT)*5;z=1.02+.03*t;return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,.5*W*(1-z)+j*np.sin(t*83)],[0,z,.36*H*(1-z)+j*np.sin(t*97)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)*1.03,0,255).astype('u1')
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','boat.mp4'],stdin=subprocess.PIPE)
    from multiprocessing import Pool
    cv2.setNumThreads(1)
    with Pool(4) as q:
        for f in q.imap(frame,[n/24 for n in range(102)]):p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()

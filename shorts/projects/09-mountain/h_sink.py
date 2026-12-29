"""opening of the mountain video: the 20 km mountain gives way in the first second and sinks behind the clouds.  h_sink.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
D='';gy,gx=np.mgrid[0:H,0:W].astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);f=load(D+'mt.png').astype('f4');P=load(D+'mt_bg.png').astype('f4')      # the photo and the same photo without the mountain: their difference is its exact outline
d=np.abs(sm(f,2.2)-sm(P,2.2)).max(2);m=((d>15)&(gy>H*.27)).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),'u1'));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((41,41),'u1'));c_=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea);M=np.zeros((H,W),'u1');cv2.drawContours(M,[c_],-1,1,-1);a=np.clip((sm(cv2.erode(M,np.ones((7,7),'u1')),1.6)-.40)/.45,0,1)
top_=np.where(M.any(0),M.argmax(0),H);body=M.copy()
for x in range(W):body[top_[x]:,x]=1 if top_[x]<H else 0                                    # the mountain goes on below the clouds
q=(d<13)&(gy>H*.63);q=cv2.morphologyEx(q.astype('u1'),cv2.MORPH_OPEN,np.ones((9,9),'u1'));n_,l_,s_,_=cv2.connectedComponentsWithStats(q);F=np.isin(l_,[i for i in range(1,n_) if s_[i,4]>60000]);Fm=sm(F,9);Fm=np.clip((Fm-.30)/.45,0,1)[...,None]
rock=f.copy();dark=sm(np.where((body>0)&~(Fm[...,0]>.05),f.mean(2),np.nan_to_num(0)),1);w=cv2.GaussianBlur(((M>0)&(Fm[...,0]<.05)).astype('f4'),(0,0),40)+1e-3;fill=cv2.GaussianBlur(f*((M>0)&(Fm[...,0]<.05))[...,None].astype('f4'),(0,0),40)/w[...,None];rock=f*(1-Fm)+np.clip(fill,0,90)*Fm;ab=np.maximum(a,sm(cv2.erode(body,np.ones((9,9),'u1')),2.0)*(Fm[...,0]>0));A=np.dstack([rock*ab[...,None],ab]).astype('f4')
def frame(t):
    v=max(0,t-.45);d=430*(v/2.3)**1.7;j=(np.clip(v/.25,0,1)*(1.0+.6*np.sin(t*5)))*4.2;u_=np.clip(v/2.2,0,1);kx,ky=1+.16*u_,1-.20*u_;yb=H*.98;a=cv2.warpAffine(A,np.float32([[kx,0,.5*W*(1-kx)+j*np.sin(t*63)],[0,ky,yb*(1-ky)+.62*d+j*.7*np.sin(t*81)]]),(W,H),flags=cv2.INTER_LINEAR);o=P*(1-a[...,3:])+a[...,:3]
    puff=np.clip(v/1.6,0,1);c=cv2.warpAffine(np.dstack([f,Fm[...,0]]).astype('f4'),np.float32([[1+.05*puff,0,-.05*puff*W/2],[0,1+.05*puff,-.05*puff*H-26*puff]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);o=o*(1-c[...,3:])+c[...,:3]*c[...,3:]                                         # the clouds are pushed up and out
    z=1.03+.035*t;s_=np.clip(v/.2,0,1)*2.6;return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,.5*W*(1-z)+s_*np.sin(t*57)],[0,z,.55*H*(1-z)+s_*np.sin(t*71)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
if __name__=='__main__':
    if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(324,576),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
    else:
        from multiprocessing import Pool
        cv2.setNumThreads(1);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p',D+'h_sink.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as q:
            for x in q.imap(frame,[n/24 for n in range(72)]):p.stdin.write(x.tobytes())
        p.stdin.close();p.wait()

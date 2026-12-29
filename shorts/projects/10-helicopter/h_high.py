"""opening: the real helicopter (cut out of NASA footage) high above the clouds, then its engine goes out and it drops.  heli_hi.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
import json
gy,gx=np.mgrid[0:H,0:W].astype('f4');bg=load('hi_bg.png').astype('f4');J={int(k):v for k,v in json.load(open('hc/box.json')).items()};K=sorted(J);C={};T=1.02;rn=np.random.default_rng(6);PF=[(rn.uniform(0,.55),rn.normal(0,14),rn.normal(0,10),rn.uniform(.7,1.3),rn.uniform(-26,26)) for _ in range(34)]
sm3=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));Ls=np.poly1d(np.polyfit(K,[max(J[k][2:4]) for k in K],3))
def heli(n):
    k=min(K,key=lambda q:abs(q-n))
    if k not in C:
        i=cv2.imread(f'hc/{k:03d}.png',-1).astype('f4');a=np.clip((i[...,3]/255-.06)/.86,0,1);c=i[...,:3];c=c*1.18+10;up=np.clip(a-cv2.GaussianBlur(np.roll(a,9,0),(0,0),3),0,1);c=c+up[...,None]*np.float32([150,130,105]);C[k]=np.dstack([np.clip(c,0,255)*a[...,None],a]).astype('f4')
    return C[k],J[k][4]
def pose(t):
    v=max(0.,t-T);s=300+300*sm3(t/1.25)+40*v;x=690-150*sm3(t/1.2)-40*v;y=900-40*sm3(t/1.1)+6*np.sin(t*7)*(v==0)+.5*1500*max(0.,v-.06)**2;return x,y,s,-15*sm3(v/.9)*1.0
def frame(t):
    z=1.0+.02*t;o=cv2.warpAffine(bg,np.float32([[z,0,.5*W*(1-z)-9*t],[0,z,.55*H*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);x,y,s,an=pose(t);v=t-T
    if v>0:                                                     # a short puff when the flame goes out
        m=np.zeros((H,W),'f4')
        for t0,dx,dy,k,vx in PF:
            q=v-t0*.6
            if q<=0:continue
            X,Y,S,_=pose(T+t0*.6);X+=dx+S*.10+vx*q;Y+=dy-S*.14-120*q;r=(12+95*q**.7)*k;x0,x1,y0,y1=int(max(0,X-3*r)),int(min(W,X+3*r)),int(max(0,Y-3*r)),int(min(H,Y+3*r))
            if x1>x0 and y1>y0:m[y0:y1,x0:x1]=np.maximum(m[y0:y1,x0:x1],np.exp(-((gx[y0:y1,x0:x1]-X)**2+(gy[y0:y1,x0:x1]-Y)**2)/(r*r))*.62*np.exp(-q/.55))
        o=o*(1-m[...,None])+np.float32([196,190,186])*m[...,None]
    n_=t*23.976 if v<=0 else T*23.976+5.0*(1-np.exp(-v/.45));i,L=heli(n_);f=s/(1000*Ls(n_)/L)      # with the engine out the rotor slows down
    a=np.deg2rad(an);A=np.float32([[f*np.cos(a),-f*np.sin(a),0],[f*np.sin(a),f*np.cos(a),0]]);A[:,2]=np.array([x,y])-A[:,:2]@np.array([500,500]);l=cv2.warpAffine(i,A,(W,H),flags=cv2.INTER_AREA if f<1 else cv2.INTER_LINEAR);o=o*(1-l[...,3:])+l[...,:3]
    j=np.exp(-v/.09)*7 if v>0 else .8;return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[1.02,0,-.01*W+j*np.sin(t*97)],[0,1.02,-.01*H+j*np.sin(t*83)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
if __name__=='__main__':
    if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(324,576),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','h_high.mp4'],stdin=subprocess.PIPE)
        for n in range(62):p.stdin.write(frame(n/24).tobytes())
        p.stdin.close();p.wait()

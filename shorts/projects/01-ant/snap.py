"""the thin legs of the giant break at the knee: the body drops, the lower halves fall outwards, dust and splinters.  snap.py [seconds ... preview]"""
import sys as _s;_a=_s.argv[1:];_s.argv=['x','fix1','0'];exec(open('fix.py').read().split("NB=near(1.42) if")[0]);_s.argv=['x']+_a
from giant import seg
I=163.;LOW=[((278,292),(195,390),(112,438),-122,8.6),((548,352),(541,500),(533,596),-84,8.2),((822,342),(872,408),(916,430),124,8.2)];FARL=[((236,300),(215,352),(199,396),-100),((449,300),(441,352),(434,400),88),((716,316),(732,360),(748,406),92)]
src=giant.ant(I);PM=np.dstack([src[...,:3]*src[...,3:],src[...,3]]).astype('f4');yy,xx=np.mgrid[0:700,0:1280].astype('f4')
def band(P,r):
    d=np.full((700,1280),1e9,'f4')
    for p,q in zip(P,P[1:]):
        v=np.array(q,'f4')-p;u=np.clip(((xx-p[0])*v[0]+(yy-p[1])*v[1])/(v@v),0,1);d=np.minimum(d,np.hypot(xx-p[0]-u*v[0],yy-p[1]-u*v[1]))
    return np.clip((r-d)/2+.5,0,1)
parts=[];rest=PM.copy()
for k,(a,b,c,sg,w) in enumerate(LOW):
    m=band([a,b,c],15)*np.clip(((xx-a[0])*(c[0]-a[0])+(yy-a[1])*(c[1]-a[1]))/np.hypot(c[0]-a[0],c[1]-a[1])/2+.5,0,1);parts.append((rest*m[...,None],a,c,sg));rest=rest*(1-m[...,None])
m=np.zeros((700,1280),'f4')
for a,b,c,sg in FARL:
    q=band([a,b,c],13)*np.clip((yy-a[1])/3+.5,0,1);m=np.maximum(m,q);parts.append((rest*q[...,None]*np.array([.8,.8,.8,1],'f4'),a,c,sg))
rest=rest*(1-m[...,None]);r=np.random.default_rng(9);DU=[];CH=[]
for a,b,c,sg in FARL+[x[:4] for x in LOW]:
    for k in range(4):CH.append((a[0]+r.uniform(-8,8),a[1]+r.uniform(-14,14),r.uniform(-330,330),r.uniform(-520,-40),r.uniform(3,8.5),r.uniform(-10,10),r.uniform(0,.05)))
for k in range(64):x=r.uniform(120,960);DU.append(dict(t=.30+r.uniform(0,.12),l=r.uniform(.8,1.5),x=SX+.88*x,y=SY+.88*(430+r.uniform(-14,40)),vx=(x-540)*r.uniform(.15,.55),vy=-r.uniform(20,150),r0=16,r1=r.uniform(60,150),a=r.uniform(.22,.5),p=r.uniform(0,900)))
def frame(t):
    T=.05;u=np.clip((t-T)/.26,0,1);dr=112*u*u-(9*np.exp(-(t-.31)/.09)*np.cos((t-.31)*34) if t>.31 else 0);tr=2.2*np.sin(t*90) if t<T else 0;O=np.zeros((700,1280,4),'f4')
    for j in list(range(3,6))+[None]+list(range(0,3)):
        if j is None:l=cv2.warpAffine(rest,np.float32([[1,0,tr],[0,1,dr]]),(1280,700));O=O*(1-l[...,3:])+l;continue
        P,a,c,sg=parts[j];v=np.clip((t-T-.02*(j%3))/.52,0,1);an=sg*(.06*(v>0)+.94*v**1.8);M=cv2.getRotationMatrix2D(c,-an,1);M[1,2]+=6*v;l=cv2.warpAffine(P,M.astype('f4'),(1280,700),flags=cv2.INTER_LINEAR);O=O*(1-l[...,3:])+l          # the lower half turns about its foot
    A=np.dstack([O[...,:3]/np.maximum(O[...,3:],1e-3),O[...,3]]);o=stand(breeze(t),I,.88,SX,SY,A=A,hide=40);o=np.clip(o,0,255).astype('u1')
    for x,y,vx,vy,s,w,t0 in CH:
        q=t-T-t0
        if q<0:continue
        X,Y=SX+.88*x+vx*q,SY+.88*y+vy*q+900*q*q
        if Y>SY+.88*470:continue
        a=w*q;P=np.array([[-s*2.3,-s*.22],[s*1.4,-s*.42],[s*2.6,s*.05],[s*.6,s*.34],[-s*1.8,s*.30]]);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);cv2.fillPoly(o,[np.round((P@R.T+(X,Y))*8).astype('i4')],(26,24,44),cv2.LINE_AA,3)
    return cam(puffs(o.astype('f4'),t,DU,(138,176,210)),1.10+.05*t,.44*W,.56*H)
if __name__=='__main__':
    if _a:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)).astype('u1')[700:1500,60:1020],(640,533),interpolation=cv2.INTER_AREA) for t in _a]),[1,90])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','snap.mp4'],stdin=subprocess.PIPE)
        for n in range(38):p.stdin.write(frame(n/30).astype('u1').tobytes())
        p.stdin.close();p.wait()

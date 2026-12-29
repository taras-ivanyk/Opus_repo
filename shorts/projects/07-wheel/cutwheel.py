"""cuts the wheel, its hub, one arm and one iron ball out of two photos (all premultiplied BGRA, float16) -> parts.npz.
The wheel is seen a little from the left: its middle is moved back into the centre of the rim, otherwise it would wobble when it turns."""
import cv2,numpy as np
im=cv2.imread('w20bx.png').astype('f4');cx,cy,R,Ri=1080.1,1882.3,939.3,826.;sx,sy=27.,1.;S=int(R)+16
yy,xx=np.mgrid[-S:S,-S:S].astype('f4');r=np.hypot(xx,yy);k=np.clip(1-r/Ri,0,1);f=cv2.remap(im,cx+xx+sx*k,cy+yy+sy*k,cv2.INTER_CUBIC)
sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);lum=f@np.float32([.114,.587,.299]);warm=f[...,2]-f[...,0]
wood=((sm(warm,1.5)>34)&(sm(lum,1.5)>62)&(r<Ri+4)).astype('u1');wood=cv2.morphologyEx(cv2.morphologyEx(wood,cv2.MORPH_OPEN,np.ones((9,9),'u1')),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25)))
sp=np.zeros((2*S,2*S),'u1')
for n in range(8):
    th=n*np.pi/4;u=np.array([np.sin(th),-np.cos(th)]);v=np.array([np.cos(th),np.sin(th)]);d=np.arange(-95,96);E=[]
    for q in np.arange(235,805,5):
        run=cv2.remap(wood.astype('f4'),(S+u[0]*q+v[0]*d)[None].astype('f4'),(S+u[1]*q+v[1]*d)[None].astype('f4'),1)[0]>.5;c0=np.where(run)[0]
        if len(c0)>25:E.append((q,d[c0[0]],d[c0[-1]]))
    E=np.array(E,'f8');L=[]
    for j,side in((1,-1),(2,1)):
        best=(-1,0,0)
        for a in range(0,len(E),3):
            for b in range(a+20,len(E),5):
                m_=(E[b,j]-E[a,j])/(E[b,0]-E[a,0]);c_=E[a,j]-m_*E[a,0];z=int((np.abs(E[:,j]-m_*E[:,0]-c_)<2).sum())+.02*side*(c_+m_*520)
                if z>best[0]:best=(z,m_,c_)
        L.append(best[1:])
    if n==0:L[0]=(L[1][0],L[1][1]-79)                        # a dark post stands right behind this spoke
    if n==5:L[1]=(L[0][0],L[0][1]+66)                        # its upper side lies in the shade
    w0,w1=[L[1][0]*q+L[1][1]-L[0][0]*q-L[0][1] for q in(240,800)];print(n,'width near hub %.0f, near rim %.0f'%(w0,w1),'middle %.0f %.0f'%((L[1][0]*240+L[1][1]+L[0][0]*240+L[0][1])/2,(L[1][0]*800+L[1][1]+L[0][0]*800+L[0][1])/2))
    P=[(S+u[0]*q+v[0]*(m_*q+c_),S+u[1]*q+v[1]*(m_*q+c_)) for q,(m_,c_) in((150,L[0]),(Ri+6,L[0]),(Ri+6,L[1]),(150,L[1]))];cv2.fillPoly(sp,[np.int32(np.round(np.array(P)*16))],255,cv2.LINE_AA,4)
rim=np.clip((R-2-r)/2+.5,0,1)*np.clip((r-Ri)/2.5+.5,0,1);m=np.maximum(rim,sm(sp/255.,1.0)*(r<Ri+4))
# even light on the rim: its own shading by angle is taken out here, wheel.py puts the light of the room back
an=np.arange(720)*np.pi/360;v=np.mean([cv2.remap(lum,(S+q*np.sin(an))[None].astype('f4'),(S-q*np.cos(an))[None].astype('f4'),1)[0] for q in range(845,925,5)],0);v=np.fft.irfft(np.fft.rfft(v)*(np.arange(361)<6),720);print('rim light, every 45 deg from the top',np.round(v[::90]))
A=np.mod(np.arctan2(xx,-yy),2*np.pi)*360/np.pi;lv=cv2.remap(np.r_[v,v[:2]].astype('f4')[None],A.astype('f4'),np.zeros_like(A,'f4'),1);mean=float(v.mean());g=np.clip(mean/lv,.6,1.6);w_=np.clip((r-250)/500,0,1);f2=f*(1+(g-1)*w_)[...,None]
l2=f2@np.float32([.114,.587,.299]);md=sm(l2*(rim>.5),14)/np.maximum(sm(rim>.5,14),1e-3);sl=((l2<.66*md)&(r>R*.905)&(r<R-1)).astype('u1');sl=cv2.dilate(cv2.morphologyEx(sl,cv2.MORPH_OPEN,np.ones((3,3),'u1')),np.ones((7,7),'u1'));sl[r<R*.90]=0;f2=cv2.inpaint(f2.clip(0,255).astype('u1'),sl*255,7,cv2.INPAINT_TELEA).astype('f4')          # slit
WHEEL=np.dstack([f2*m[...,None],m]);LIGHT=np.r_[v/mean,v[:1]/mean]
# hub: lit from a fixed side, so it does not turn; its bolts do
hx,hy,hr=1112.,1882.,184;h=hr+12;c=im[int(hy)-h:int(hy)+h,int(hx)-h:int(hx)+h].copy();y,x=np.mgrid[-h:h,-h:h];q=np.hypot(x,y);bm=np.zeros(c.shape[:2],'u1')
B0=[(968,1881),(1161,1757),(1161,2006),(1236,1884),(1041,2000)]
for bx,by in B0:cv2.circle(bm,(int(bx-hx+h),int(by-hy+h)),27,255,-1)
c2=cv2.inpaint(c.clip(0,255).astype('u1'),bm,7,cv2.INPAINT_TELEA).astype('f4');nz=np.random.default_rng(1).normal(0,2.,c2.shape[:2]+(1,));c2=c2+nz*(sm(bm/255.,3)[...,None]);a=np.clip((hr-q)/2+.5,0,1);HUB=np.dstack([c2*a[...,None],a]).astype('f4')
bx,by=968,1881;b=26;c=im[by-b:by+b,bx-b:bx+b];y,x=np.mgrid[-b:b,-b:b];a=np.clip((19-np.hypot(x,y))/2+.5,0,1);BOLT=np.dstack([c*a[...,None],a]).astype('f4')
# arm and ball
w=cv2.imread('w21x.png').astype('f4');gl=sm(w@np.float32([.114,.587,.299]),1.2);wr=sm(w[...,2]-w[...,0],1.5);T=[];
for X in range(230,1100,4):
    col=gl[420:760,X];t=np.gradient(col);top=420+int(np.argmin(t[:160]));cw=wr[top+30:760,X];bot=top+30+int(np.argmax(cw<16)) if (cw<16).any() else top+150;T.append((X,top,bot))
T=np.array(T,'f8');lt=np.polyfit(T[:,0],T[:,1],1);
for _ in range(3):e=np.abs(np.polyval(lt,T[:,0])-T[:,1]);lt=np.polyfit(T[e<=np.percentile(e,70)][:,0],T[e<=np.percentile(e,70)][:,1],1)
lb=np.polyfit(T[:,0],T[:,2],1)
for _ in range(3):e=np.abs(np.polyval(lb,T[:,0])-T[:,2]);lb=np.polyfit(T[e<=np.percentile(e,70)][:,0],T[e<=np.percentile(e,70)][:,2],1)
lt=np.polyfit([230,1000],[499,498],1);lb=np.polyfit([230,1000],[664,650],1);print('arm edges at 230 and 1000:',np.polyval(lt,[230,1000]).round(),np.polyval(lb,[230,1000]).round())
np.savez('raw_arm.npz',w=w.astype('u1'),lt=lt,lb=lb);np.savez_compressed('wheel.npz',WHEEL=WHEEL.astype('f2'),LIGHT=LIGHT,HUB=HUB.astype('f2'),BOLT=BOLT.astype('f2'),R=R)
o=WHEEL[...,:3]+np.array([180,60,200],'f4')*(1-WHEEL[...,3:]);o[S-h:S+h,S-h:S+h]=o[S-h:S+h,S-h:S+h]*(1-HUB[...,3:])+HUB[...,:3];cv2.imwrite('t.jpg',np.hstack([cv2.resize(o,(800,800),interpolation=cv2.INTER_AREA),o[S-60:S+740,S-760:S+40],o[S-840:S-40,S-300:S+300]]).clip(0,255).astype('u1'),[1,88])

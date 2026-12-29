"""r8: inside the end of the cable the solar system really turns.  solar.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
im=cv2.imread('r8.png');h,w=im.shape[:2];k_=np.zeros((h,w),'u1');cv2.circle(k_,(298,738),16,255,-1);cv2.circle(k_,(332,720),10,255,-1);im=cv2.inpaint(im,k_,5,cv2.INPAINT_TELEA);S=1080/w*1.02;W,H=1080,1920;T=np.float32([[S,0,(W-w*S)/2],[0,S,(H-h*S)/2]]);big=cv2.warpAffine(im,T,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101).astype('f4')
cx,cy=442*S+T[0,2],720*S+T[1,2];R=128*S;yy,xx=np.mgrid[0:H,0:W].astype('f4');rr=np.hypot(xx-cx,yy-cy);m=cv2.GaussianBlur((rr<R).astype('f4'),(0,0),9)[...,None];dark=np.clip((46-cv2.GaussianBlur(big.max(2),(0,0),2))/20,0,1);old=(rr<R*.80);m=np.maximum(m*np.maximum(dark,old)[...,None],0)
rng=np.random.default_rng(7);st=np.zeros((H,W),'f4')
for _ in range(90):
    a,b=rng.random()*2*np.pi,R*np.sqrt(rng.random());st[int(cy+b*np.sin(a)),int(cx+b*np.cos(a))]=rng.random()**3*900
st=cv2.GaussianBlur(st,(0,0),.9);tilt=.40;rot=np.deg2rad(-14)
P=[(.17,1.9,2.4,(150,170,190)),(.24,1.5,3.0,(150,205,235)),(.32,1.2,3.1,(225,170,110)),(.40,1.0,2.7,(90,120,225)),(.55,.62,6.2,(140,180,215)),(.70,.46,5.4,(150,200,225)),(.83,.33,4.2,(225,215,160)),(.95,.26,4.1,(230,140,80))]
def frame(t):
    L=np.zeros((H,W,3),'f4');Q=4;c0,s0=np.cos(rot),np.sin(rot);x0,y0=int(cx-R-20),int(cy-R-20);n=int(2*R+40);O=np.zeros((n*Q//2,n*Q//2,3),'f4');k=Q/2
    pt=lambda a,r:(((cx-x0)+(np.cos(a)*r*c0-np.sin(a)*r*tilt*s0))*k,((cy-y0)+(np.cos(a)*r*s0+np.sin(a)*r*tilt*c0))*k)
    for r,_,_,_ in P:cv2.polylines(O,[np.array([pt(a,r*R) for a in np.linspace(0,2*np.pi,160)],'f4').round().astype('i4')],True,(196.,172.,150.),3,cv2.LINE_AA)
    for i,(r,v,q,col) in enumerate(P):
        q=q if q<5 else q*.82;col=tuple(min(255.,c*1.12) for c in col)
        a=1.3+i*2.1+v*t*.55;x,y=pt(a,r*R);lit=.62+.38*np.sin(a);cv2.circle(O,(int(x*16),int(y*16)),int(q*k*16*1.95),tuple(float(z)*lit for z in col),-1,cv2.LINE_AA,4)
        if i==5:cv2.ellipse(O,(int(x),int(y)),(int(q*k*3.9),int(q*k*1.15)),-14,0,360,(170.,214.,236.),4,cv2.LINE_AA)
    L[y0:y0+n,x0:x0+n]=cv2.resize(O,(n,n),interpolation=cv2.INTER_AREA)
    f=1+.05*np.sin(t*7)+.03*np.sin(t*17);g=np.exp(-(rr/(R*.055))**2)*330+np.exp(-rr/(R*.11))*150*f+np.exp(-rr/(R*.36))*34*f;sun=np.dstack([g*.62,g*.86,g])
    return np.clip(big*(1-m)+(st[...,None]+L+sun)*m+sun*(1-m)*.35,0,255).astype('u1')
A=sys.argv[1:]
if A:
    F=[frame(float(t)) for t in A];cv2.imwrite('t1.jpg',np.hstack([cv2.resize(F[0],(450,800),interpolation=cv2.INTER_AREA)]+[cv2.resize(f[int(cy-R-60):int(cy+R+60),int(cx-R-60):int(cx+R+60)],(800,800)) for f in F]))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','solar.mp4'],stdin=subprocess.PIPE)
    for i in range(104):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

"""d6: the nonsense digits go, the needle is cut out and swings from the cold side into the red.  gauge.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
im=cv2.imread('d6.png');h,w=im.shape[:2];Z=lambda P:np.array([[x/2.4+140,y/2.4+410] for x,y in P],'f4');px,py=593/2.4+140,632/2.4+410
def poly(P,grow=0):
    m=np.zeros((h,w),'u1');cv2.fillPoly(m,[np.round(Z(P)*16).astype('i4')],255,cv2.LINE_AA,4);return cv2.dilate(m,np.ones((grow,grow),'u1')) if grow else m
dig=np.zeros((h,w),'u1')
for x0,y0,x1,y1 in((234,568,274,640),(328,352,392,428),(560,258,614,342),(790,350,856,424),(884,550,946,622),(836,752,886,820),(452,874,512,948),(440,944,512,990),(522,936,676,982),(696,912,760,956),(748,924,802,970)):
    a,b=Z([(x0,y0),(x1,y1)]);dig[int(a[1]):int(b[1])+1,int(a[0]):int(b[0])+1]=255
# keep the red band: only its cream surroundings are repaired
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);red=((hsv[...,0]<8)|(hsv[...,0]>172))&(hsv[...,1]>110);red=cv2.dilate(red.astype('u1'),np.ones((3,3),'u1'))>0;g=cv2.cvtColor(im,6);loc=cv2.GaussianBlur(cv2.medianBlur(g,31),(0,0),3)
ink=((loc.astype('i4')-g)>13)&(dig>0)&~red;ink=cv2.dilate(ink.astype('u1'),np.ones((7,7),'u1'))*255;ink[red]=0
P=cv2.inpaint(im,ink,5,cv2.INPAINT_TELEA).astype('f4')
# the dial without the needle: the colour of every ring is taken from a free angle
nd=np.maximum(poly([(706,410),(800,404),(812,440),(806,482),(742,506),(706,532),(648,602),(600,585),(685,478)],9),poly([(496,694),(560,646),(600,684),(535,722),(504,716)],9));yy,xx=np.mgrid[0:h,0:w].astype('f4');rr=np.hypot(xx-px,yy-py);an=np.degrees(np.arctan2(xx-px,-(yy-py)))
F=P.copy();w1=np.clip((an-12)/(56-12),0,1)[...,None]
def ring(r,a0,a1):
    q=(an>a0)&(an<a1)&(nd==0)&(abs(rr-r)<1.6);return np.median(P[q],0) if q.sum()>2 else None
for sel,A1,A2 in((yy<py,(5,16),(53,59)),(yy>=py,(-175,-150),(-112,-100))):
    m=(nd>0)&sel
    for r in range(int(rr[m].min()),int(rr[m].max())+2):
        k=m&(abs(rr-r)<=.75);near=r<40;c1=ring(r,*((-60,-25) if near else A1)) if A1[0]>0 else ring(r,*((120,165) if near else A1));c2=ring(r,*((62,100) if near else A2)) if A1[0]>0 else ring(r,*((-95,-70) if near else A2))
        c1=c2 if c1 is None else c1;c2=c1 if c2 is None else c2
        if c1 is not None:F[k]=(c1*(1-w1)+c2*w1)[k] if A1[0]>0 else (c1+c2)/2
d=im.astype('f4')-cv2.GaussianBlur(im.astype('f4'),(0,0),2);s=d[690:735,300:360].std();n=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(h,w)).astype('f4'),(0,0),.8)[...,None];n=n/n.std()*s
mir=cv2.warpAffine(P.astype('f4'),np.float32([[-1,0,2*px],[0,1,0]]),(w,h),flags=cv2.INTER_LINEAR);zone=((an>13)&(an<66)&(rr>112/2.4)&(rr<290/2.4)).astype('f4');zone=cv2.GaussianBlur(zone,(0,0),2.5)[...,None];gain=np.median(P[(an>4)&(an<10)&(rr>55)&(rr<90)],0)/np.median(P[(an<-4)&(an>-10)&(rr>55)&(rr<90)],0);F=F*(1-zone)+mir*gain*zone;P=P*(1-zone)+mir*gain*zone
m=cv2.GaussianBlur(cv2.dilate(nd,np.ones((3,3),'u1')).astype('f4')/255,(0,0),1.5)[...,None];P=P*(1-m)+(cv2.GaussianBlur(F,(0,0),1.2)+n*.45)*m;P=np.where((ink>0)[...,None],P+n*.4,P)
A=cv2.GaussianBlur(np.maximum(poly([(716,420),(788,415),(799,438),(794,470),(738,494),(702,520),(642,592),(612,578),(692,480)]),poly([(507,690),(562,656),(592,682),(532,708),(510,706)])).astype('f4')/255,(0,0),.9)
hub=cv2.GaussianBlur((rr<58/2.4).astype('f4'),(0,0),.8)[...,None];lay=np.dstack([im.astype('f4')*A[...,None],A])
S=1080/w*1.02;W,H=1080,1920;T=np.float32([[S,0,(W-w*S)/2],[0,S,(H-h*S)/2]])
# the steam rises all the time: two copies drift upwards, half a period apart, one fades in while the other fades out
hs=cv2.cvtColor(np.clip(P,0,255).astype('u1'),cv2.COLOR_BGR2HSV);sm=((hs[...,2]>118)&(hs[...,1]>62)&(hs[...,0]>5)&(hs[...,0]<27)&(rr>305/1.0*.0+ (np.hypot(xx-389,yy-659)*0))).astype('f4');sm*=(np.hypot(xx-389,yy-656)>238)&(yy>150)&(yy<900);sm=cv2.morphologyEx(sm.astype('u1'),cv2.MORPH_OPEN,np.ones((9,9),'u1'));sm=cv2.GaussianBlur(cv2.dilate(sm,np.ones((41,41),'u1')).astype('f4'),(0,0),17);sm*=np.clip((np.hypot(xx-389,yy-656)-232)/14,0,1)*np.clip((yy-120)/90,0,1);sm=np.clip(sm*1.15,0,1)[...,None]
Pw=P.astype('f4');ring_=np.hypot(xx-389,yy-656)<240;Pin=cv2.inpaint(np.clip(cv2.resize(Pw,None,fx=.25,fy=.25),0,255).astype('u1'),(cv2.resize(ring_.astype('u1'),None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST)*255),5,cv2.INPAINT_TELEA);Pin=cv2.resize(Pin,(w,h),interpolation=cv2.INTER_CUBIC).astype('f4');Pb=np.where(ring_[...,None],Pin,Pw)
def steam(t):
    o=0
    for j in (0,1):
        ph=(t/1.7+j*.5)%1;wg=1-abs(2*ph-1);dy=(ph-.5)*92;dx=9*np.sin(yy/47+t*1.3+j*2)+5*np.sin(yy/21-t*2.1+xx/60);o=o+wg*cv2.remap(Pb,(xx+dx*(.4+ph)).astype('f4'),(yy+dy).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return Pw*(1-sm)+o*sm
ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def frame(t):                                               # rests at the start of the red on '100', then jumps to the stop on '180'
    a=-152+38*ez((t-.35)/1.55)+(1.6*np.exp(-(t-1.9)/.3)*np.sin((t-1.9)*17) if t>1.9 else 0);J=4.05
    if t>J:q=t-J;a=-114+(132*min(1,(q/.42)**1.6) if q<.42 else 132-9*np.exp(-(q-.42)/.22)*abs(np.sin((q-.42)*21)))
    a+=.5*np.sin(t*23)+.35*np.sin(t*37+1)+(.9*np.sin(t*61) if t>J+.5 else 0)
    M=cv2.getRotationMatrix2D((px,py),-a,1);l=cv2.warpAffine(lay,M,(w,h),flags=cv2.INTER_CUBIC);sh=cv2.GaussianBlur(np.roll(l[...,3],(5,4),(0,1)),(0,0),5)[...,None]*.45;o=steam(t)*(1-sh*.8);o=o*(1-l[...,3:])+l[...,:3];o=o*(1-hub)+im*hub
    return np.clip(cv2.warpAffine(o,T,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255).astype('u1')
if len(sys.argv)>1:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t))[560:1300,150:930],None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA) for t in sys.argv[1:]]))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','gauge.mp4'],stdin=subprocess.PIPE)
    for n_ in range(166):p.stdin.write(frame(n_/30).tobytes())
    p.stdin.close();p.wait()

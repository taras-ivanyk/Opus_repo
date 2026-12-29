"""a3: the thin legs bend and tremble under the weight, chips break off, dust at the feet.  crack.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('a3.png');yy,xx=np.mgrid[0:H,0:W].astype('f4');X,Y=xx/W,yy/H
L1=[(.25,.05),(.37,.24),(.51,.50),(.58,.66),(.62,.78),(.68,.90)];L2=[(.57,.08),(.655,.22),(.765,.47),(.81,.64),(.90,.75),(1.0,.82)]
def leg(L,w):
    P=np.array(L);c=np.interp(Y,P[:,1],P[:,0]);return np.exp(-((X-c)/w)**2)
A1=leg(L1,.075)*np.exp(-((Y-.665)/.115)**2);A2=leg(L2,.075)*np.exp(-((Y-.60)/.12)**2);S=np.clip((.86-Y)/.80,0,1)*np.clip((.90-Y)/.05,0,1)
r=np.random.default_rng(8);N=np.zeros((H,W),'f4')
for i,(a,b) in enumerate(((14,8),(28,16),(56,32),(112,63),(224,126))):N+=cv2.resize(r.normal(0,1,(a,b)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*.62**i
N=(N-N.mean())/N.std();PU=[]
for i in range(40):
    k=i%2;PU.append(dict(x=(.66,.93)[k]+r.uniform(-.07,.07),y=(.885,.80)[k]+r.uniform(-.01,.015),vx=r.uniform(-.13,.13),vy=-r.uniform(.02,.11),r0=r.uniform(18,34),r1=r.uniform(80,170),a=r.uniform(.25,.55),l=r.uniform(1.0,1.8),ph=r.uniform(0,900),t=r.uniform(-.7,2.6)))
CH=[dict(x=(.603,.815)[i%2]*W+r.uniform(-14,14),y=(.735,.645)[i%2]*H+r.uniform(-22,22),vx=r.uniform(-190,230),vy=r.uniform(-330,-40),s=r.uniform(3,8),w=r.uniform(-9,9),t=(.95,1.75,2.35)[i%3]+r.uniform(0,.10),p=r.uniform(3,6)) for i in range(39)]
def frame(t):
    g=np.clip(t/2.9,0,1)**1.4;k=lambda t0,a:a*np.exp(-(t-t0)/.12)*np.sin((t-t0)*46) if t>t0 else 0;j=k(.95,10)+k(1.75,13)+k(2.35,15);sh=1.6*np.sin(t*31)*g+1.1*np.sin(t*47+1)*g
    dx=A1*(30*g+j+sh)+A2*(26*g-j*.8-sh);dy=-S*(20*g+abs(j)*.35)
    o=cv2.remap(im,(xx-dx).astype('f4'),(yy+dy).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101).astype('f4');B=np.zeros((H,W),'f4')
    for p in PU:
        q=(t-p['t'])/p['l']
        if not 0<q<1:continue
        e=1-np.exp(-2.6*q);cx,cy=(p['x']+p['vx']*e)*W,(p['y']+p['vy']*e)*H;R=p['r0']+(p['r1']-p['r0'])*e;x0,x1,y0,y1=max(0,int(cx-1.7*R)),min(W,int(cx+1.7*R)),max(0,int(cy-1.3*R)),min(H,int(cy+1.3*R))
        if x1-x0<4 or y1-y0<4:continue
        gx,gy=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1];z=np.exp(-((gx-cx)/(.80*R))**2-((gy-cy)/(.62*R))**2);n=N[((gy-cy*.8+p['ph'])%H).astype(int),((gx-cx*.8+p['ph']*1.7)%W).astype(int)];a=np.clip(z*(1+.42*n),0,1)*p['a']*np.clip(q*10,0,1)*(1-q)**1.2;B[y0:y1,x0:x1]=1-(1-B[y0:y1,x0:x1])*(1-a)
    o=o*(1-B[...,None])+np.array([150,188,214],'f4')*B[...,None];o=np.clip(o,0,255).astype('u1')
    for c in CH:
        q=t-c['t']
        if q<0:continue
        x,y=c['x']+c['vx']*q,c['y']+c['vy']*q+620*q*q
        if y>.90*H:continue
        a=c['w']*q;s=c['s'];P=np.array([[-s,-s*.5],[s*.9,-s*.7],[s*.6,s*.6],[-s*.7,s*.5]]);R_=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);cv2.fillPoly(o,[np.round((P@R_.T+(x,y))*8).astype('i4')],(24,22,24),cv2.LINE_AA,3)
    z=1.03+.035*t;CX,CY=.60*W,.70*H;return cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','crack.mp4'],stdin=subprocess.PIPE)
    for i in range(98):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

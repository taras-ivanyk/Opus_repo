"""b11: steam keeps rising from the kettle, the lens glints.  kettle.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
P=load('b11c.png').astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')      # the photo without steam; the real Moon hangs in the free sky
# the loop on the side of the pot goes: clean glass (smooth colour from around it, fine streaks from further right), the pot keeps its own sharp outline
def poly(p,s=.7):
    a=np.zeros((H,W),'u1');cv2.fillPoly(a,[np.round(np.array(p,'f4')*16).astype('i4')],255,cv2.LINE_AA,4);return cv2.GaussianBlur(a.astype('f4')/255,(0,0),s)
pot=poly([(540,848),(560,849),(572,852),(578,856),(579.5,859),(576,862),(571.5,863),(571,879),(574,883.5),(578,887),(584.5,891.5),(590.5,897.5),(595,904.5),(599,912.5),(601.7,921),(603.2,931),(603.6,945),(603,956),(601,966),(596,980),(540,980)]);loop=poly([(570,851),(578,846),(590,840),(601,838),(616,842),(628,853),(636,868),(638,884),(634,904),(624,922),(612,934),(602,944),(596,930),(590,905),(568,890),(564,870)],2.2)
glass=((pot<.02)&(cv2.dilate((loop>.02).astype('u1'),np.ones((5,5),'u1'))==0)&(xx>566)&(yy>835)&(yy<960)).astype('f4');wire=(xx<569)&(yy<856);glass[wire]=0;v=cv2.GaussianBlur(glass,(0,0),15)[...,None]+1e-4;base=cv2.GaussianBlur(P*glass[...,None],(0,0),15)/v;dn=np.roll(P,-62,1);fill=base+(dn-cv2.GaussianBlur(dn,(0,0),7))*.8;q=(loop*(1-pot))[...,None];P=P*(1-q)+fill*q
M=cv2.imread('moon4k.png').astype('f4');q=cv2.GaussianBlur(M.max(2),(0,0),3)>40;ys,xs=np.where(q);X,Y,R=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2-7;mx,my,rm=905.,330.,58.;z=rm/R;mo=cv2.warpAffine(cv2.GaussianBlur(M,(0,0),.42/z),np.float32([[z,0,mx-X*z],[0,z,my-Y*z]]),(W,H),flags=cv2.INTER_LINEAR);dm=np.hypot(xx-mx,yy-my);a_=np.clip((rm-dm)/1.4+.5,0,1)[...,None];P=P+(np.exp(-np.clip(dm-rm,0,None)/46)*.75+np.exp(-np.clip(dm-rm,0,None)/150)*.30)[...,None]*np.array([74,62,50],'f4')*(1-a_);P=P*(1-a_)+np.clip(mo*1.1,0,255)*a_
sx,sy=.334*W,.4185*H                                        # the tip of the spout, where the steam comes out
r=np.random.default_rng(4);F_=np.fft.rfft2(r.normal(0,1,(H,W)));ky,kx=np.fft.fftfreq(H)[:,None]*H,np.fft.rfftfreq(W)[None]*W;kk=np.hypot(ky,kx*H/W);N=np.fft.irfft2(F_*np.where(kk>6,1/np.maximum(kk,1)**1.75,0)*np.exp(-(kk/420)**2),s=(H,W)).astype('f4');N/=N.std()                      # smoke texture that repeats without a seam
PU=[dict(t=i/27-2.6+r.uniform(-.02,.02),l=r.uniform(1.7,2.5),vx=r.uniform(-9,9),k=r.uniform(.8,1.25),r1=r.uniform(46,82),a=r.uniform(.26,.46),p=r.uniform(0,W),q=r.uniform(0,H)) for i in range(158)]      # steam = many small puffs that leave the spout, rise, grow and thin out
def frame(t):
    B=np.zeros((H,W),'f4')
    for p in PU:
        u=(t-p['t'])/p['l']
        if not 0<u<1:continue
        s_=t-p['t'];h_=(150*s_-16*s_*s_)*p['k'];cx=sx-7+p['vx']*s_+40*u**1.6+(16*np.sin(h_/62+t*1.3)+9*np.sin(h_/31-t*2.1))*np.clip(h_/170,0,1);cy=sy-3-h_;R=6.5+(p['r1']-6.5)*u**.8;x0,x1,y0,y1=max(0,int(cx-2*R)),min(W,int(cx+2*R)),max(0,int(cy-2*R)),min(H,int(cy+2*R));gx,gy=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1];z=np.exp(-((gx-cx)**2+(gy-cy)**2)/(.80*R)**2);n=N[((gy-cy*.85+p['q'])%H).astype(int),((gx-cx*.85+p['p'])%W).astype(int)];a=np.clip(z*(1+.95*n),0,1)*p['a']*np.clip(u*22,0,1)*(1-u)**1.25;B[y0:y1,x0:x1]=1-(1-B[y0:y1,x0:x1])*(1-a)
    o=P*(1-B[...,None])+np.array([238,234,226],'f4')*B[...,None]
    g=np.exp(-((xx-(.30+.10*t)*W+.30*(yy-.32*H))/34)**2)*np.clip(1-((xx-.50*W)/(.205*W))**2-((yy-.345*H)/(.165*H))**2,0,1)**.6;return np.clip(o+g[...,None]*np.array([70,60,50],'f4')*.55,0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','kettle.mp4'],stdin=subprocess.PIPE)
    for i in range(90):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();p.wait()

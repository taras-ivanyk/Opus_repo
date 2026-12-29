"""A magnifying glass slides in front of a real photo of the full Moon: inside it the Moon is bigger, but not brighter.  glass.py [seconds ... preview]"""
import sys,cv2,numpy as np,subprocess
W,H=1080,1920;M=cv2.imread('moon4k.png');g=cv2.GaussianBlur(M.max(2),(0,0),3)>40;ys,xs=np.where(g);X,Y,R=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,(xs.max()-xs.min())/2;M=np.clip(M.astype('f4')*.96,0,255);yy,xx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5)
st=np.zeros((H,W),'f4')
for _ in range(380):st[rn.integers(0,H),rn.integers(0,W)]=rn.random()**3*820
st=cv2.GaussianBlur(st,(0,0),.85);RM=165.;CX,CY=540.,800.;LV=[M]+[cv2.GaussianBlur(M,(0,0),s) for s in(1.6,3.2)]
def sky(px,py,blur):                                        # colour of the night sky at any place
    k=R/RM;u,v=(px-CX)*k+X,(py-CY)*k+Y;d=np.hypot(px-CX,py-CY);o=cv2.remap(LV[blur],u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);a=np.clip((RM-d)/1.2+.5,0,1)[...,None];s=cv2.remap(st,px.astype('f4'),py.astype('f4'),cv2.INTER_LINEAR)[...,None];hz=np.exp(-np.clip(d-RM,0,None)/70)[...,None]*np.array([34,28,24],'f4');bg=np.array([22,15,11],'f4')*(1+.35*(py/H))[...,None];return (bg+s+hz)*(1-a)+o*a
base=sky(xx,yy,2)
RG=392.;ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def frame(t):
    q=ez(t/1.15);gx=CX+(1-q)*980+6*np.sin(t*1.7);gy=CY+(1-q)*620+7*np.sin(t*1.3+1);dx,dy=xx-gx,yy-gy;d=np.hypot(dx,dy)/RG;ins=np.clip((1-d)*RG/1.5+.5,0,1)[...,None]
    mag=2.12+.30*ez((t-1.15)/1.9);f=1/(mag*(1-.10*np.clip(d,0,1)**4));inn=sky(gx+dx*f,gy+dy*f,1);an=np.arctan2(dy,dx);inn=inn*(1-.35*np.clip((d-.86)/.14,0,1)**2)[...,None];arc=np.exp(-((d-.90)/.022)**2)*(np.clip(np.cos(an+2.25),0,1)**10*.9+np.clip(np.cos(an-.85),0,1)**16*.5);inn=inn+(arc*70)[...,None]+(np.exp(-((dx+.40*RG)**2/(60**2)+(dy+.52*RG)**2/(26**2)))*20)[...,None]
    o=base*(1-ins)+inn*ins
    # the handle, then the rim: black lacquer and steel, lit by the Moon from the upper left
    ha=np.deg2rad(52);al=dx*np.cos(ha)+dy*np.sin(ha);ac=-dx*np.sin(ha)+dy*np.cos(ha);hw=np.interp(al,[RG+20,RG+70,RG+95,RG+260,RG+900],[17,17,34,41,44]);hm=np.clip((hw-abs(ac))/1.5+.5,0,1)*(al>RG+8);e=np.clip(ac/hw,-1,1);hl=20+66*np.exp(-((e+.48)/.13)**2)+22*np.exp(-((e-.62)/.12)**2);hl=np.where(al<RG+92,hl*1.9+18,hl);hc=hl[...,None]*np.array([1.03,1.0,.97]);sh=np.clip(np.hypot(dx-14,dy-20)/RG,0,3);o=o*(1-hm[...,None])+hc*hm[...,None]
    t_=(np.hypot(dx,dy)-RG)/30.;rm=np.clip((.5-abs(t_-.45))*30/1.4+.5,0,1);p=np.clip((t_-.45)*2,-1,1);nl=-(p*np.cos(an)*.72+p*np.sin(an)*.69);rl=26+120*np.clip(nl,0,1)**3.5+34*np.clip(-nl,0,1)**6+46*np.exp(-((p-.1)/.16)**2)*np.clip(np.cos(an+2.3),0,1)**3;o=o*(1-rm[...,None])+(rl[...,None]*np.array([1.04,1.0,.96]))*rm[...,None]
    return np.clip(o+rn.normal(0,1.6,(H,W,1)),0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p_=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','glass.mp4'],stdin=subprocess.PIPE)
    for i in range(98):p_.stdin.write(frame(i/30).tobytes())
    p_.stdin.close();p_.wait()

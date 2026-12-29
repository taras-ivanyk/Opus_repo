import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('m6.png');g=cv2.GaussianBlur(cv2.cvtColor(im,6),(0,0),2.4);dark=(g<92).astype('u1');wl=line([(0,.72),(.27,.70),(.33,.716),(.46,.706),(.49,.686),(.53,.681),(.60,.692),(.72,.705),(.86,.708),(.95,.706),(1,.70)])
fr=line([(0,.44),(.02,.452),(.045,.49),(.09,.537),(.13,.575),(.19,.622),(.245,.678),(.27,.70),(.33,.722),(.385,.748),(.42,.77),(.47,.81),(.48,1.0),(1,1.0)])
yy=np.arange(H)[:,None];tp=top(dark,.17*H);M=(yy>=tp[None])&(yy<wl[None]+3)&(yy<fr[None]);F=(yy>=wl[None])|(yy>=fr[None]);P=plate(im,M|F)
# the sea behind the rock, without blur: near the horizon the free water of the left side, farther down the water of the foreground, pressed flat and as light as the distance asks
P=P.astype('f4');solid=cv2.dilate((M|F).astype('u1'),np.ones((9,31),'u1'))>0
def tile(p,h,flip=0):                                       # a clean piece of water, h rows high, mirrored to the full width
    p=cv2.resize(p.astype('f4'),(max(8,int(p.shape[1]*max(1,h/p.shape[0]))),h),interpolation=cv2.INTER_CUBIC if h>p.shape[0] else cv2.INTER_AREA);p=p-p.mean((0,1));q=np.concatenate([p,p[:,::-1]],1);q=np.concatenate([q]*(W//q.shape[1]+2),1);return q[:,flip:flip+W]
Y=lambda v:int(v*H);far=im[Y(.386):Y(.437),4:int(.180*W)];fore=im[Y(.785):Y(.985),int(.68*W):]
hz=im[Y(.35):Y(.386),4:int(.2*W)].astype('f4');mf=far.reshape(-1,3).astype('f4').mean(0);mn=fore.reshape(-1,3).astype('f4').mean(0)
sea=np.zeros((H,W,3),'f4');wt=np.zeros((H,1,1),'f4')
for v0,v1,p,g,fl in((.386,.437,far,1.,0),(.420,.505,far,1.15,130),(.478,.585,fore,.62,60),(.555,.735,fore,.85,310)):
    h=Y(v1)-Y(v0);w=np.clip(np.minimum((np.arange(h)+1)/(.022*H),(h-np.arange(h))/(.022*H)),0,1)[:,None,None]
    if v0==.386:w=np.clip((h-np.arange(h))/(.018*H),0,1)[:,None,None]
    sea[Y(v0):Y(v0)+h]+=tile(p,h,fl)*g*w;wt[Y(v0):Y(v0)+h]+=w
sea/=np.maximum(wt,.01);k=np.clip((np.arange(H)/H-.40)/.36,0,1)[:,None,None]**1.15;sea+=mf*(1-k)+(mn*.8+mf*.2)*k
free=np.clip(cv2.GaussianBlur((~solid).astype('f4'),(0,0),7)*2-1,0,1)*(np.arange(H)<Y(.50))[:,None];free=free[...,None];rows=slice(Y(.386),Y(.735));P[rows]=(sea*(1-free)+im*free)[rows]
# the sky just above the horizon: the same free piece, sharp
hh=Y(.386)-Y(.352);t=np.concatenate([im[Y(.352):Y(.386),4:int(.19*W)],im[Y(.352):Y(.386),4:int(.19*W)][:,::-1]],1).astype('f4');t=np.concatenate([t]*4,1)[:,:W];e=np.linspace(0,1,hh)[:,None,None]
r=slice(Y(.352),Y(.386));f=free[r];P[r]=P[r]*(1-e)+(t*(1-f)+im[r]*f)*e
D,T0,T1=.185*H,2.02,3.05
def inv(x,y,t):
    q=np.clip((t-T0)/(T1-T0),0,1);q=q*q*(3-2*q);return x,y-D*q
water=np.clip((yy-wl[None]-10)/60,0,1)*(yy>=wl[None])*(yy<fr[None]);water=cv2.GaussianBlur(water.astype('f4'),(0,0),8)
render('m6.mp4',im,M,F,P,inv,3.1,sway=(9,water),preview=[int(x) for x in sys.argv[1:]])

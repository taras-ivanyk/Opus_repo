import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('m6.png');g=cv2.GaussianBlur(cv2.cvtColor(im,6),(0,0),2.4);dark=(g<92).astype('u1');wl=line([(0,.72),(.27,.70),(.33,.716),(.46,.706),(.49,.686),(.53,.681),(.60,.692),(.72,.705),(.86,.708),(.95,.706),(1,.70)])
fr=line([(0,.44),(.02,.452),(.045,.49),(.09,.537),(.13,.575),(.19,.622),(.245,.678),(.27,.70),(.33,.722),(.385,.748),(.42,.77),(.47,.81),(.48,1.0),(1,1.0)])
yy=np.arange(H)[:,None];tp=top(dark,.17*H);M=(yy>=tp[None])&(yy<wl[None]+3)&(yy<fr[None]);F=(yy>=wl[None])|(yy>=fr[None]);P=plate(im,M|F)
# the sea behind the rock: the far water of the same photo, stretched towards the viewer and tinted like the near water
y0,y1=int(.402*H),int(.478*H);b0=int(.470*H);b1=int(.76*H)
far=im[y0:y1].astype('f4').copy();free=~(M|F)[y0:y1]
strip=np.concatenate([far[:,:int(.20*W)],far[:,:int(.20*W)][:,::-1]],1);strip=np.concatenate([strip]*4,1)
big=cv2.resize(strip,(int(strip.shape[1]*1.7),b1-b0),interpolation=cv2.INTER_CUBIC)[:,60:60+W]
near=im[int(.74*H):int(.80*H),int(.62*W):int(.95*W)].reshape(-1,3).astype('f4').mean(0);mean=big.mean((0,1));k=np.linspace(0,1,b1-b0)[:,None,None]
big=(big-mean)*(1+.9*k)+mean*(1-k)+(near*.55+mean*.45)*k
w=np.clip((np.arange(b0,b1)-b0)/(.03*H),0,1)[:,None,None];P[b0:b1]=P[b0:b1]*(1-w)+big*w
D,T0,T1=.185*H,2.02,3.05
def inv(x,y,t):
    q=np.clip((t-T0)/(T1-T0),0,1);q=q*q*(3-2*q);return x,y-D*q
water=np.clip((yy-wl[None]-10)/60,0,1)*(yy>=wl[None])*(yy<fr[None]);water=cv2.GaussianBlur(water.astype('f4'),(0,0),8)
render('m6.mp4',im,M,F,P,inv,3.1,sway=(9,water),preview=[int(x) for x in sys.argv[1:]])

"""Shot 13: a hand presses the call button with the arrow up (Pexels 8453075, 4K, 1.3-2.1 s), close crop. Panel and hand are enlarged with Real-ESRGAN, the wall behind them with Lanczos. Run with .cache/ai/bin/python: button.py CLIP"""
import sys;sys.path.insert(0,'../../tools');sys.path.insert(0,'.')
import cv2,numpy as np,time
import upscale as U
from vid import Out
c=cv2.VideoCapture(sys.argv[1]);F=[]
while True:
    ok,f=c.read()
    if not ok:break
    F.append(f[915:2088,0:660])
k=1080/660;x1,y0,y1=432,218,800                                   # panel and hand inside the crop
w=np.zeros((1173,660),'f4');w[y0+14:y1-14,:x1-14]=1;w=cv2.resize(cv2.GaussianBlur(w,(0,0),6),(1080,1920))[...,None];v=Out('call2.mp4');t=time.time()
for n in range(19):
    f=F[round((1.30+n/24)*25)];b=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_LANCZOS4).astype('f4');b+=(b-cv2.GaussianBlur(b,(0,0),2.2))*.6
    q=U.upscale(f[y0:y1,:x1],'general',2.,.45);o=b.copy();p=cv2.resize(q,(int(round(x1*k)),int(round(y1*1920/1173))-int(round(y0*1920/1173))),interpolation=cv2.INTER_AREA);o[int(round(y0*1920/1173)):int(round(y1*1920/1173)),:p.shape[1]]=p
    im=b*(1-w)+o*w;v.add((im-128)*1.13+134);print(n,round(time.time()-t),flush=True)
v.end();print('done')

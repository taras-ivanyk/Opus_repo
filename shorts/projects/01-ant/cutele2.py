"""the real elephant of end.mp4 (4K, front view) cut out -> ele2/NNN.png: BGRA, crop x 60..1960, y 780..3560 of the 2160x4096 frame, stored at half size (950x1390)"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
import cv2,numpy as np,os,time
from matte import alpha
os.makedirs('ele2',exist_ok=True);c=cv2.VideoCapture('end.mp4');i=-1;t=time.time();a0,a1=int(sys.argv[1]),int(sys.argv[2])
while 1:
    ok,f=c.read();i+=1
    if not ok or i>=a1:break
    if i<a0 or os.path.exists(f'ele2/{i:03d}.png'):continue
    f=f[780:3560,60:1960];a=alpha(f)
    if i==a0:cv2.imwrite('ele2_full.png',np.dstack([f,(a*255).astype('u1')]))
    g=cv2.resize(np.dstack([f.astype('f4')*a[...,None],a*255]),(950,1390),interpolation=cv2.INTER_AREA);q=np.maximum(g[...,3:]/255,1e-3);cv2.imwrite(f'ele2/{i:03d}.png',np.dstack([g[...,:3]/q,g[...,3]]).clip(0,255).astype('u1'));print(i,round(time.time()-t),'s',flush=True)

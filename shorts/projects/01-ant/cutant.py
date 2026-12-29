"""the real ant cut out frame by frame (BiRefNet lite, MIT) in stabilised coordinates -> real/NNN.png (BGRA crop)"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
import cv2,numpy as np,os,time
from matte import alpha
T=np.load('stab.npy');c=cv2.VideoCapture('ant.mp4');want=[int(a) for a in sys.argv[1:]] if len(sys.argv)>1 else []
if len(want)==2:want=list(range(want[0],want[1]))
X0,X1,Y0,Y1=360,1640,170,870;i=-1;t=time.time()
while 1:
    ok,f=c.read();i+=1
    if not ok or i>max(want):break
    if i not in want or os.path.exists(f'real/{i:03d}.png'):continue
    w=cv2.warpAffine(f,T[i][:2],(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[Y0:Y1,X0:X1];a=alpha(w);cv2.imwrite(f'real/{i:03d}.png',np.dstack([w,(a*255).astype('u1')]));print(i,round(time.time()-t),'s',flush=True)

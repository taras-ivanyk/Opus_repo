"""the real elephant of side.mp4 cut out frame by frame -> ele/NNN.png (BGRA 1920x1080)"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/886548919345/scratchpad/gen')
import cv2,numpy as np,os,time
from matte import alpha
c=cv2.VideoCapture('side.mp4');i=-1;t=time.time();a0,a1=int(sys.argv[1]),int(sys.argv[2])
while 1:
    ok,f=c.read();i+=1
    if not ok or i>=a1:break
    if i<a0 or os.path.exists(f'ele/{i:03d}.png'):continue
    a=alpha(f);cv2.imwrite(f'ele/{i:03d}.png',np.dstack([f,(a*255).astype('u1')]));print(i,round(time.time()-t),'s',flush=True)

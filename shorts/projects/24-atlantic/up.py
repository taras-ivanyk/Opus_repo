"""Enlarges the small sources with Real-ESRGAN (run with .cache/ai/bin/python from work/24-atlantic): photos of 960-1280 pixels."""
import sys,glob,os,cv2,numpy as np,torch,subprocess;sys.path.insert(0,'../../tools');import upscale as U
torch.set_num_threads(4)
J=[('src/cm/USS_Ohio*','ohio',3,.5,'general'),('src/cm/Wea00800_1.jpg','wave',2.5,1.,'general'),('src/cm/*132467725*','walk',4,.5,'general'),('src/cm/Bridge_between_two*','iceland_bridge',4,.5,'general'),('src/cm/Bridge_over_the_Atlantic*','iceland_sign',4,.5,'general')]
for g,n,s,d,m in J:
    o=f'src/{n}_up.jpg'
    if not os.path.exists(o):im=cv2.imread(glob.glob(g)[0]);r=U.upscale(im,m,s,d);cv2.imwrite(o,r,[1,95]);print(o,r.shape,flush=True)
print('UP DONE')

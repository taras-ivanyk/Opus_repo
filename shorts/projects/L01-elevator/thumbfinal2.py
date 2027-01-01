"""thumbs/final2.jpg: the new cabin (ai_clips/cabin_2048.webp) on a much thicker, bright cable (repair 4: twice as thick, so that it is seen on a phone), the same words as thumbs/final.jpg"""
import sys,cv2,numpy as np;sys.argv=['x'];exec(open('thumbs.py').read().split("a=base(")[0]);import climb
s=climb.near(1.);s.update(z0=1.3,z1=1.3,sx=.235,sy=.665,hw=10.5,up=262.,down=225.,drift=0.,a=652.,b=652.)
f=climb.draw(0.,s);f=np.clip(f*1.07,0,255).astype('u1');c=Image.fromarray(cv2.resize(f,(1280,720),interpolation=cv2.INTER_AREA)[...,::-1])
put(c,'HEAVIER',(560,125),205,W);put(c,'THAN THE',(560,315),118,W);put(c,'SUN',(560,400),265,Y);arrow(c,(760,78),(336,78));c.save('thumbs/final2.jpg',quality=92)

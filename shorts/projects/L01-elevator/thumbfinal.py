"""thumbs/final.jpg: ph/climber.png, the vertical cable; HEAVIER THAN THE SUN, arrow to the cable"""
import sys;sys.argv=['x'];src=open('thumbs.py').read().split("a=base(")[0];exec(src)
c=base('ph/climber.png',1.6,.68,.42,1.08);put(c,'HEAVIER',(560,125),205,W);put(c,'THAN THE',(560,315),118,W);put(c,'SUN',(560,400),265,Y);arrow(c,(760,78),(322,78));c.save('thumbs/final.jpg',quality=92)

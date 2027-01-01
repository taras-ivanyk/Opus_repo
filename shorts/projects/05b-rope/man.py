"""The last picture: a real photo (Pexels 10994883); the camera moves in, the grass moves, a line of 65 cm is laid along the arm.
man.py SECONDS T_LINE [preview seconds ...]"""
import sys,cv2,numpy as np,subprocess;sys.path.insert(0,'../../tools')
import compose as C
LEN,TL=float(sys.argv[1]),float(sys.argv[2]);PRE=[float(x) for x in sys.argv[3:]];W,H=1080,1920
B=cv2.imread('src/man.jpg');D=C.calm(cv2.imread('src/man.depth.png',0)) if hasattr(C,'calm') else cv2.imread('src/man.depth.png',0)
h,w=B.shape[:2];ez=C.ease
TIP,SHO=(400.,1442.),(758.,1432.)                                                      # finger tip and shoulder on the left of the picture, photo pixels
ARM=.44*1.80                                                                             # shoulder to finger tip of a man of 1.80 m: 79 cm; the arm points a little away from us, the line lies along it and is shortened like the arm
def cam(z,x0,y0):s=max(W/w,H/h)*z;return z,x0/(w-W/s),y0/(h-H/s)
def frame(t):
    im=B.copy();u=ez((t-TL)/.40)
    if u>0:
        k=.65/ARM;n=(SHO[0]-TIP[0],SHO[1]-TIP[1]);P=lambda q,o:(int((TIP[0]+n[0]*k*q)*16),int((TIP[1]+n[1]*k*q+o)*16));g=-58
        for c,d in (((14,16,20),14),((64,214,255),7)):
            cv2.line(im,P(0,g),P(u,g),c,d,cv2.LINE_AA,4);cv2.line(im,P(0,g-24),P(0,g+24),c,d,cv2.LINE_AA,4)
            if u>.97:cv2.line(im,P(1,g-24),P(1,g+24),c,d,cv2.LINE_AA,4)
    e=ez(t/1.55);d=min(1,t/LEN);zo=1.12+.74*e+.05*d;x0=(w-W/(max(W/w,H/h)*1.12))*.5*(1-e)+285*e;y0=270*(1-e)+742*e+12*d;z,px,py=cam(zo,x0,y0)
    ox,oy=C.wind(W,H,t,9);gy=np.arange(H,dtype='f4')/(max(W/w,H/h)*z)+y0;ms=np.clip((gy-1640)/260,0,1)[:,None]
    return C.dolly(im,D,.04*e,[-4+8*d+4*np.sin(t*1.6),3*np.sin(t*2.1+1)],z,px,py,(ox*ms,oy*ms*.5))
if PRE:cv2.imwrite('t_man.jpg',np.hstack([cv2.resize(frame(t),(540,960),interpolation=cv2.INTER_AREA) for t in PRE]),[1,88])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','man.mp4'],stdin=subprocess.PIPE)
    for n in range(round(LEN*24)+4):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait();print('man done')

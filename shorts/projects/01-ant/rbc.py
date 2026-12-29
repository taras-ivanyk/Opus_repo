"""red blood cells stream through a thin vessel, seen through a microscope: one photo in two depths that move at different speeds.  rbc.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=cv2.imread('rbc.png');A=cv2.resize(im,(1590,2840),interpolation=cv2.INTER_CUBIC).astype('f4');B=cv2.GaussianBlur(cv2.resize(im[::-1,::-1],(2300,4107),interpolation=cv2.INTER_CUBIC).astype('f4'),(0,0),9);bg=np.percentile(A.reshape(-1,3),80,0).astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4');V=1-.34*np.clip(np.hypot((xx-W/2)/(.72*W),(yy-H/2)/(.62*H)),0,1.4)**3
def frame(t):
    p=t+.05*np.sin(t*7.4);a=cv2.remap(A,(xx+250+40*t+14*np.sin(yy/170+t*2)).astype('f4'),(900-400*p+yy).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);b=cv2.remap(B,(xx+560-70*t+20*np.sin(yy/230-t*2)).astype('f4'),(2050-880*p+yy).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);o=a*(.62+.38*np.clip(b/bg,0,1.15));return np.clip(o*V[...,None]*np.array([.94,.96,1.06],'f4')*1.04,0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','rbc.mp4'],stdin=subprocess.PIPE)
    for n in range(62):p.stdin.write(frame(n/30).tobytes())
    p.stdin.close();p.wait()

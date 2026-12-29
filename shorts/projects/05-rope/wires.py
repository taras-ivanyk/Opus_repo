"""r7: next to the wire that is as thin as a pencil lead slides a second one, 1.4 times as wide (1.9 times the area): top and bottom of a nanotube cable.  wires.py [seconds ... preview]"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r7.png').astype('f4');yy,xx=np.mgrid[0:H,0:W].astype('f4')
g=im.mean(2);A=[]
for x in range(int(.72*W),int(.985*W),6):                      # where is the wire, how wide is it
    y0=.548*H+(x/W-.62)*.205*H;c=g[int(y0-90):int(y0+90),x-2:x+3].mean(1);d=cv2.GaussianBlur(abs(np.gradient(c))[None],(0,0),1.5)[0];k=np.where(d>.45*d.max())[0];A.append((x,int(y0-90)+(k[0]+k[-1])/2,k[-1]-k[0]))
A=np.array(A);sl,ic=np.polyfit(A[:,0],A[:,1],1);wd=np.median(A[:,2]);print('wire: slope %.3f, y at right edge %.0f, width %.1f'%(sl,sl*W+ic,wd))
an=np.arctan(sl);nx,ny=-np.sin(an),np.cos(an);tx,ty=np.cos(an),np.sin(an);L0=(W/2,sl*W/2+ic);u=(xx-L0[0])*tx+(yy-L0[1])*ty;v=(xx-L0[0])*nx+(yy-L0[1])*ny
# colours across the real wire, taken from the photo
us=np.linspace(-.72*wd,.72*wd,61);prof=[]
for q in us:
    s=np.linspace(.26*W,.46*W,160);prof.append(cv2.remap(im,(L0[0]+s*tx+q*nx).astype('f4')[None],(L0[1]+s*ty+q*ny).astype('f4')[None],cv2.INTER_LINEAR)[0].mean(0))
prof=np.array(prof,'f4');R=1.40;ez=lambda q:(lambda z:z*z*(3-2*z))(np.clip(q,0,1));rg=np.random.default_rng(3);tw=cv2.resize(rg.normal(0,1,(9,260)).astype('f4'),(3000,64),interpolation=cv2.INTER_CUBIC)
def frame(t):
    q=ez((t-.25)/1.1);off=-190.;end=-.15*W+(1-q)*W*1.0;w=wd*R;d=v-off;o=im.copy()
    s=np.exp(-((d-w*1.05)/(w*.62))**2)*np.clip((u-end-6)/30,0,1)*.40;o=o*(1-s[...,None]*np.array([.72,.80,.88],'f4'))
    k=np.clip((d/R-us[0])/(us[-1]-us[0])*60,0,60);i=k.astype(int).clip(0,59);fr=(k-i)[...,None];c=prof[i]*(1-fr)+prof[i+1]*fr;c=c*(1+.05*cv2.remap(tw,((u-end)*1.0%2999).astype('f4'),(k+1).astype('f4'),cv2.INTER_LINEAR)[...,None])
    cap=end+3.5*np.sqrt(np.clip(1-(d/(w*.5))**2,0,1))*-1;a=(np.clip((w*.5-abs(d))/1.2+.5,0,1)*np.clip((u-cap)/1.4+.5,0,1))[...,None];o=o*(1-a)+c*a;z=1+.03*t;M=np.float32([[z,0,.62*W*(1-z)],[0,z,.56*H*(1-z)]]);return np.clip(cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_LINEAR),0,255).astype('u1')
A_=sys.argv[1:]
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','wires.mp4'],stdin=subprocess.PIPE)
    for n in range(116):p.stdin.write(frame(n/30).tobytes())
    p.stdin.close();p.wait()

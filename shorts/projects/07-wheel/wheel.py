"""The overbalanced wheel: a photo of a wooden wheel, hinged arms with iron balls from a second photo, moved by the simulation in sim.py.
wheel.py MODE [seconds ... preview]     every mode writes MODE.mp4"""
import sys;mode=sys.argv[1];A_=sys.argv[2:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
import sim,os
from parts import BG,BS,BX,WHEEL,HUB,BOLT,BR,LIGHT,ARM,BALL,CX,CY,R,L,RB,LV,LA,LB,HX,MAG,LM
gy,gx=np.mgrid[0:H,0:W].astype('f4');rad=np.deg2rad
def put(o,S,M,shadow=0.,d=(7,12),b=7):                            # draw a premultiplied layer with the 2x3 matrix M (layer -> frame), only where it lands
    h,w=S.shape[:2];P=np.float32([[0,0,1],[w,0,1],[w,h,1],[0,h,1]])@M.T;g=int(8+(3*b+max(d) if shadow else 0));x0,y0=np.floor(P.min(0)).astype(int)-g;x1,y1=np.ceil(P.max(0)).astype(int)+g;x0,y0,x1,y1=max(0,x0),max(0,y0),min(o.shape[1],x1),min(o.shape[0],y1)
    if x1-x0<2 or y1-y0<2:return o
    N=M.copy();N[:,2]-=(x0,y0);s=cv2.warpAffine(S,N,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);q=o[y0:y1,x0:x1]
    if shadow:S2=N.copy();S2[:,2]+=(d[0],d[1]);sh=cv2.GaussianBlur(cv2.warpAffine(S[...,3],S2,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR),(0,0),b)*shadow;q=q*(1-sh[...,None])
    o[y0:y1,x0:x1]=q*(1-s[...,3:])+s[...,:3];return o
def mat(ang,px,py,x,y,s=1.):c,n=np.cos(ang)*s,np.sin(ang)*s;return np.float32([[c,-n,x-c*px+n*py],[n,c,y-n*px-c*py]])      # turn by ang about px,py of the layer, which lands at x,y
_L={}
def lit(x,y,s):                                                   # the light of the room on the wheel: stays where it is while the wheel turns
    k=(round(x),round(y),round(s,3))
    if k not in _L:
        if len(_L)>2:_L.clear()
        dx,dy=gx-x,gy-y;r=np.hypot(dx,dy)/(R*s);A=(np.mod(np.arctan2(dx,-dy),2*np.pi)*360/np.pi).astype('f4');v=cv2.remap(LIGHT[None],A,np.zeros_like(A),1);_L[k]=(1+(v-1)*np.clip((r-.27)/.55,0,1))[...,None]
    return _L[k]
def draw(o,th,al,N,s=1.,x=None,y=None):                          # wheel, hub, arms and balls at one moment, s = zoom, x,y = the axle in the frame
    x=CX if x is None else x;y=CY if y is None else y;w=WHEEL.shape[0];M=mat(th,w/2,w/2,x,y,s/LV);q=cv2.warpAffine(WHEEL,M,(W,H),flags=cv2.INTER_LINEAR)
    sh=cv2.warpAffine(q[...,3],np.float32([[1,0,13*s],[0,1,20*s]]),(W,H));sh=cv2.GaussianBlur(cv2.resize(sh,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),7*s);o=o*(1-.45*cv2.resize(sh,(W,H))[...,None]);q[...,:3]*=lit(x,y,s);o=o*(1-q[...,3:])+q[...,:3]
    h=HUB.shape[0];o=put(o,HUB,mat(0,h/2,h/2,x,y,s/LV),.45,(5*s,9*s),6*s);h=BOLT.shape[0]
    for j in range(6):a=th+j*np.pi/3+.3;o=put(o,BOLT,mat(0,h/2,h/2,x+BR*s*np.sin(a),y-BR*s*np.cos(a),s/LV))
    h=ARM.shape[0];bw=BALL.shape[0]
    for i in range(N):
        ph=th+2*np.pi*i/N;hx,hy=x+R*.94*s*np.sin(ph),y-R*.94*s*np.cos(ph);o=put(o,ARM,mat(al[i]-np.pi/2,HX,h/2,hx,hy,s/LA),.42,(6*s,10*s),6*s);o=put(o,BALL,mat(0,bw/2,bw/2,hx+L*s*np.sin(al[i]),hy-L*s*np.cos(al[i]),s/LB),.45,(8*s,14*s),9*s)
    return o
def shot(T,A,t,fps=24,blur=3,z=1.,px=W/2,py=H/2,dof=0.,slow=1.,over=None,bgk=1.):    # the camera: point px,py of the plate stands in the middle of the picture, zoom z; mean of some moments inside the open shutter
    K=np.float32([[z/BS,0,W/2-(px+BX)*z],[0,z/BS,H/2-py*z]]);bg=cv2.warpAffine(BG,K,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if bgk!=1:bg=bg*bgk
    if dof:bg=cv2.GaussianBlur(bg,(0,0),dof)
    f=t*fps*slow;O=0;x,y=(CX-px)*z+W/2,(CY-py)*z+H/2
    for j in range(blur):
        p=min(max(f+(j-(blur-1)/2)*.5/max(1,blur-1)*max(slow,.3),0),len(T)-1.001);i=int(p);u=p-i;O=O+draw(bg.copy(),T[i]*(1-u)+T[i+1]*u,A[i]*(1-u)+A[i+1]*u,A.shape[1],z,x,y)
    o=O/blur
    return over(o,T,A,f,z,x,y) if over else o
def ends(T,A,f,z,x,y):                                            # places of the balls in the frame at source frame f
    p=min(f,len(T)-1.001);i=int(p);u=p-i;th=T[i]*(1-u)+T[i+1]*u;al=A[i]*(1-u)+A[i+1]*u;ph=th+2*np.pi*np.arange(len(al))/len(al);return np.stack([x+z*(R*.94*np.sin(ph)+L*np.sin(al)),y-z*(R*.94*np.cos(ph)+L*np.cos(al))],1),ph,al
def save(fn,sec,name=None):
    if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(np.clip(fn(float(t)),0,255).astype('u1'),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90]);return
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p',(name or mode)+'.mp4'],stdin=subprocess.PIPE)
    for n in range(int(sec*24)+2):p.stdin.write(np.clip(fn(n/24),0,255).astype('u1').tobytes())
    p.stdin.close();p.wait()

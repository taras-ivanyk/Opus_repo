"""the hollow steel ball (one photo): the air presses on it, dents jump in, a thin one floats up, is crushed and falls.  ball.py press|hold|dents|rise [seconds ... preview]"""
import os,sys;mode=sys.argv[1];A_=sys.argv[2:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);im=load('g12.png').astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
def fit(im,c,r0,r1):                                          # exact circle of the ball: strongest edge along many rays
    g=sm(im.mean(2),1.5);P=[]
    for a in np.linspace(0,2*np.pi,300,endpoint=False):
        r=np.linspace(r0,r1,240);v=cv2.remap(g,(c[0]+r*np.cos(a))[None].astype('f4'),(c[1]+r*np.sin(a))[None].astype('f4'),1)[0];d=np.abs(np.gradient(v));i=int(np.argmax(d))
        if d[i]>.8 and not(1.1<a<2.05):P.append((c[0]+r[i]*np.cos(a),c[1]+r[i]*np.sin(a)))
    P=np.array(P)
    for _ in range(8):
        A=np.c_[2*P,np.ones(len(P))];q=np.linalg.lstsq(A,(P**2).sum(1),rcond=None)[0];c=q[:2];R=np.sqrt(q[2]+c@c);e=np.abs(np.hypot(*(P-c).T)-R);P=P[e<=max(2.,np.percentile(e,85))]
    return c,R
(CX,CY),R=fit(im,(557,971),335,380);r_=np.hypot(gx-CX,gy-CY);disc=np.clip((R-1.5-r_)/1.6+.5,0,1)
sm3=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def arrows(o,t,k=1.,n=12,c=(255,226,190),grow=1.,top=True):             # the air pushes from all sides
    m=np.zeros((H,W),'u1');B=[]
    for i in range(n):
        a=i*2*np.pi/n+.13
        if 1.25<(a%(2*np.pi))<1.9 or(not top and abs(a-1.5*np.pi)<.62):continue                                # none over the block, none behind a label
        p=(t*1.5+i*.37)%1;d=R+34+86*(1-p)**1.6;u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]]);l,w=112*grow,15*grow;T=np.array([CX,CY])+u*d;q=[T,T+u*42*grow+v*32*grow,T+u*42*grow+v*w/2,T+u*l+v*w/2,T+u*l-v*w/2,T+u*42*grow-v*w/2,T+u*42*grow-v*32*grow];z=np.zeros((H,W),'u1');cv2.fillPoly(z,[np.int32(np.round(np.array(q)*16))],int(255*min(1,p/.18)*min(1,(1-p)/.22)),cv2.LINE_AA,4);m=np.maximum(m,z)
    s=sm(m/255.,8)[...,None]*k;m=(m.astype('f4')/255*k*.92)[...,None];o=o*(1-.45*s);return o*(1-m)+np.float32(c)*m
def cam(o,z,cx,cy,dx=0,dy=0):return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,cx*(1-z)+dx],[0,z,cy*(1-z)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
TONE=(255*(np.arange(256)/255.)**.80).astype('f4')
def light(o):o=np.clip(o,0,255);i=o.astype('u1');return TONE[i]+(o-i)
if mode in('rise','dents'):                                             # the same workshop without the ball (edited by the picture model); the steel ring on the block stays
    P=load('w_bg.png').astype('f4');base=np.clip((gy-(CY+R*.957))/5,0,1)*np.clip((CY+R*1.20-gy)/14,0,1)*np.clip((150-np.abs(gx-CX))/12,0,1);P=P*(1-base[...,None])+im*base[...,None];e=np.clip(1.25-np.hypot((gx-CX)/100,(gy-(CY+R*.992))/13),0,1);e=(e*e*(3-2*e))[...,None];P=P*(1-e*.8)
if mode in('rise','dents'):
    from metal import Shell
    SH=Shell('shell_dent.npz' if mode=='dents' else 'shell_crush.npz',cv2.GaussianBlur(im,(0,0),1.1),(CX,CY),R);SMO=np.dstack([im*disc[...,None],disc]).astype('f4');Q=820;C_={}
    def place(k,cx,cy,s_=1.):                                 # the simulated ball as a full layer
        k=round(k*4)/4
        if k not in C_:
            if len(C_)>3:C_.clear()
            C_[k]=SH.draw(k,Q)
        L=C_[k];return cv2.warpAffine(L,np.float32([[s_,0,cx-Q/2*s_],[0,s_,cy-Q/2*s_]]),(W,H),flags=cv2.INTER_LINEAR)
    front=(np.clip((gy-(CY+R*.962))/3,0,1)*np.clip((122-np.abs(gx-CX))/6,0,1))[...,None]
over=lambda o,L:o*(1-L[...,3:])+L[...,:3]
def shadow(o,h):                                             # the shadow of the ball on its wooden block, fades as it rises
    k=np.exp(-h/90.);S=np.exp(-((gx-CX-30)/(190+.5*h))**2-((gy-(CY+R+58))/(34+.08*h))**2)*.0;return o*(1-S[...,None]*k)
SEC=dict(plain=1.6,press=2.5,hold=1.2,thin=1.4,dents=2.7,rise=2.95)[mode]
if mode in('hold','thin'):CUT=load('w_thick.png' if mode=='hold' else 'w_thin.png').astype('f4')                    # the same ball cut open: how thick its wall is (edited by the picture model)
def frame(t):
    if mode=='plain':return cam(light(im),1.42-.05*t,CX-30,CY+150,20-22*t,0)
    if mode=='thin':return cam(light(CUT),1.10+.16*sm3(t/1.3),CX-150,CY+40)
    if mode in('press','hold'):
        j=.8*np.sin(t*47)+.5*np.sin(t*71);o=light(arrows(im if mode=='press' else CUT,t+(0 if mode=='press' else .6),sm3(t/(.35 if mode=='press' else .12)),grow=1. if mode=='press' else 1.15,top=mode=='press'));return cam(o,(1.03 if mode=='press' else 1.12)+.035*t,CX,CY,j*.8,j*.5)
    if mode=='dents':                                        # dent after dent jumps in, the arrows go on pushing
        u=np.clip((t-.10)/2.2,0,1);st=6;v=u*st;i=np.floor(v);k=(i+np.clip((v-i)/.42,0,1)**.6)/st*127;L=place(max(1.,k),CX,CY);ys=np.where(L[...,3].max(1)>.5)[0];dy=CY+R*.985-ys[-1];M=cv2.warpAffine(L,np.float32([[1,0,0],[0,1,dy]]),(W,H));e=np.clip(k/9.,0,1);o=over(P,SMO)*(1-e)+over(P,M)*e if e<1 else over(P,M);o=o*(1-front)+im*front
        w=(v-i)*2.2/st;j=np.exp(-w/.07)*(i>0)*(u<1);o=arrows(o,t+2.4,.80*np.clip((2.35-t)/.2,0,1),top=t<.35);return cam(light(o),1.12+.03*t,CX,CY,6*j*np.sin(t*90),5*j*np.sin(t*77+1))
    if mode=='rise':                                         # thin wall: it floats off its block, then the air crushes it and it drops
        T0,T1=1.10,2.33;h=0. if t<T0 else 150*(1-np.exp(-(t-T0)/.52))*np.clip((t-T0)/.25,0,1);sw=5*np.sin((t-T0)*3.1)*np.clip((t-T0)/.4,0,1);z=1.0+.02*t
        if t<T1:o=over(P,cv2.warpAffine(SMO,np.float32([[1,0,sw],[0,1,-h]]),(W,H),flags=cv2.INTER_LINEAR));o=o*(1-front)+im*front;return cam(light(o),z,CX,CY-60)
        v=t-T1;h0=150*(1-np.exp(-(T1-T0)/.52));k=18+np.clip(v/.17,0,1)**.8*60+np.clip((v-.17)/.3,0,1)*40;fall=max(0.,v-.16);y=CY-h0+.5*4300*fall**2;y=min(y,CY+R*.20);L=place(k,CX+sw,y);o=over(P,L);o=o*(1-front)+im*front;q=np.exp(-v/.09)
        return cam(light(o),z+.02*q,CX,CY-60,17*q*np.sin(v*95),13*q*np.sin(v*83+.7))
if __name__=='__main__':
    if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p',mode+'.mp4'],stdin=subprocess.PIPE)
        from multiprocessing import Pool
        cv2.setNumThreads(1)
        with Pool(4) as q:
            for f in q.imap(frame,[n/24 for n in range(int(SEC*24)+2)]):p.stdin.write(f.tobytes())
        p.stdin.close();p.wait()

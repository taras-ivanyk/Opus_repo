"""all scenes with the wheel.  scenes.py MODE [seconds ... preview]"""
import sys
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'wheel.py')).read())
from compose import text_layer,paste,ACC,ease
S=dict(turn=2.5,look=2.4,hinge=2.0,right=4.0,left=2.5,spin=2.9,count=5.4,stop=1.3,more=1.4,push=2.9,still=1.8,score=2.6,lever=3.1,mag=1.8)
YE,BL=np.array(ACC['yellow'][::-1],'f4'),np.array(ACC['blue'][::-1],'f4')
fl=lambda t:.55*np.sin(t*11.3)+.3*np.sin(t*23.1+1)+.15*np.sin(t*37.7+2)
def flick(o,t,z=1.,px=W/2,py=H/2,k=.07):                          # the candle on the left: its light trembles
    x,y=(12-px)*z+W/2,(700-py)*z+H/2;g=np.exp(-(((gx-x)/(430*z))**2+((gy-y)/(520*z))**2));return o*(1+k*fl(t)*g)[...,None]
def bar(o,a,b,c,w,al):                                            # a measuring line with round ends and a soft dark edge
    m=np.zeros((H,W),'u1');P=[tuple(int(round(v*16)) for v in p) for p in(a,b)];cv2.line(m,P[0],P[1],255,int(w),cv2.LINE_AA,4);d=cv2.GaussianBlur(m,(0,0),7).astype('f4')/255;m=m.astype('f4')/255;o=o*(1-.55*al*d[...,None]);m=(m*al)[...,None];return o*(1-m)+c*m
def dot(o,p,r,c,al):m=np.zeros((H,W),'u1');cv2.circle(m,tuple(int(round(v*16)) for v in p),int(r*16),255,-1,cv2.LINE_AA,4);m=(m.astype('f4')/255*al)[...,None];return o*(1-m)+c*m
def ring(o,p,r,c,al):m=np.zeros((H,W),'u1');cv2.circle(m,tuple(int(round(v*16)) for v in p),int(r*16),255,7,cv2.LINE_AA,4);d=cv2.GaussianBlur(m,(0,0),6).astype('f4')/255;m=(m.astype('f4')/255*al)[...,None];o=o*(1-.5*al*d[...,None]);return o*(1-m)+c*m
def text(o,s,x,y,size,col,k=1.,al=1.):q=np.clip(o,0,255).astype('f4').copy();paste(q,text_layer(((s,ACC[col]),),size,800,900),x,y,k,al);return q
def arrow(o,x,y0,y1,c,al,w=34):                                   # a big arrow that points down
    if al<=0:return o
    m=np.zeros((H,W),'u1');h=w*1.9;P=[(x-w/2,y0),(x+w/2,y0),(x+w/2,y1-h),(x+h*.78,y1-h),(x,y1),(x-h*.78,y1-h),(x-w/2,y1-h)];cv2.fillPoly(m,[np.int32(np.round(np.array(P)*16))],255,cv2.LINE_AA,4);d=cv2.GaussianBlur(m,(0,0),9).astype('f4')/255;m=(m.astype('f4')/255*al*.95)[...,None];o=o*(1-.55*al*d[...,None]);return o*(1-m)+c*m
def curve(o,x,y,r,a0,a1,c,al,w=36):                                # a bent arrow along the rim, angles in degrees clockwise from the top
    if al<=0:return o
    sg=np.sign(a1-a0) or 1.;h=np.rad2deg(w*1.9/r)*sg;q=np.deg2rad(np.linspace(a0,a1-h,40));pt=lambda q,r:np.stack([x+r*np.sin(q),y-r*np.cos(q)],-1);P=np.concatenate([pt(q,r+w/2),pt(np.deg2rad([a1-h]),r+w*1.28),pt(np.deg2rad([a1]),r),pt(np.deg2rad([a1-h]),r-w*1.28),pt(q[::-1],r-w/2)]);m=np.zeros((H,W),'u1');cv2.fillPoly(m,[np.int32(np.round(P*16))],255,cv2.LINE_AA,4);d=cv2.GaussianBlur(m,(0,0),9).astype('f4')/255;m=(m.astype('f4')/255*al*.95)[...,None];o=o*(1-.55*al*d[...,None]);return o*(1-m)+c*m
sm3=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
KW=dict(N=8,th0=rad(-22),I=420,fric=0.);
if mode in('turn','look'):T,A=sim.run(5.2,w0=1.30,**KW)
if mode=='hinge':T,A=sim.run(2.4,N=8,th0=rad(-22),I=420,w0=1.30)
if mode=='right':T,A=sim.run(4.4,N=8,th0=rad(33.8),I=9000,w0=.20)       # slow: one arm falls out right at the start and is followed
if mode=='left':T,A=sim.run(3.0,N=8,th0=rad(-9),I=9000,w0=.20)
if mode=='spin':T,A=sim.run(3.2,N=8,th0=rad(0),I=900,w0=2.35)
if mode in('still','push'):T,A=sim.run(4.2,N=8,th0=rad(-38),I=60,w0=.86,fric=.10,coul=.22)
if mode=='stop':T,A=sim.run(2.2,N=8,th0=rad(0.5),I=500,w0=.98,coul=1.36)       # stands still after 0.72 s, on the word
if mode=='more':T,A=sim.run(2.2,N=16,th0=rad(-8),I=700,w0=.95,coul=1.10)
if mode=='count':T,A=sim.run(.3,N=8,th0=rad(10),w0=0.,coul=9.)
if mode in('lever','score'):                                  # the same balls on a beam: 3 far on the right against 5 close on the left, 1.07 + 1.235 + 1.40 = 0.41 + 0.575 + 0.74 + 0.905 + 1.07 (in wheel radii)
    f_=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath('scenes.py')),'beam.png');bw_,bh_=int(3.02*R*2),40*2
    if __import__('os').path.exists(f_):BEAM=cv2.resize(cv2.imread(f_,-1).astype('f4'),(bw_,bh_),interpolation=cv2.INTER_AREA);BEAM=np.dstack([BEAM[...,:3]*BEAM[...,3:]/255,BEAM[...,3]/255])
    else:g_=np.load('raw_arm.npz')['w'][532:612,420:1740].astype('f4');g_=np.hstack([g_,g_[:,::-1],g_]);g_=cv2.resize(g_,(bw_,bh_),interpolation=cv2.INTER_AREA);BEAM=np.dstack([g_,np.ones(g_.shape[:2],'f4')])
    PO=[(1.40,.30),(1.235,.54),(1.07,.78),(-1.07,1.20),(-.905,1.38),(-.74,1.56),(-.575,1.74),(-.41,1.92)];TH=[0.];v_=0.
    PEG=np.ones((44,16,4),'f4');PEG[...,:3]=np.float32([46,74,104])*(1.15-.55*np.abs(np.linspace(-1,1,16))[None,:,None]**2);PEG[:4]*=1.12;PEG[...,3]=1;PEG=PEG.astype('f4')
    for n in range(int(3.4*24*20)):
        t_=n/480;tq=sum(x for x,l in PO if t_>=l);acc=3.6*tq-58.*TH[-1]-6.6*v_;v_+=acc/480;TH.append(TH[-1]+v_/480)
def frame(t):
    if mode=='turn':z=1.0+.05*t/2.5;return flick(shot(T,A,t,py=CY+8,z=z),t,z,W/2,CY+8)
    if mode=='look':z,px,py=1.78+.05*t,CX+R*.66,CY-R*.10;return flick(shot(T,A,t+2.4,z=z,px=px,py=py,dof=3,blur=5),t,z,px,py)
    if mode=='hinge':                                             # the arm at three o'clock stands up, falls over and stops on its peg, a little slowed down
        z=2.35+.10*t;px,py=CX+R*1.06,CY+R*.68;return flick(shot(T,A,.52+t*.62,z=z,px=px,py=py,dof=6,blur=13),t,z,px,py)
    if mode in('right','left'):
        sg=1 if mode=='right' else -1;z=1.42+.03*t;px,py=CX+sg*R*.58,CY+(48 if sg>0 else 165);t1=t;c=YE if sg>0 else BL
        def over(o,T,A,f,z,x,y):
            E,ph,al=ends(T,A,f,z,x,y);a=sm3((t-(1.25 if sg>0 else .55))/.35);dx=(E[:,0]-x)*sg
            if a<=0:return o
            idx=[1 if sg>0 else 5]
            for i in idx:
                if sg<0:l_=1.41*R*z*a;yy_=E[i][1]+44;o=bar(o,(x,yy_),(x-l_,yy_),YE,5,.80*a);o=dot(o,(x-l_,yy_),9,YE,a);o=text(o,'FAR',x-l_+52,yy_+44,62,'yellow',.75+.25*a,a)             # the length of the other side, to compare
                e=E[i];first=i==idx[0];q=np.array([x,e[1]]);b=q+(e-q)*a;fade=1.;o=bar(o,(x,y),(x,e[1]),c*.9,3,.55*a*fade);o=bar(o,q,b,c,7,.95*a*fade);o=dot(o,q,11,c,a*fade)
                if first and a*fade>.05:o=text(o,'FAR' if sg>0 else 'CLOSE',x+(e[0]-x)*.52,e[1]-58,104,'yellow' if sg>0 else 'blue',.75+.25*a,a*fade)
            return dot(o,(x,y),13,c,a)
        return flick(shot(T,A,t1,z=z,px=px,py=py,dof=2.5,blur=5,over=over),t,z,px,py)
    if mode=='spin':z=1.0+.03*t;return flick(shot(T,A,t,py=CY+30,z=z,blur=5),t,z,W/2,CY+30)
    if mode=='count':
        z=1.0+.012*t;o=shot(T,A,0,py=CY+165,z=z,blur=1,bgk=1+.55*sm3(t/.35));x,y=W/2,H/2-165*z;E,ph,al=ends(T,A,0,z,x,y);o=bar(o,(x,y-R*1.55*z),(x,y+R*1.55*z),np.float32([235,235,235]),3,.55*sm3((t-.75)/.3))
        R_=sorted([i for i in range(8) if E[i,0]>x],key=lambda i:E[i,1]);L_=sorted([i for i in range(8) if E[i,0]<=x],key=lambda i:E[i,1])
        for G,t0,dt,c,nm in((R_,1.42,.42,YE,'yellow'),(L_,3.25,.26,BL,'blue')):
            for n,i in enumerate(G):
                u=(t-t0-n*dt)/.16
                if u>0:a=min(1,u);o=ring(o,E[i],RB*z*(1.30+.5*(1-a)),c,a);v=E[i]-np.array([x,y]);v=v/np.hypot(*v);p=E[i]+v*np.array([86,82])*z;p=E[i]+np.array([-92,-6])*z if v[1]>.94 else p if 50<p[0]<W-50 else E[i]+np.array([0,-98])*z;o=text(o,str(n+1),p[0],p[1],96,nm,.7+.3*a,a)
        return flick(o,t,z,W/2,CY+165,k=.04)*(1-.80*np.clip((gy-1755)/150,0,1))[...,None]
    if mode=='stop':z=1.08+.02*t;return flick(shot(T,A,t,py=CY+30,z=z),t,z,W/2,CY+30)
    if mode=='more':z=1.04;return flick(shot(T,A,t,py=CY+30,z=z),t,z,W/2,CY+30)
    if mode=='push':
        z=1.03+.01*t;x,y=W/2,H/2-30*z;o=shot(T,A,4.1,py=CY+30,z=z,blur=1)*.86;a,b=sm3((t-.35)/.30),sm3((t-1.55)/.30)
        return flick(curve(curve(o,x,y,1.43*R*z,46,46+90*a,YE,a),x,y,1.43*R*z,-46,-46-90*b,BL,b),t,z,W/2,CY+30,k=.05)
    if mode in('lever','score'):
        z=.955+.012*t if mode=='lever' else 1.0+.035*t;ts,t=t,(t if mode=='lever' else 3.3);K=np.float32([[z/BS,0,W/2-(W/2+BX)*z],[0,z/BS,H/2-(CY-30)*z]]);o=cv2.warpAffine(BG,K,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);x,y=(CX-W/2)*z+W/2,30*z+H/2;h=TH[min(len(TH)-1,int(t*480))];c,n=np.cos(h),np.sin(h);rb=27.
        o=put(o,BEAM,mat(h,BEAM.shape[1]/2,BEAM.shape[0]/2,x,y,z/2),.42,(7*z,13*z),9*z)
        for xx_,l in PO:                                         # small wooden pegs keep the balls where they are
            for e_ in(-.083,.083):p=np.array([(xx_+e_)*R,-27.])*z;o=put(o,PEG,mat(h,PEG.shape[1]/2,PEG.shape[0]/2,x+c*p[0]-n*p[1],y+n*p[0]+c*p[1],z/2),.3,(2,3),2)
        for xx_,l in PO:
            f=t-(l-.24)
            if f<0:continue
            d=max(0.,(.24-f))/.24;hop=-520*(1-(1-d)**2) if f<.24 else -7*np.exp(-(f-.24)/.05)*abs(np.sin((f-.24)*40));p=np.array([xx_*R,-(20+rb)+hop])*z;bx,by=x+c*p[0]-n*p[1],y+n*p[0]+c*p[1];w=BALL.shape[0];o=put(o,BALL,mat(0,w/2,w/2,bx,by,z/LB*rb/RB),.42 if f>.2 else 0.,(6*z,10*z),7*z)
        w=HUB.shape[0];o=put(o,HUB,mat(0,w/2,w/2,x,y,z/LV*.86),.45,(5*z,9*z),6*z);a1,a2=sm3((t-.86)/.25),sm3((t-2.02)/.25)
        if mode=='score':return flick(o,ts,z,W/2,CY-30,k=.09)
        if a1>0:o=text(o,'FEW, BUT FAR',x+.95*R*z,y-218*z,72,'yellow',.8+.2*a1,a1)
        if a2>0:o=text(o,'MANY, BUT CLOSE',x-.80*R*z,y-218*z,72,'blue',.8+.2*a2,a2)
        return flick(o,t,z,W/2,CY-30,k=.06)
    if mode=='mag':                                              # magnets on the rim: one push, and it stops as well
        z=1.04;x,y=W/2,H/2-30*z;tt=min(t,.86);th=rad(-14)+.98*tt-.5*(.98/.86)*tt*tt;K=np.float32([[z/BS,0,W/2-(W/2+BX)*z],[0,z/BS,H/2-(CY+30)*z]]);o=cv2.warpAffine(BG,K,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);w=MAG.shape[0]
        w_=WHEEL.shape[0];q=cv2.warpAffine(WHEEL,mat(th,w_/2,w_/2,x,y,z/LV),(W,H),flags=cv2.INTER_LINEAR);sh=cv2.GaussianBlur(cv2.warpAffine(q[...,3],np.float32([[1,0,13*z],[0,1,20*z]]),(W,H)),(0,0),14);o=o*(1-.45*sh[...,None]);q[...,:3]*=lit(x,y,z);o=o*(1-q[...,3:])+q[...,:3];h=HUB.shape[0];o=put(o,HUB,mat(0,h/2,h/2,x,y,z/LV),.45,(5*z,9*z),6*z)
        for i in range(8):ph=th+i*np.pi/4;o=put(o,MAG,mat(ph+np.pi,w/2,w/2,x+R*1.10*z*np.sin(ph),y-R*1.10*z*np.cos(ph),z/LM),.42,(6*z,10*z),6*z)
        g=np.exp(-(((gx-1080)/760)**2+((gy-250)/900)**2))[...,None];return o*np.float32([1.42,1.20,1.02])*(.92+.75*g)+np.float32([16,11,6])*(1+1.6*g)             # cool daylight from the right: another day, another idea
    if mode=='still':z=1.62-.05*t;px,py=CX-R*.42,CY-R*.30;return flick(shot(T,A,4.1,z=z,px=px,py=py,dof=2,blur=1),t,z,px,py,k=.11)
    if mode=='score':z=1.0+.02*t;return flick(shot(T,A,4.1,py=CY+20,z=z,blur=1),t,z,W/2,CY+20,k=.09)
TONE=(255*(np.arange(256)/255.)**.84).astype('f4')
def graded(t):                                                  # a little more light for phone screens, warm
    o=np.clip(frame(t),0,255);i=o.astype('u1');q=TONE[i]+(o-i);return q*np.float32([.97,1.0,1.035]) if mode!='mag' else q
if __name__=='__main__':save(graded,S[mode])

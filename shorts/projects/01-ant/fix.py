"""all scenes with the repaired giant.  fix.py fix1|gasp|slow|lungs|heat|therm|ears|same|ele [seconds ... preview]"""
exec(open('hero.py').read().split('lo=np.clip(')[0])
from parts import *
mode=sys.argv[1];A_=sys.argv[2:];SEC=dict(fix1=1.75,gasp=2.25,slow=2.35,lungs=2.2,heat=2.55,therm=3.4,ears=2.25,same=1.95,ele=2.6)[mode]
BG=load('bg1.png').astype('f4');ez=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1));lo=np.clip((gy-985)/500,0,1)**1.3*9
def breeze(t,b=None):
    dx,dy=wind(W,H,t,1);return cv2.remap(BG if b is None else b,(gx-dx*lo).astype('f4'),(gy-dy*lo*.4).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
r=np.random.default_rng(5);F_=np.fft.rfft2(r.normal(0,1,(H,W)));ky,kx=np.fft.fftfreq(H)[:,None]*H,np.fft.rfftfreq(W)[None]*W;kk=np.hypot(ky,kx*H/W);N=np.fft.irfft2(F_*np.where(kk>6,1/np.maximum(kk,1)**1.75,0)*np.exp(-(kk/420)**2),s=(H,W)).astype('f4');N/=N.std()
NS=cv2.GaussianBlur(np.concatenate([N[-60:],N,N[:60]]),(0,0),11)[60:-60];NS/=NS.std()
def puffs(o,t,P,col):                                        # soft clouds of dust or steam: dicts with t,l,x,y,vx,vy,r0,r1,a,p
    B=np.zeros((H,W),'f4')
    for p in P:
        q=(t-p['t'])/p['l']
        if not 0<q<1:continue
        e=1-np.exp(-2.6*q);cx,cy=p['x']+p['vx']*e+p.get('d',0)*np.sin(q*5+p['p']),p['y']+p['vy']*e;R=p['r0']+(p['r1']-p['r0'])*e;x0,x1,y0,y1=max(0,int(cx-1.8*R)),min(W,int(cx+1.8*R)),max(0,int(cy-1.6*R)),min(H,int(cy+1.6*R))
        if x1-x0<4 or y1-y0<4:continue
        u,v=gx[y0:y1,x0:x1],gy[y0:y1,x0:x1];z=np.exp(-((u-cx)**2+(v-cy)**2)/(.80*R)**2);n=N[((v-cy*.85+p['p'])%H).astype(int),((u-cx*.85+p['p']*1.7)%W).astype(int)];a=np.clip(z*(1+.7*n),0,1)*p['a']*np.clip(q*12,0,1)*(1-q)**1.2;B[y0:y1,x0:x1]=1-(1-B[y0:y1,x0:x1])*(1-a)
    return o*(1-B[...,None])+np.array(col,'f4')*B[...,None]
SX,SY=-10,793                                                # the giant stands where it stood in the first shot
def cam(o,z,cx,cy):return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255)
def near(z0):                                                # the same place seen from closer: background enlarged around the horizon, far things soft
    b=cv2.warpAffine(BG,np.float32([[z0,0,-.24*W*(z0-1)/.42],[0,z0,1000-979*z0]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);f=np.clip((1230-gy)/260,0,1)[...,None];return cv2.GaussianBlur(b,(0,0),2.6)*f+b*(1-f)
FEET=[(262,452),(500,512),(690,468),(240,416),(440,418),(620,420)];DU=[]
if mode=='fix1':
    for k in range(70):x=r.uniform(120,960);DU.append(dict(t=-r.uniform(.42,.78),l=r.uniform(1.1,1.7),x=SX+.88*x,y=SY+.88*(430+r.uniform(-14,40)),vx=(x-540)*r.uniform(.15,.55),vy=-r.uniform(20,150),r0=16,r1=r.uniform(70,150),a=r.uniform(.24,.5),p=r.uniform(0,900)))          # the dust of the fall hangs on
    for j,(x,y) in enumerate(FEET):
        for k in range(9):DU.append(dict(t=.32+.05*j+r.uniform(0,.12),l=r.uniform(.7,1.2),x=SX+.88*x+r.uniform(-24,24),y=SY+.88*y+r.uniform(-8,8),vx=r.uniform(-90,90),vy=-r.uniform(5,60),r0=12,r1=r.uniform(50,110),a=r.uniform(.25,.5),p=r.uniform(0,900)))
if mode=='lungs':
    for w0 in(.55,):
        for k in range(44):DU.append(dict(t=w0+r.uniform(0,.62),l=r.uniform(.9,1.5),x=914+r.uniform(-5,5),y=1146+r.uniform(-5,5),vx=r.uniform(40,250),vy=r.uniform(-30,60),r0=8,r1=r.uniform(46,100),a=r.uniform(.24,.46),p=r.uniform(0,900)))
if mode=='heat':
    for k in range(260):x=r.uniform(560,930);DU.append(dict(t=r.uniform(-1.7,2.5),l=r.uniform(1.1,2.0),x=-1010+2.05*x,y=560+2.05*float(np.interp(x,[520,620,725,790,850,905,930],[165,110,168,102,102,160,230]))-8,vx=r.uniform(-20,130),vy=-r.uniform(240,520),r0=34,r1=r.uniform(80,170),a=r.uniform(.16,.36),p=r.uniform(0,900),d=14))
ST=np.zeros((H,W),'f4')
for _ in range(700):ST[r.integers(0,975),r.integers(0,W)]=r.random()**3*900
ST=cv2.GaussianBlur(ST,(0,0),.9);skym=np.clip((985-gy)/14,0,1)
def go(t,a,sp=9.):return min(185.,a+t*sp)                       # source frames only forwards, slowed down with in-between frames
HY=dict(FL=FOOT,hide=44)
def frame(t):
    if mode=='fix1':
        o=breeze(t)
        u=np.clip((t-.30)/.55,0,1);e=(ez(u)+(.10*np.exp(-(t-.85)/.12)*np.sin((t-.85)*26) if t>.85 else 0)) if t>.30 else 0;o=stand(o,150,.88,SX,SY,A=hybrid(go(t,150,8),K=min(1,e),drop=112*(1-e)),**HY)
        return cam(puffs(o,t,DU,(138,176,210)),1.10+.04*t,.44*W,.56*H)
    if mode=='gasp':
        h=np.sin(t*9.5);o=stand(near(1.42)if 0 else breeze(t,NB),160,1.36,-300,652,A=hybrid(go(t,142,9),drop=22*ez(t/2)+5*h,heave=1.5*h),haze=11,**HY);v=np.clip(np.hypot((gx-.52*W)/(.62*W),(gy-.55*H)/(.42*H)),0,2);d=ez((t-.2)/2)*(.75+.25*np.sin(t*9.5+.6));o=o*(1-d*np.clip(v-.35,0,1)*.92)[...,None];m=o.mean(2,keepdims=True);o=m+(o-m)*(1-.55*d);return cam(o,1+.03*t,.5*W,.56*H)
    if mode=='slow':
        u=ez((t-.15)/1.9);o=stand(breeze(t),150,.88,SX,SY,A=hybrid(go(t,144,6),drop=105*ez((t-.35)/1.7)),**HY,sh=.62*(1-.6*u),rim=.55*(1-u));m=o.mean(2,keepdims=True);n=(m*.55+o*.45)*np.array([.60,.42,.31],'f4')+np.array([12,6,3],'f4');o=o*(1-u)+n*u;o=o+(ST*skym*np.clip((u-.45)/.5,0,1)*.9)[...,None]*np.array([1.,.97,.93],'f4')*(o.mean(2,keepdims=True)<110);return cam(o,1.04+.03*t,.44*W,.56*H)
    if mode=='lungs':
        h=np.sin((t-.05)*np.pi*2/1.5);o=stand(breeze(t,NB),150,1.36,-352,652,A=hybrid(go(t,146,7.5),heave=1.9*h,drop=-7*h),haze=11,**HY);o=o*np.array([1.05,1.0,.95],'f4');return cam(puffs(o,t,DU,(222,236,248)),1+.022*t,.6*W,.58*H)
    if mode=='heat':
        k=ez(t/1.1);b=breeze(t,NB);b=b+(255-b)*np.array([.08,.24,.42],'f4')*k*np.clip((1100-gy)/900,0,1)[...,None];b=b*np.array([1-.24*k,1-.03*k,1+.10*k],'f4');A=hybrid(go(t,145,7),heave=.8*np.sin(t*6.4));A=np.dstack([A[...,:3]*np.array([1-.18*k,1-.03*k,1+.12*k],'f4')+np.array([0,3,16],'f4')*k*(.8+.2*np.sin(t*7)),A[...,3]]);o=stand(b,150,2.05,-1010,560,A=A,haze=12,FL=FOOT,hide=44);o=puffs(o,t,DU,(250,250,248));w=np.clip((1500-gy)/200,0,1)*np.clip((gy-250)/200,0,1);o=cv2.remap(o.astype('f4'),(gx+w*k*5*NS[((gy+t*420)%H).astype(int),(gx*.8).astype(int)%W]).astype('f4'),(gy+w*k*4*NS[((gy+t*380+500)%H).astype(int),(gx*.8+300).astype(int)%W]).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);return cam(o,1.02+.035*t,.5*W,.5*H)
    if mode=='therm':
        A=hybrid(go(t,142,6));q=cv2.warpAffine(A[...,3].astype('f4'),np.float32([[.88,0,SX],[0,.88,SY]]),(W,H));B=_b150();lum=cv2.warpAffine((A[...,:3].mean(2)*A[...,3]).astype('f4'),np.float32([[.88,0,SX],[0,.88,SY]]),(W,H));k=ez(t/2.9);bd=np.exp(-((gx-SX-.88*600)/(210))**2-((gy-SY-.88*205)/110)**2)+np.exp(-((gx-SX-.88*330)/150)**2-((gy-SY-.88*205)/110)**2)
        g=BG.mean(2);sky=skym;T=.10+.24*(g/255)*(1-sky)+.018*N*(1-sky);T=T*(1-sky)+(.045+.03*np.clip((gy-600)/400,0,1))*sky;hot=.50+.10*k+(.20+.26*k)*np.clip(bd,0,1)+.035*N+.06*np.clip(lum/90,0,1);T=T*(1-q)+hot*q;T=cv2.GaussianBlur(T,(0,0),2.6);T=T+.35*cv2.GaussianBlur(q,(0,0),26)*(1-q)*.35*k;rn=np.random.default_rng(int(t*24));T=T+cv2.resize(rn.normal(0,.012,(H//4,W//4)).astype('f4'),(W,H),interpolation=cv2.INTER_NEAREST);o=cv2.applyColorMap((np.clip(T,0,1)*255).astype('u1'),cv2.COLORMAP_INFERNO).astype('f4');return cam(o,1.04+.03*t,.45*W,.54*H)
    if mode=='ears':
        u=np.clip((t-.62)/.34,0,1);e=ez(u)+(.16*np.exp(-(t-.96)/.13)*np.sin((t-.96)*24) if t>.96 else 0);f=np.sin((t-.96)*7.2)*np.clip((t-.96)*3,0,1);o=stand(breeze(t,NB),150,1.30,-262,668,A=hybrid(go(t,145,8),ear=max(0,e),flap=f),haze=10,**HY);return cam(o,1+.03*t,.6*W,.55*H)
    if mode=='same':
        o=stand(breeze(t),150,.88,SX-18,SY,A=hybrid(go(t,150,6),ear=1,flap=np.sin(t*4.4)*.8,heave=.9*np.sin(t*3.6)),**HY);o=tourist(o,.47,962,1246);return cam(o,1.0+.03*t,.5*W,.52*H)
    if mode=='ele':
        i=min(97,41+int(t*23));e=cv2.imread(f'ele2/{i:03d}.png',-1).astype('f4');a=e[...,3]/255;c=255*(np.clip(e[...,:3],0,255)/255)**.74*np.array([.92,1.0,1.10],'f4');c=c+(c-cv2.GaussianBlur(c,(0,0),6))*.35;e=np.dstack([np.clip(c,0,255)*a[...,None],a]).astype('f4');s=.375;fy=1196.;X0=205;Y0=fy-1296*s;l=cv2.warpAffine(cv2.GaussianBlur(e,(0,0),.75),np.float32([[s,0,X0],[0,s,Y0]]),(W,H),flags=cv2.INTER_LINEAR);q=l[...,3];b=breeze(t)
        z_=np.exp(-((gx-(X0+175))/300)**4-((gy-(fy-230))/330)**4)[...,None];b=b*(1-z_)+cv2.GaussianBlur(b,(0,0),1.0)*z_;w=cv2.warpAffine(q,np.float32([[1,-.9,.9*fy],[0,-.20,fy*1.20+6]]),(W,H));S=np.maximum(cv2.GaussianBlur(w,(0,0),8)*.75,np.exp(-((gx-(X0+175))/190)**2-((gy-fy-8)/34)**2)*1.05)*np.clip((gy-fy+50)/36,0,1);b=b*(1-(np.clip(S,0,1)*.70)[...,None]*np.array([.82,.90,1.],'f4'))
        Lb=b.mean(2);Lh=Lb-cv2.GaussianBlur(Lb,(0,0),sigmaX=6,sigmaY=12);Lh=np.clip(Lh/(Lh[1130:1330].std()+1e-3),-2.2,2.6);fl=fy+34*np.exp(-((gx-(X0+152))/46)**2);g=np.clip(((gy-(fl-50))/50*1.9-1.05+.42*Lh)/.40,0,1);rm=np.clip(q-np.roll(q,8,1),0,1)*q;rm=cv2.GaussianBlur(rm,(0,0),2.4);l3=l[...,:3]+q[...,None]*np.array([6,8,9],'f4')+rm[...,None]*.75*np.array([96,168,232],'f4');k=(1-g)[...,None];o=b*(1-l[...,3:]*k)+l3*k;o=tourist(o,.47,962,1246);return cam(o,1.0+.022*t,.5*W,.52*H)
NB=near(1.42) if mode in('gasp','lungs','ears') else near(2.1) if mode=='heat' else None
_b150=lambda:None
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)).astype('u1'),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p',{'same':'same','ele':'ele','ears':'ears'}.get(mode,mode)+'.mp4'],stdin=subprocess.PIPE)
    for n in range(int(SEC*24)+1):p.stdin.write(frame(n/24).astype('u1').tobytes())
    p.stdin.close();p.wait()

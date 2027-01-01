"""Place 1: the Earth cut in half, layers true to scale; outside the real Earth (NASA Blue Marble with clouds)"""
from mat import *
RK=6371.;PHI=math.radians(38);CP,SP=math.cos(PHI),math.sin(PHI);IC,CMB=1221/RK,(RK-2891)/RK
def vec(lat,lon):a,o=math.radians(lat),math.radians(lon);return np.array([math.cos(a)*math.cos(o),math.cos(a)*math.sin(o),math.sin(a)])
UP=vec(39,-98);_e=np.cross(UP,np.cross(vec(-25,-38),UP));EE=_e/np.linalg.norm(_e);NN=np.cross(UP,EE)     # up: Kansas, down: the Indian Ocean; to the right over the Caribbean and Brazil
_E=cv2.GaussianBlur(mip('earth'),(0,0),.9);_C=cv2.GaussianBlur(cv2.imread(f'{D}/tex/clouds.jpg',0).astype(F4)/255,(0,0),1.2)
def geo(a,b,c):                                                               # a along up, b along EE, c along NN
    g=[a*UP[i]+b*EE[i]+c*NN[i] for i in range(3)];la=np.arcsin(np.clip(g[2],-1,1));lo=np.arctan2(g[1],g[0]);h,w=_E.shape[:2]
    mx=((lo/np.pi+1)/2*w).astype(F4);my=((.5-la/np.pi)*h).astype(F4);s=cv2.remap(_E,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);q=cv2.remap(_C,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);return s,q
LAVA=np.array([(.02,.05,.28),(.03,.17,.72),(.07,.42,1.),(.30,.74,1.),(.72,.94,1.)],F4)
def fire(l):                                                                  # brightness -> colour of glowing iron
    l=np.clip(l,0,1)*(len(LAVA)-1);i=np.clip(l.astype(int),0,len(LAVA)-2);k=(l-i)[...,None];return LAVA[i]*(1-k)+LAVA[i+1]*k
def iron(U,V,p,t,base):                                                       # liquid iron: two real lava pictures sliding slowly through each other
    a=.020*np.sin(U*9+t*.35)+.012*np.sin(V*15-t*.5);b=.020*np.cos(V*8-t*.30)+.012*np.sin(U*13+t*.45)
    w=tex('web',U+a+t*.004,V+b,p,base).max(2);l=tex('lava',U*1.0-b,V+a-t*.005,p,base*.8,.45,.62).max(2);g=tex('lava',U+b*.7,V-a+t*.003,p,base*.8,.45,.62)[...,1];return .34*w+.16*l+.62*g
def earth(cx,cy,R,t,hole=0,dim=None,bg=True):
    X=(xx-cx)/R;Y=(yy-cy)/R;q=X*X+Y*Y;px=1/R
    f=np.zeros((H,W,3),F4)+np.array([.030,.021,.016],F4)*(1+.9*np.exp(-((xx-cx-R*.5)/(R*1.5))**2-((yy-cy)/(R*1.3))**2))[...,None]
    U=X/CP;r=np.sqrt(U*U+Y*Y);fm=np.clip((1-r)*R*CP/1.2+.5,0,1);lim=np.sqrt(q);sm=np.clip((1-lim)*R/1.2+.5,0,1)
    if R<60000:                                                            # ---- the outside
        z=np.sqrt(np.clip(1-q,0,1));x=np.minimum(X/np.maximum(lim,1),1.);b=X*CP+z*SP;c=-X*SP+z*CP
        s,cl=geo(-Y,b,c);d=np.clip(X*.66-Y*.42+z*.62,0,1)**.8;s=np.clip(s*1.5,0,1)**.86*np.array([1.06,1.,.98],F4);s=s*(1-cl[...,None]*.86)+cl[...,None]*.92
        s=s*(.05+1.10*d)[...,None];fr=np.clip(1-z,0,1)**4.;s=s+(fr*(.1+.9*d))[...,None]*np.array([.90,.62,.36],F4)*.42;f=over(f,s,sm*(X>0))
        g=np.exp(-np.clip(lim-1,0,None)*R/(R*.014+3))*(lim>=1-px)*np.clip(.1+.9*(X*.8-Y*.45),0,1)*ss(0,.45,X);f=f+(g*(1-sm))[...,None]*np.array([.80,.52,.28],F4)*.55
    BU=3.4;pf=R                                                                # ---- the cut: world unit = one Earth radius
    BS=1/900.
    g=tex('green',U,Y,pf,BS*.9,.56,.5);b2=tex('basalt',U,Y,pf,BS*.9);k=ss(.985,.56,r);gl=g.mean(2,keepdims=True);g=(gl+(g-gl)*.62)**.80*.80;bl=b2.mean(2,keepdims=True)*1.35;m=mix((g*.72+bl*.34)*np.array([.72,.94,.98],F4),(bl*.72+gl*.42)*np.array([.56,.80,1.12],F4),k[...,None]*.9)
    up=np.clip((r-.60)*12,0,1);hot=np.exp(-np.clip(r-CMB,0,None)/.055);m=m*(1-.28*np.exp(-np.clip(r-CMB,0,None)/.010))[...,None]+hot[...,None]*np.array([.02,.13,.52],F4)*.62
    cr=ss(1-46/RK-1.2*px,1-34/RK,r);cw=max(40/RK,1.6*px);cr=ss(1-cw-px,1-cw+px,r);c=tex('rock',U,Y,pf,BS*.5)*1.9*np.array([.9,1.,1.08],F4);m=over(m,c,cr)
    shade=(.66+.46*np.clip(U*.45-Y*.55+.35,-.3,1))[...,None];m=m*shade*1.18
    if CMB*R>2:
        L=iron(U*1.25,Y*1.25,pf/1.25,t,BS*.85);L=np.clip(L*.92+.22*ss(CMB,IC,r)+.06,0,1)*.80;li=fire(L);li*=(1-.45*np.exp(-np.clip(CMB-r,0,None)/.022))[...,None]
        oc=np.clip((CMB-r)*R*CP/1.3+.5,0,1);m=over(m,li,oc)
        ii=tex('lava',U*.8,Y*.8,pf/.8,BS*.8,.45,.62)[...,1]*.5+tex('frost',U,Y,pf,BS*.9)[...,1]*.55;I=fire(np.clip(.60+.40*ii-.10*(r/IC)**2,0,1))*1.06;ic=np.clip((IC-r)*R*CP/1.3+.5,0,1)
        ht=np.exp(-np.clip(r-IC,0,None)/.05)*(1-ic);m=m+ht[...,None]*np.array([.10,.26,.34],F4);I*=(1-.18*np.exp(-np.clip(IC-r,0,None)/.012))[...,None];m=over(m,I,ic)
    if dim is not None:m=m*dim
    ed=np.exp(-np.abs(1-r)*R*CP/2.2)*fm;m=m+ed[...,None]*.10;f=over(f,m,fm)
    if hole:                                                                    # ---- the hole along the axis
        f=channel(f,cx,cy-R,cy+R,hole,lava=(cy,CMB*R))
    return f
def channel(f,cx,y0,y1,w,lava=None):
    d=np.abs(xx-cx);ins=np.clip(w/2-d+.5,0,1)*np.clip(yy-y0+2,0,1)*np.clip(y1-yy+2,0,1);u=np.clip((xx-cx)/(w/2),-1,1)
    c=.030+.10*np.clip(-.8*u+.35,0,1);col=np.stack([c*1.15,c*1.0,c*.92],-1)
    rim=np.exp(-((d-w/2-1)/1.3)**2)*np.clip(yy-y0+1,0,1)*np.clip(y1-yy+1,0,1);ao=np.exp(-np.clip(d-w/2,0,None)/4)*np.clip(yy-y0+1,0,1)*np.clip(y1-yy+1,0,1)
    f=f*(1-.55*ao[...,None]);f=f+rim[...,None]*np.array([.26,.33,.37],F4)*np.where(xx<cx,1.,.55)[...,None];return over(f,col,ins)
def dot(f,x,y,s=7.,trail=0.,a=1.,col=(1.,1.,1.)):                              # the falling one: a small light with a fading trail
    g=gauss(x,y,s*3.0)*.50+gauss(x,y,s*8)*.16
    if trail>2:tr=np.exp(-((xx-x)/(s*.55))**2)*np.clip((yy-(y-trail))/trail,0,1)**2*(yy<y)*.75;g=g+tr
    f=f+(g*a)[...,None]*np.array([.80,.92,1.],F4);m=np.clip(s-np.hypot(xx-x,yy-y)+.5,0,1)*a;return over(f,col,m)

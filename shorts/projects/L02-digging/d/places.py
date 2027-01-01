"""Places 2 to 8. Every place is one function with parameters; the pieces in pieces.py only change one of them."""
from mat import *
# CX, the middle of every shaft, comes from mat.py
def sky(f,yg,p=1.,a=1.,x=0,k=2.3):                                             # the evening sky of every surface: its lower edge is the ground
    if yg<2:return f
    s=mip('sky',0);h,w=s.shape[:2];q=1/k/p;U=((xx-W/2)*q+w*.525+x);V=h-26+(yy-yg)*q
    g=cv2.remap(s,U.astype(F4),np.clip(V,0,h-1).astype(F4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)*a;return over(f,g,np.clip(yg-yy+.5,0,1))
def soil(f,yg,th,seed=0):                                                      # the thin dark skin of earth and grass
    j=n1(np.arange(W)/5.,seed,4)*th*.16;e=yg+j[None];d=yy-e;m=np.clip(d+.8,0,1)*np.clip((th*(1+.35*n1(np.arange(W)/37.,seed+1))[None]-d)/max(1.5,th*.35),0,1)
    r=tex('rock',xx/300,yy/300,300,1/300.)*np.array([.34,.46,.55],F4);r=r+np.exp(-np.clip(d,0,None)/max(1.5,th*.16))[...,None]*np.array([.03,.12,.09],F4);return over(f,r,m)
def strat(n,ax,ay,p,base,col=1.,con=1.,ox=.5,oy=.5):                            # a wall of stone fixed to the world: ax, ay = screen place of world 0,0; p pixels per unit
    return tex(n,(xx-ax)/p,(yy-ay)/p,p,base,ox,oy)*np.asarray(col,F4)
def glow(f,x,y,r,a=1.,col=(.22,.55,1.),k=2.2):                                  # warm light on stone: brightens what is there
    g=(gauss(x,y,r)*a)[...,None];return f*(1+g*np.array(col,F4)*k)+g*np.array(col,F4)*.035
def water(f,m,ax,ay,p,t,y0,deep=900.,k=.90,tint=(1.15,.95,.9),bright=1.):        # water in the mask m, surface at y0
    U=(xx-ax)/p;V=(yy-ay)/p;w=mip('water',1);h,wd=w.shape[:2];sh=12*np.sin(xx/97.+t*.7)+9*np.sin(yy/61.-t*.9)
    s=cv2.remap(w,(xx*.62+60+sh*.5+t*5).astype(F4),np.clip((yy-y0)*.55+h*.05+sh*.3,0,h-1).astype(F4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    sl=s.mean(2,keepdims=True);s=sl*1.25**0+(s-sl)*.50;s=s*(.45+2.6*np.clip(s.mean(2,keepdims=True)-.06,0,1));c=(s*np.array([1.05,.98,.80],F4)*1.05+np.array([.075,.056,.022],F4))*np.array(tint,F4)*bright*.56*(.30+.80*np.exp(-np.clip(yy-y0,0,None)/deep))[...,None]
    return f*(1-(m*k)[...,None])+c*m[...,None]+f*c*m[...,None]*.9
def disk(f,cx,y,rx,ry,c,a=1.,edge=.5):                                            # a flat round surface seen a little from above: back half behind the cut
    m=np.clip((1-np.sqrt(((xx-cx)/rx)**2+np.clip(y-yy,0,None)**2/ry**2))*ry+.5,0,1)*np.clip(y-yy+.5,0,1)*a;f=over(f,c,m)
    l=np.exp(-((yy-y)/1.5)**2)*np.clip(rx-np.abs(xx-cx),0,1)*edge*a;return f+l[...,None]*np.array([1.,.97,.9],F4)
def ripples(cx,y,rx,ry,t,k=1.):                                                  # water seen from above, flattened
    U=(xx-cx)/rx;V=(yy-y)/ry;r=mip('ripple',1);h,w=r.shape[:2];s=cv2.remap(r,(w*.5+U*w*.28+14*np.sin(t*.8+V*5)).astype(F4),(h*.5+V*h*.34+10*np.sin(t*1.1+U*6)).astype(F4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return s*np.array([1.05,1.0,.85],F4)*k+np.array([.20,.155,.07],F4)*(.8+.4*np.clip(-U,-1,1))[...,None]
def edges(cx,w,k=0,rough=.05,p=1.,y0=0.,f=.02):                                  # the two edges of a hole cut by hand or drill
    z=(np.arange(H)-y0)/p;a=w*rough;return cx-w/2+n1(z*f*p,k)*a*2,cx+w/2+n1(z*f*p+91,k+1)*a*2
# ------------------------------------------------------------------ 2 the well in the chalk
def well(t,yg,p,dig,w=46,mark=None,ma=1.,skyk=1.,lampk=1.):
    """yg: screen height of the ground, p: pixels per metre, dig: depth of the well in metres, mark: 120 m line 0..1"""
    f=strat('chalk',CX,yg,p,1/2.,1.,ox=.45,oy=.02);f=f*light(1250,yg+390,1000,760,.10,1.06)*np.array([.93,.985,1.],F4)
    fl=np.clip((yy-yg)/(p*390),0,1)[...,None];f=f*(1-.38*fl)
    yb=yg+dig*p;l,r=edges(CX,w,2,.06,p,yg,.05);wall=strat('chalk',CX,yg,p,1/2.,(.80,.90,1.),ox=.2,oy=.02)
    f,m,u,c,back=shaft(f,l,r,yg-2,yb,wall,.10,.55,260.);fl=.93+.05*math.sin(t*9.1)+.04*math.sin(t*14.7)
    if lampk>0:
        f=glow(f,CX,yb-10,w*3.2,.75*fl*lampk);f=f+(gauss(CX,yb-9,w*.75,w*1.1)*m*fl*lampk)[...,None]*np.array([.16,.44,.86],F4)*.9+(gauss(CX,yb-7,5.5)*fl*lampk)[...,None]*np.array([.55,.85,1.],F4)*1.2
    f=sky(f,yg,skyk);f=soil(f,yg,max(5,p*3.2));m2=np.clip(xx-l[int(min(H-1,max(0,yg+9)))]+.5,0,1)*np.clip(r[int(min(H-1,max(0,yg+9)))]-xx+.5,0,1)*np.clip(yy-yg+4,0,1)*np.clip(yg+p*6+6-yy,0,1);f=f*(1-.86*m2[...,None])
    if mark:
        y=yg+120*p;f=dash(f,(DL,y),(DL+(1560-DL)*mark,y),BLU,4.,26,17,ma)
    return f
def bottom(t,p,lift,yf=640,w=430,gush=0.):
    """close to the floor of the well: p pixels per metre, lift in metres; under the thin plug is water"""
    f=strat('chalk',CX,yf,p,1/300.,(.93,.985,1.),ox=.30,oy=.55)*.92;L=gauss(CX+20,yf-60,560,420)[...,None];f=f*(.13+.95*L)*np.array([.80,.95,1.06],F4)
    l,r=edges(CX,w,5,.018,p,yf,.012);yw=yf+.55*p                                 # water under the plug fills a hollow wider than the shaft
    hol=900+70*n1(np.arange(H)/60.,3);hm=ss(0,1,1.02-(((xx-CX)/(w*.5+20+np.clip((yy-yf-.28*p)*2.6,0,540)))**2+0))*np.clip(((yy-(yf+(.30-lift*.95*np.exp(-((xx[0]-CX)/(w*.50))**6))*p+26*n1(xx[0]/90.,8))))/3,0,1)
    f=water(f*(1-.5*hm[...,None]),hm,CX,yw,p,t*1.7,yf+.25*p,520.,.95,bright=1.25)
    up=gauss(CX,yf+.62*p,330,170)*hm;f=f+(up*(.30+.10*np.sin(t*2.)))[...,None]*np.array([.50,.40,.12],F4)
    wall=strat('chalk',CX,yf,p,1/300.,(.86,.95,1.),ox=.62,oy=.35);y1=yf-lift*p
    f,m,u,c,back=shaft(f,l,r,-10,y1+34,wall,.05,.62,2600.,.0,False,.25)
    wy=np.clip((y1-yy)/420,0,1);f=f*(1-m[...,None]*(.15+.75*wy[...,None]))
    fl=.95+.03*math.sin(t*9)+.03*math.sin(t*15.3);f=f+(gauss(CX,y1-110,260,210)*m*fl)[...,None]*np.array([.05,.17,.36],F4)
    # the plug: one slab of chalk with a broken lower edge and a seen top
    ys=(yy-y1);th=.42*p+20*n1(xx[0]/70.,11)[None]+10*n1(xx[0]/17.,12)[None];inx=np.clip(xx-l[:,None]-3,0,1)*np.clip(r[:,None]-xx-3,0,1)
    pm=np.clip(ys+.5,0,1)*np.clip(th-ys+.5,0,1)*inx;pl=tex('chalk',(xx-CX)/p,(yy-y1)/p,p,1/300.,.30,.62)*np.array([.90,.97,1.],F4)*(.62+.34*np.exp(-np.clip(ys,0,None)/60))[...,None]*(.55+.6*gauss(CX,y1,330,300))[...,None];f=over(f,pl,pm)
    tp=np.clip((1-np.sqrt(((xx-CX)/(w/2-4))**2+np.clip(y1-yy,0,None)**2/40.**2))*40+.5,0,1)*np.clip(y1-yy+.5,0,1);tc=tex('chalk',(xx-CX)/p,(yy-y1)/p*6,p,1/300.,.5,.5)*(.95+.75*gauss(CX,y1,190,80))[...,None]*np.array([.70,.88,1.],F4);f=over(f,tc,tp)
    wet=(np.exp(-((xx-l[:,None]-4)/5)**2)+np.exp(-((r[:,None]-4-xx)/5)**2))*np.clip(ys+30,0,1)*np.clip(th-ys+8,0,1)*min(1,lift*9);f=f+wet[...,None]*np.array([.55,.46,.24],F4)*.45
    f=put(f,cut('lamp',215),CX+78,y1-10,(.95,.98,1.),shadow=.6);f=f+(gauss(CX+78,y1-66,30,34)*fl)[...,None]*np.array([.10,.42,.85],F4)*.75+(gauss(CX+78,y1-66,120)*fl)[...,None]*np.array([.03,.12,.26],F4)
    return f,y1
# ------------------------------------------------------------------ 3 the lake above the salt mine
ROOMS=[(-335,-262),(-226,-150),(-112,-52),(-20,48),(88,160),(200,270),(312,392)]      # halls of the mine, metres from the middle
def lake(t,yg,p,drill=None,fall=0.,flood=0.,sink=0.):
    """drill: depth of the bit in metres; fall 0..1 water falling into the mine; flood 0..1 mine full; sink 0..1 the wide hole under the lake"""
    f=strat('rock',CX,yg,p,1/2.1,(.80,.92,1.05),ox=.5,oy=.3)*light(1250,max(yg+300,380),1000,720,.16,1.25)
    yt=yg+ (170+95*((xx[0]-1130)/700)**2*1.+16*n1(xx[0]/120.,4))*p;sm=ss(-7,7,yy-yt[None]);s=strat('salt',CX,yg,p,1/2.,(1.02,1.02,1.),ox=.55,oy=.29)*1.16*light(1250,max(yg+520,620),1050,620,.16,1.10);f=over(f,s*(1-.30*np.exp(-np.clip(yy-yt[None],0,None)/16))[...,None],sm)
    roof=yg+(400-24)*p;yb=yg+400*p
    for i,(a,b) in enumerate(ROOMS):
        a,b=CX-28+a*p,CX-28+b*p;q=p/2.
        if b<-50 or a>W+50:continue
        l,r=edges((a+b)/2,b-a,20+i,.02,1,0,.03);top=roof+5*q*n1((np.arange(W)-a)/31./q,i)[None];m=np.clip(xx-l[:,None],0,1)*np.clip(r[:,None]-xx,0,1)*np.clip(yy-top+.5,0,1)*np.clip(yb+2*q*n1((np.arange(W)-a)/20./q,i+9)[None]-yy+.5,0,1)
        u=np.clip((xx-(a+b)/2)/((b-a)/2),-1,1);bk=strat('salt',CX,yg,p,1/2.,(.42,.66,.92),ox=.3,oy=.2)*(.14+.95*np.exp(-((xx-a*.35-b*.65)/(44*q))**2-((yy-roof-20*q)/(34*q))**2)*(1-.8*min(1,flood*2)))[...,None]
        f=f*(1-(np.exp(-np.maximum(np.maximum(a-xx,xx-b),np.maximum(roof-yy,yy-yb)).clip(0)/(7*q))*.30)[...,None]);f=over(f,bk,m);e=np.exp(-((yy-yb)/1.6)**2)*np.clip(xx-a,0,1)*np.clip(b-xx,0,1);f=f+e[...,None]*.16
        if flood:
            y0=mix(yb,roof-4,min(1,flood*1.0));f=water(f,m*np.clip(yy-y0,0,1),CX,y0,1,t+i,y0-120,500.,.9,bright=1.55)
    if sink:                                                                   # the crater: wide under the lake, narrow down to the mine
        z=np.clip((np.arange(H)-yg)/(roof-yg),0,1);hw=mix(7,8+215*np.exp(-z/.17)+22*(1-z),sink)*(1+.10*n1(np.arange(H)/34.,31));m=np.clip(hw[:,None]-np.abs(xx-CX-10*n1(np.arange(H)/50.,33)[:,None])+.5,0,1)*(yy>yg)*(yy<roof+14);f=f*(1-.35*np.exp(-np.clip(np.abs(xx-CX)-hw[:,None],0,None)/10)*(yy>yg)*(yy<roof))[...,None];f=water(f,m,CX,yg,1,t,yg-60,760.,.96,bright=1.75)
    f=sky(f,yg);f=soil(f,yg,7)
    lx=np.clip((xx-380)/60,0,1)*np.clip((1840-xx)/60,0,1);th=max(6.,3*p);lm=lx*np.clip(yy-yg+2.5,0,1)*np.clip(yg+th*np.clip(lx*2,0,1)-yy+.5,0,1)
    f=over(f,np.array([.56,.47,.34],F4)*(.75+.25*np.sin(xx/9.+t*2)*np.sin(xx/23.-t))[...,None],lm);f=f+(np.exp(-((yy-yg+1)/1.3)**2)*lx)[...,None]*np.array([.55,.62,.72],F4)*.8
    if drill is not None:
        yd=yg+drill*p;x=CX-28;f=line(f,(x,yg-6),(x,yd),(.62,.66,.70),4.,1,.7);f=line(f,(x-1,yg-6),(x-1,yd),(.95,.97,1.),1.2,.8,0);f=line(f,(x,yd-13),(x,yd),(.85,.9,.95),9.,1,.6)
        if fall:
            y1=min(yb,roof+(yb-roof)*min(1,fall*3));k2=p/2.;q=np.exp(-((xx-x-3*np.sin(yy/9+t*9))/((3+3*fall)*k2+(yy-roof).clip(0)*.10))**2)*np.clip(yy-roof+6,0,1)*np.clip(y1-yy,0,1);f=over(f,np.array([.98,.90,.72],F4)*(.75+.25*np.sin(yy/5.-t*30))[...,None],q*.92)
            po=np.clip(fall*1.5-.4,0,1);f=over(f,np.array([.80,.68,.48],F4),np.clip((yy-yb+(2+4*po)*k2)/2,0,1)*np.clip(yb-yy+2,0,1)*np.clip((62*k2*po-np.abs(xx-x-14*k2))/12,0,1)*np.clip(xx-(CX-28-20*p),0,1)*.9)
        f=put(f,cut('rig',112),x-2,yg+4,(.92,.95,1.05))
    return f
def barges(f,P,t,sc=1.):                                                             # P: list of (x, y, angle, alpha); real scale is impossible here: about three times too long
    for x,y,a,al in P:
        b=np.zeros((17,82,4),F4);b[1:16,1:81,3]=1;b[1:4,1:81,:3]=(.66,.76,.84);b[4:16,1:81,:3]=steel(np.repeat(np.arange(80,dtype=F4)[None]*3+900,12,0),np.linspace(-.6,.9,12,dtype=F4)[:,None].repeat(80,1),1.)*np.array([.55,.80,1.45],F4);b[4:16,9:80:12,:3]*=.55;b[11:16,1:5]=0;b[11:16,77:81]=0;b=cv2.resize(b,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR);f=put(f,b,x,y,ang=a,al=al,anchor='mid')
    return f
# ------------------------------------------------------------------ 4 the shaft with the column of air
SW=300
def airwall(ax,ay,p,base):return strat('basalt',ax,ay,p,base,(1.15,1.25,1.34),ox=.4,oy=.4)
def air(t,y0,w=SW,tex_p=300.,dens=None,warm=None,wall='rock',lines=(),la=.8,lt=None,bot=H+50,solid=None,sl=1.,top_sky=True,wx=0.,grow=1.,person=False):
    """y0: screen height of the surface (may be far above the picture); dens(y) 0..1 how thick the air looks, warm(y) 0..1; lines: heights of the borders between equal portions; solid: height of the frozen floor"""
    Y=np.arange(H,dtype=F4);f=strat(wall,CX,y0,tex_p,1/tex_p*.9,(.84,.94,1.04),ox=.5,oy=.5)*light(1240,520,900,820,.15,1.55)
    l,r=edges(CX,w,41,.012,tex_p,y0,.014);wl=strat(wall,CX,y0,tex_p,1/tex_p*.9,(.9,1.,1.06),ox=.3,oy=.2)*.9
    f,m,u,c,bk=shaft(f,l,r,y0-2,bot,wl,.16,.62,1500.,.10)
    d=(dens(Y) if dens else np.full(H,.15))[:,None];wm=(warm(Y) if warm else np.zeros(H))[:,None]
    s=mip('sky',1);h,wd=s.shape[:2];cl=cv2.remap(s,(wd*.30+(xx-CX)*1.1+10*np.sin(yy/140+t*.25)).astype(F4),(h*.30+(yy%2000)*.34*min(1,1080/H)+t*4).astype(F4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).mean(2,keepdims=True)
    cool=np.array([.96,.80,.62],F4);hot=np.array([.26,.55,1.],F4);col=(cool*(1-wm[...,None])+hot*wm[...,None])*(.55+1.25*cl)*(.72+.34*np.clip(-u*.8+.5,0,1.3))[...,None]
    a=(m*np.clip(d,0,1))[...,None];f=f*(1-a)+col*a
    for i,y in enumerate(lines):
        if y0-4<y<min(bot,H+20):
            e=w*.055;yc=y-e*np.sqrt(np.clip(1-u*u,0,1))                        # a border: a thin flat ring, seen a little from above
            k=m*la*(1. if lt is None else lt[i]);q=np.exp(-((yy-y)/1.35)**2)*k;b=np.exp(-((yy-yc)/1.0)**2)*k*.35;f=f+(q*.85+b)[...,None]*np.array([1.,.97,.92],F4)
    if solid is not None:
        e=w*.10;j=10*n1(xx[0]/23.,51)[None]*(1-grow)+5*n1(xx[0]/41.,52)[None]*(1-grow);yc=solid-e*np.sqrt(np.clip(1-u*u,0,1))
        fr=tex('ice',(xx-CX)/330,(yy-solid)/330,330,1/330.,.5,.5);top=tex('ice',(xx-CX)/330,(yy-solid)/70,330,1/330.,.35,.3);front=m*np.clip(yy-solid-j+.5,0,1)*sl;tm=m*np.clip((yy-yc)/1.2+.5,0,1)*np.clip(solid+j-yy+.5,0,1)*sl
        sh=(.52+.34*np.exp(-np.clip(yy-solid,0,None)/240)+.20*np.clip(-u*.9,-.6,1))[...,None];f=over(f,(fr-.80)*.85+np.array([.97,.94,.91],F4)*(sh+.08),front);f=over(f,(top-.80)*1.6+np.array([1.02,.99,.95],F4)*(.80+.16*np.clip(-u,-1,1))[...,None],tm)
        f=f+(np.exp(-((yy-solid-j)/1.6)**2)*m*sl)[...,None]*.20;gl=np.exp(-np.clip(yc-yy,0,None)/60)*np.clip(yc-yy,0,1)*m*.22*sl;f=f+gl[...,None]*np.array([1.,.94,.88],F4)
    if y0>2 and top_sky:
        f=sky(f,y0);f=soil(f,y0,8,3);yi=int(min(H-1,y0+9));m2=np.clip(xx-l[yi]+.5,0,1)*np.clip(r[yi]-xx+.5,0,1)*np.clip(yy-y0+5,0,1)*np.clip(y0+13-yy,0,1);f=f*(1-.55*m2[...,None])+m2[...,None]*np.array([.20,.19,.17],F4)*.5
    return f
# ------------------------------------------------------------------ 5 the borehole
def hole(t,yg,p,dep,w=26,wall='rock',base=1/24.,branch=None,off=0.,x=CX,lo=.17,hi=1.62):
    """a drilled hole dep km deep, p pixels per km"""
    f=strat(wall,CX+off,yg,p,base,(.86,.95,1.03),ox=.5,oy=.45)*light(1230,520,960,800,lo,hi);z=np.clip((yy-yg)/(13*p),0,1)[...,None];f=f*(1-.25*z);yb=yg+dep*p
    wl=strat(wall,CX+off,yg,p,base,(.5,.56,.6));f,m,u,c,b=shaft(f,x-w/2,x+w/2,yg-2,yb,wl,.05,.40,420.,.2,True,.40)
    return f,m,u
def bore(t,gap,bit,p=1.,xo=0.,wb=230.):
    """close to the walls of the borehole. gap(y): half width for every row; bit: height of the drill bit (its lower end)"""
    Y=np.arange(H,dtype=F4);g=gap(Y)[:,None];d=(wb/2-g)                         # how far the wall has come in
    s=np.where(xx<CX,1.,-1.);a=np.abs(xx-CX);fall=np.exp(-np.clip(a-g,0,None)/330.);U=(xx-s*d*fall)/300.;V=(yy+20*np.clip(d,0,200)/100*np.exp(-np.clip(a-g,0,None)/160.)*0)/300.
    f=tex('granite',U,V,300.,1/300.*.55,.5,.5);r=tex('rock',U,V,300.,1/300.,.5,.4);f=(f*.55+r*.55)*np.array([.72,.84,.95],F4);f=f*light(1260,520,960,800,.12,1.15)
    st=np.clip(d/70,0,1)*np.exp(-np.clip(a-g,0,None)/95.);f=f*(1+.30*st[...,None]*np.array([.1,.45,1.],F4))
    wl=tex('rock',xx/300.,yy/300.,300.,1/300.,.3,.3)*np.array([.6,.72,.8],F4);ga=gap(Y);f,m,u,c,b=shaft(f,CX-ga+2*n1(Y/14.,61),CX+ga+2*n1(Y/14.,62),-20,H+20,wl,.07,.45,2000.,0,False,.45)
    return f,m
def steel(Y,u,k=1.):                                                              # round steel: u -1..1 across, Y along, from a real photo of pipes
    P=mip('pipes',0);h=P.shape[0];c0,c1=PIPE;s=cv2.remap(P,(c0+(np.clip(u,-1,1)*.46+.5)*(c1-c0)).astype(F4),(np.abs((Y%(2*h-4))-h+2)).astype(F4),cv2.INTER_LINEAR);l=s.mean(2,keepdims=True);s=(l+(s-l)*.35);return s*np.array([.88,.93,1.],F4)*(.07+1.05*np.clip(1-((u-.35)/1.0)**2,0,1)**1.4)[...,None]*k
def drill(f,yb,w=196,turn=0.,al=1.,x=CX,bit=True,k=1.):                                # drill pipe, collar and bit; yb: lower end of the bit
    def part(f,hw,a,b,dark=1.,wav=0.):
        hw=np.broadcast_to(np.asarray(hw,F4),(H,))[:,None];u=(xx-x)/np.maximum(hw,1);m=np.clip(hw-np.abs(xx-x)+.5,0,1)*np.clip(yy-a+.5,0,1)*np.clip(b-yy+.5,0,1);return over(f,steel(yy-yb+20000,u,dark*k),m*al),m,u
    Y=np.arange(H,dtype=F4)
    f,_,_=part(f,w*.235,-20,yb-w*1.35);f,_,_=part(f,w*.33,yb-w*1.55,yb-w*.60,.80)
    if not bit:return f
    u=(xx-x)/(w*.5);le=yb-w*(.13*np.abs(np.sin(np.pi*1.5*u+turn*.5))**.8+.035*np.abs(((u*5.5+turn*1.2)%1.)*2-1))               # the lower edge: three cones with teeth
    hb=w*.5*np.where(yb-Y>w*.78,1-(yb-Y-w*.78)/w*1.5,1.);hb=np.where((yb-Y>=0)&(yb-Y<=w*1.0),hb,0)[:,None];m=np.clip(hb-np.abs(xx-x)+.5,0,1)*np.clip(le-yy+.5,0,1)
    c=steel(yy*1.3,(u*1.5+2.)%1.*1.5-.8,.55)*(.45+.75*np.clip(1-((u-.3)/1.1)**2,0,1))[...,None];gr=np.exp(-((np.abs((u*1.5+turn*.16+.5)%1.-.5)-.5)/.045)**2)*(yy>yb-w*.70);c=c*(1-.7*gr)[...,None]
    c=c+(np.exp(-((yy-le+w*.03)/3.)**2)*.20)[...,None]*np.array([.8,.95,1.],F4);f=over(f,c*k,m*al)
    return f
PIPE=(470.,655.)
# ------------------------------------------------------------------ 6 the floor of the sea
def sea(t,ys,p,zf,zm,off=0.,land=False,lk=1.,skyk=1.):
    """ys: surface of the sea on the screen, p pixels per km, zf: depth of the sea floor, zm: lower edge of the crust (functions of x in km)"""
    X=(xx[0]-CX)/p;f0=ys+zf(X)*p+2.2*n1(X*p/46.,71);m0=ys+zm(X)*p+3*n1(X*p/90.,72)
    f=mantle((xx-CX)/300.,(yy-ys)/300.,300.,1/300.,.5,.3)*1.30*light(1240,760,1100,560,.25,1.20);b=(strat('basalt',CX,ys,p,1/p*.9,(1.0,1.12,1.25),ox=.5,oy=.4)*.75+strat('rock',CX,ys,p,1/p*.9,(1.12,1.0,.88),ox=.60,oy=.30)*.55);r=strat('rock',CX,ys,p,1/p*.9,(.86,.94,1.02),ox=.5,oy=.4)*1.28
    L=ss(-1,1,lk*(-1+0*X)) if not land else ss(-60/p-4/p,60/p-4/p,-(X-land))
    cr=mix(b,r,np.asarray(L)[None,:,None] if land else 0.)*light(1240,ys+330,1150,620,.24,1.22);cm=np.clip(m0[None]-yy+.5,0,1);f=f*(1-.35*np.exp(-np.clip(yy-m0[None],0,None)/12)*(yy>m0[None]))[...,None];f=over(f,cr,cm);f=f+(np.exp(-((yy-m0[None])/1.6)**2))[...,None]*np.array([.20,.30,.30],F4)*.7
    wm=np.clip(f0[None]-yy+.5,0,1)*np.clip(yy-ys+.5,0,1);f=f*(1-.30*np.exp(-np.clip(yy-f0[None],0,None)/9)*(yy>f0[None]))[...,None];wf=water(np.zeros_like(f)+.02,np.ones((H,W),F4),CX,ys,p,t,ys,max(160.,2.2*p),.98,bright=1.45)*light(1240,ys+120,1150,700,.35,1.15);f=over(f,wf,wm)
    f=f+(np.exp(-((yy-f0[None])/1.7)**2)*(f0[None]>ys+2))[...,None]*np.array([.42,.44,.40],F4)*.55
    f=sky(f,ys,skyk)
    if land is not False:
        g=ss(land*p+CX+8,land*p+CX-260,xx[0])[None];h=ys-3-9*g-3*g*n1(xx[0]/80.,77)[None];lm=np.clip(yy-h+.5,0,1)*np.clip(ys+4-yy,0,1)*(g>.01);f=over(f,np.array([.05,.085,.075],F4),lm)
    return f,f0,m0
# ------------------------------------------------------------------ 7 iron that sinks in rock
def sinking(t,tip,L=520.,wm=46.,scroll=0.,z=1.,x=CX,seam=1.,base=1/300.):
    """tip: height of the lower end, L length, wm half width of the iron, scroll: how far the camera went down with it"""
    Y=np.arange(H,dtype=F4);s=(tip-Y)/L;prof=np.where((s>0)&(s<1),np.clip(s/.16,0,1)**.5*np.clip(1-s,0,1)**.95*1.18,0.);w=wm*prof*(1+.10*n1((Y-scroll)/38.,81))
    cr=np.where((Y>=tip-6)&(Y<tip+L*.20),2.6*np.clip(1-(Y-tip)/(L*.20),0,1),0.)                       # the crack that runs ahead
    jx=x+9*z*n1((Y+scroll)/(150.*z),83)+3*n1((Y+scroll)/(31.*z),84);hw=np.maximum(w,cr)[:,None];c=jx[:,None];sg=np.where(xx<c,1.,-1.);a=np.abs(xx-c);U=(xx-x+sg*hw*np.exp(-np.clip(a-hw,0,None)/(190*z)))/(300.*z);V=(yy+scroll)/(300.*z)
    f=mantle(U,V,300.*z,base,.5,.30)*1.25*light(1240,500,980,820,.14,1.15)
    ab=np.clip((tip-L-Y)/(60.*z),0,1)*np.exp(-np.clip(tip-L-Y,0,None)/(420.*z));sm=np.exp(-((xx-c)/1.6)**2)*ab[:,None]*seam;f=f*(1-.75*sm[...,None]);f=f+(np.exp(-((xx-c)/(11*z))**2)*ab[:,None]**2)[...,None]*np.array([.02,.10,.34],F4)*seam
    hot=np.exp(-np.clip(a-hw,0,None)/(40*z))*ss(0,.25,s)[:,None]*np.clip((1-s)*3,0,1)[:,None];hot2=gauss(x,tip-L*.25,230*z,L*.55);f=f*(1+(hot*1.3+hot2*.55)[...,None]*np.array([.02,.35,1.5],F4))+hot[...,None]*np.array([.01,.10,.42],F4)*.8
    from earth import iron,fire
    u=np.clip((xx-c)/np.maximum(hw,1),-1,1);i=iron((xx-c)/(420.*z),(yy-tip)/(420.*z)-.05*t,420.*z,t*1.6,1/420.);k=np.clip(.62+.38*i-.30*np.abs(u)**3+.10*(1-s[:,None]),0,1);m=np.clip(hw-a+.5,0,1);m*=(Y>tip-L)[:,None];lava=fire(k)*1.08
    cm=ss(tip-26,tip+2,Y)[:,None];f=over(f,lava*(1-cm[...,None])+np.array([.05,.16,.42],F4)*cm[...,None]*.5,m);f=f+(blur((m*(1-cm)).astype(F4),26*z))[...,None]*np.array([.03,.13,.34],F4)*.6
    return f
# ------------------------------------------------------------------ 8 the three signs: one round hole, cut open, closed by water, rock or air
def sign(t,kind,k,cx=CX,R=235.,yt=330.,a=1.,win=None):
    """k 0..1: how far the hole is closed"""
    ry=R*.25;ro=tex('rock',(xx-CX)/300.,(yy-yt)/300.,300.,1/300.,.5,.5);f0=ro*np.array([.84,.94,1.04],F4)*1.05
    Y=np.arange(H,dtype=F4);g=np.full(H,R);U=xx
    if kind=='rock':
        h=ss(yt+6,yt+150,Y);b=(1.+.07*n1(Y/46.,90))*h;g=R*(1-np.clip(k*1.13*b,0,1));d=(R-g)[:,None];aa=np.abs(xx-cx);sg=np.where(xx<cx,1.,-1.);U=xx-sg*d*(np.exp(-np.clip(aa-g[:,None],0,None)/300.) if win is None else np.clip(1-np.clip(aa-g[:,None],0,None)/(win-g[:,None]),0,1));f0=tex('rock',(U-CX)/300.,(yy-yt)/300.,300.,1/300.,.5,.5)*np.array([.84,.94,1.04],F4)*1.05
        st=np.clip(d/R,0,1)*np.exp(-np.clip(aa-g[:,None],0,None)/90.)*4*k*(1-k*.75)*(1. if win is None else .45*ss(win,win*.5,aa));f0=f0*(1+.5*st[...,None]*np.array([.05,.30,.8],F4))
    # top: the ground, seen flat
    V=(yy-yt);gr=tex('rock',(xx-CX)/300.,V/75.,300.,1/300.,.25,.75)*np.array([.80,.95,1.02],F4)*1.35;tp=np.clip(yt-yy+.5,0,1);f0=over(f0,gr*(.50+.62*ss(yt-250,yt,yy))[...,None]*(ss(yt-300,yt-120,yy))[...,None],tp)
    g2=np.maximum(g,.0);wl=tex('rock',(xx-CX)/300.,(yy-yt)/300.,300.,1/300.,.2,.3)*np.array([.84,.94,1.02],F4);yb=H+40
    u=np.clip((xx-cx)/np.maximum(g2,1)[:,None],-1,1);c=np.sqrt(1-u*u);front=np.clip(g2[:,None]-np.abs(xx-cx)+.5,0,1)*np.clip(yy-yt+.5,0,1);ue=(xx-cx)/R;el=np.clip((1-np.sqrt(ue*ue+((yy-yt)/ry)**2))*ry+.5,0,1)*np.clip(yt-yy+.5,0,1);uu=np.where(yy<yt,np.clip(ue,-1,1),u);cc=np.sqrt(np.clip(1-uu*uu,0,1))
    s=(.085+1.25*np.clip(-.72*uu+.40*cc,0,1)**1.15)*np.exp(-np.clip(yy-yt+ry,0,None)/430.);m=np.maximum(front,el)
    ao=np.exp(-np.clip(np.abs(xx-cx)-g2[:,None],0,None)/16)*(yy>yt)*.30*(g2[:,None]>2);f=f0*(1-ao[...,None]);f=over(f,wl*s[...,None],m)
    lip=np.exp(-((yy-yt)/1.6)**2)*np.clip(np.abs(xx-cx)-R,0,1)*.16;f=f+lip[...,None]*np.array([.8,.95,1.],F4);hl=np.exp(-((xx-cx+g2[:,None]+1)/1.6)**2)*(yy>yt)*.26*np.exp(-(yy-yt)/500.)*(g2[:,None]>3);f=f+hl[...,None]*np.array([.75,.92,1.],F4)
    if kind=='rock' and k>.3:
        j=n1(Y/40.,95)[:,None]*9;q=np.exp(-((xx-cx-j*.35)/(1.7+6*(1-k)))**2)*ss(yt+70,yt+170,yy)*ss(.55,1.,k);f=f*(1-.80*q[...,None])
    yl=mix(H+70,yt+62,ez(k));ryl=ry*.92
    if kind=='water':
        b=m*np.clip(yy-yl,0,1);f=water(f,b,cx,yl,1,t,yl-30,620.,.93,bright=2.1);f=f*(1-b[...,None]*(.34+.42*np.clip(u+.1,-.8,1))[...,None]);rp=ripples(cx,yl,R,ryl,t,.85);f=disk(f,cx,yl,R-1,ryl,rp,1.,.55)
    if kind=='air':
        b=m*np.clip(yy-yl,0,1);hz=m*np.exp(-np.clip(yl-yy,0,None)/170.)*np.clip(yl-yy,0,1)*.55*min(1,k*3);f=f+hz[...,None]*np.array([.62,.50,.38],F4)*.55
        fr=tex('ice',(xx-cx)/300.,(yy-yl)/300.,300.,1/300.,.5,.5);f=over(f,(fr-.8)*.95+np.array([.98,.95,.92],F4)*(.56+.34*np.exp(-np.clip(yy-yl,0,None)/330)+.20*np.clip(-u,-.7,1))[...,None],b)
        tp2=tex('ice',(xx-cx)/300.,(yy-yl)/75.,300.,1/300.,.3,.3);f=disk(f,cx,yl,R-1,ryl,(tp2-.8)*1.5+np.array([1.,.97,.93],F4)*(.84+.14*np.clip(-ue,-1,1))[...,None],1.,.25)
    return f*(light(cx+60,yt+250,900,760,.13,1.36) if a==1 else light(1040,yt+250,1350,780,.10,1.32))

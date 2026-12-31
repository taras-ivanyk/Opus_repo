"""The disaster, own drawing in the flat style of the floor plan at the end: section through the top of a very tall tower in the wind. The tower leans to one side and back, the long ropes in the shaft swing wider and wider
and beat against the wall, the cabin jerks and stops, its lamp turns red; the camera goes in: the little man of the last picture stands in it. sway.py [stills t t t]
All shapes are polygons in the coordinates of the upright tower; bend() leans them, so nothing is ever a blurred copy. The swing is drawn larger than it is in reality (said so in the description)."""
import sys,math;sys.path.insert(0,'.')
from vid import *
SS=2;W,H=1080,1920;T=4.05
WALL=(92,100,112);SLAB=(64,70,80);DARK=(31,35,43);SHAFT=(13,15,19);CREAM=(226,214,192);LIT=(250,236,204);STEEL=(190,198,208);YEL=(255,206,58);RED=(255,86,64);GRN=(140,230,130);ROPE=(222,228,236)
BLUE=(44,104,176);HAIR=(70,46,32);SKIN=(224,172,136);TROU=(52,58,70);SHOE=(26,28,34)
XL,XR=212,868;SL,SR=424,656;TOP=262;FLO=124;CX=540;CW,CHh=164,186          # outer walls, shaft, roof, height of a floor, cabin
YS=1012;ts=2.29                                         # the moment of "stops" (19.50 s in the film)
sm=lambda x:min(1,max(0,x))**2*(3-2*min(1,max(0,x)))
def lean(t):                                    # sideways way of the roof in pixels
    return 58*sm(t/.85)-96*sm((t-.85)/.85)+66*sm((t-1.72)/.8)-28*sm((t-2.6)/1.2)
def amp(t):return 14+150*sm((t-.05)/1.25)*(1-.72*sm((t-2.25)/1.5))
def cabin(t):                                   # height of the cabin's middle
    y=YS;v=72                                # rides up, then the jerk
    if t<ts:return y+v*(ts-t)
    q=t-ts;return y-15*math.exp(-q*5.5)*math.sin(q*34)
class S:
    def __init__(s,t):
        s.t=t;s.D=lean(t);s.im=np.zeros((H*SS,W*SS,3),'u1');q=ease((t-2.42)/.82);s.z=math.exp(math.log(1+.03*t/2.4)*(1-q)+math.log(3.35+.10*max(0,t-3.1))*q)
        fy=YS;s.fx=540*(1-q)+(CX+s.bend(YS))*q;s.fy=960*(1-q)+fy*q;s.sx=540;s.sy=960*(1-q)+800*q
        j=5*math.exp(-(t-ts)*7)*math.sin((t-ts)*60) if t>ts else 0;s.sy+=j
    def bend(s,y):return s.D*max(0,(2150-y)/(2150-TOP))**1.7
    def P(s,x,y):return ((x+s.bend(y)-s.fx)*s.z+s.sx,(y-s.fy)*s.z+s.sy)
    def poly(s,pts,c,raw=False):
        a=np.array([p if raw else s.P(*p) for p in pts],'f8')*SS*16;cv2.fillPoly(s.im,[np.round(a).astype('i4')],c[::-1],cv2.LINE_AA,4)
    def rect(s,x0,y0,x1,y1,c):
        n=max(1,int((y1-y0)/60));L=[(x0,y0+(y1-y0)*i/n) for i in range(n+1)];R=[(x1,y1-(y1-y0)*i/n) for i in range(n+1)];s.poly(L+R,c)
    def rr(s,x0,y0,x1,y1,r,c):
        p=[]
        for cx,cy,a in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):p+=[(cx+r*math.cos(math.radians(a+k*15)),cy+r*math.sin(math.radians(a+k*15))) for k in range(7)]
        s.poly(p,c)
    def el(s,x,y,rx,ry,c):s.poly([(x+rx*math.cos(k*math.pi/18),y+ry*math.sin(k*math.pi/18)) for k in range(36)],c)
    def line(s,pts,w,c):
        a=np.array([s.P(*p) for p in pts],'f8')*SS*16;cv2.polylines(s.im,[np.round(a).astype('i4')],False,c[::-1],max(1,int(round(w*s.z*SS))),cv2.LINE_AA,4)
    def glow(s,x,y,r,c,k):
        X,Y=s.P(x,y);X*=SS;Y*=SS;R=int(r*s.z*SS);x0,y0,x1,y1=max(0,int(X)-R),max(0,int(Y)-R),min(W*SS,int(X)+R),min(H*SS,int(Y)+R)
        if x1<=x0 or y1<=y0:return
        yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4');g=np.exp(-((xx-X)**2+(yy-Y)**2)/(2*(R/2.6)**2))[...,None]*k;b=s.im[y0:y1,x0:x1].astype('f4');s.im[y0:y1,x0:x1]=np.clip(b+np.array(c[::-1],'f4')*g*(1-b/300),0,255).astype('u1')
def man(s,x,y,h,t,shade=1.):                     # from behind, facing the doors; h = his height, y = floor; the same shirt and hair as in the last picture
    k=h/100;c=lambda q:tuple(int(v*shade) for v in q);R=lambda a,b,d,e,r,q:s.rr(x+a*k,y-b*k,x+d*k,y-e*k,r*k,c(q))
    up=sm((t-3.10)/.28)*(1-sm((t-3.52)/.16))*1.0+sm((t-3.62)/.16);look=sm((t-2.75)/.35)*1.6
    R(-9.5,4,-1.2,0,1.6,SHOE);R(1.2,4,9.5,0,1.6,SHOE);R(-8.6,47,-.7,2.5,2.2,TROU);R(.7,47,8.6,2.5,2.2,TROU)
    s.poly([(x+p*k,y-o*k) for p,o in((-9.6,79),(-8.6,82.5),(-4,84.5),(4,84.5),(8.6,82.5),(9.6,79),(8.4,62),(8.2,45),(-8.2,45),(-8.4,62))],c(BLUE));R(-8.3,47.2,8.3,44.6,.6,(34,38,46))
    for sd,u in((-1,0),(1,up)):                  # arms: the right one goes to the button and presses it twice
        a=(x+sd*9.3*k,y-79.5*k);e0=(x+sd*13.0*k,y-62*k);h0=(x+sd*13.2*k,y-45*k);e1=(x+sd*17.5*k,y-66*k);h1=(x+sd*27.5*k,y-64*k);m=lambda p,q:(p[0]*(1-u)+q[0]*u,p[1]*(1-u)+q[1]*u);e=m(e0,e1);q=m(h0,h1)
        s.line([a,e],5.4*k,c((37,88,152)));s.line([e,q],4.7*k,c((37,88,152)));s.el(q[0],q[1],2.7*k,2.9*k,c(SKIN))
    R(-3,89,3,82,1.5,SKIN);s.el(x,y-(93.5+look*.2)*k,6.6*k,7.6*k,c(SKIN));s.el(x,y-(95.2-look)*k,7.2*k,7.4*k,c(HAIR))
def room(s,x0,x1,y,i,side):                      # one office: some are lit
    yb=y+FLO-7;r=np.random.default_rng(100+i*2+(side>0));lit=(i*7+(3 if side>0 else 0))%5 in(0,2);c=tuple(int(v*.80) for v in CREAM) if lit else DARK;s.rect(x0,y,x1,yb,c);w=x1-x0;f=(lambda q:q) if lit else (lambda q:tuple(int(v*.30+14) for v in q))
    k=int(r.integers(0,3));X=lambda q:x0+w*q
    if k==0:                                     # desk with a screen, a chair
        s.rect(X(.16),yb-34,X(.62),yb-29,f((158,112,72)));s.rect(X(.19),yb-29,X(.21),yb,f((120,84,54)));s.rect(X(.57),yb-29,X(.59),yb,f((120,84,54)));s.rr(X(.28),yb-62,X(.48),yb-40,2,f((48,56,70)));s.rect(X(.375),yb-40,X(.385),yb-34,f((48,56,70)));s.rr(X(.70),yb-52,X(.74),yb-18,3,f((60,72,92)));s.rr(X(.66),yb-24,X(.82),yb-18,3,f((60,72,92)));s.rect(X(.735),yb-18,X(.75),yb,f((60,72,92)))
    elif k==1:                                   # sofa and a plant
        s.rr(X(.14),yb-40,X(.60),yb-8,7,f((196,92,70)));s.rr(X(.12),yb-28,X(.62),yb-4,6,f((160,74,56)));s.rect(X(.80),yb-16,X(.88),yb,f((120,80,50)))
        for a in range(5):s.el(X(.84)+(a-2)*6,yb-30-(a%2)*11,8,10,f((62+a*4,124+a*5,62)))
    else:                                        # shelves
        for a in range(3):
            s.rect(X(.18),yb-26-a*26,X(.56),yb-23-a*26,f((158,112,72)))
            for b in range(6):s.rect(X(.20)+b*w*.055,yb-26-a*26-14-(b*5+a*3)%5,X(.20)+b*w*.055+w*.04,yb-26-a*26,f([(202,60,56),(48,86,140),(230,170,60),(60,120,90)][(a+b)%4]))
        s.el(X(.80),yb-60,7,7,f(HAIR));s.rr(X(.80)-9,yb-53,X(.80)+9,yb-26,4,f([(202,60,56),(60,120,90)][i%2]));s.rr(X(.80)-7,yb-28,X(.80)+7,yb,2,f(TROU))
RN=np.random.default_rng(5);STR=[(RN.uniform(0,1),RN.uniform(150,1900),RN.uniform(240,560),RN.uniform(1500,2700),RN.uniform(.16,.40),RN.integers(2,5)) for _ in range(38)]
CLD=[(RN.uniform(0,1500),y,RN.uniform(300,560),RN.uniform(46,84),RN.uniform(210,420)) for y in(430,770,1190,1530,1690,1830)]
def frame(t):
    s=S(t);gr=np.linspace(0,1,H*SS)[:,None];s.im[:]=((np.array([30,23,18])*(1-gr)+np.array([64,52,43])*gr)[:,None]).astype('u1');wind=1-sm((t-2.35)/.6)
    far=(1-.0)*1.0
    for x,y,w,h,v in CLD:                        # flat dark clouds race past behind the tower
        X=(x+v*1.7*t)%1900-450
        for a,b,c,d in((0,0,1,1),(.16,-.55,.62,.7),(.45,-.32,.9,.8)):
            q=[];x0,y0,x1,y1=X+a*w,y+b*h,X+c*w,y+d*h;r=min((y1-y0)/2,(x1-x0)/2)
            for cx,cy,g in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):q+=[(cx+r*math.cos(math.radians(g+k*15)),cy+r*math.sin(math.radians(g+k*15))) for k in range(7)]
            z=1+(s.z-1)*.35;s.poly([((p-540)*z+540,(o-960)*z+960) for p,o in q],(52,60,74),True)
    # roof, machine room with the wheel
    s.rect(SL-34,TOP-86,SR+34,TOP,WALL);s.rect(SL-24,TOP-76,SR+24,TOP,SHAFT);s.rect(XL-16,TOP-12,XR+16,TOP+8,WALL)
    s.rect(XL+66,TOP-176,XL+74,TOP-10,WALL);s.el(XL+70,TOP-178,6,6,RED if math.sin(t*5)>-.2 else (120,50,44))
    n=int((2010-TOP)/FLO)+1
    for i in range(n):
        y=TOP+8+i*FLO;room(s,XL,SL-8,y,i,-1);room(s,SR+8,XR,y,i,1);s.rect(XL,y+FLO-7,SL,y+FLO,SLAB);s.rect(SR,y+FLO-7,XR,y+FLO,SLAB)
    s.rect(XL-10,TOP,XL,2060,WALL);s.rect(XR,TOP,XR+10,2060,WALL);s.rect(SL,TOP-2,SR,2060,SHAFT);s.rect(SL-10,TOP,SL,2060,WALL);s.rect(SR,TOP,SR+10,2060,WALL)
    for i in range(n):                           # doors of the floors, seen in the shaft
        y=TOP+8+i*FLO;s.rect(SL,y+30,SL+5,y+FLO-7,(120,128,140));s.rect(SR-5,y+30,SR,y+FLO-7,(120,128,140))
    s.rect(SL+16,TOP,SL+21,2060,(40,46,56));s.rect(SR-21,TOP,SR-16,2060,(40,46,56))
    s.el(CX,TOP-34,36,36,STEEL);s.el(CX,TOP-34,27,27,(84,92,104));s.el(CX,TOP-34,7,7,STEEL);a=-t*5 if t<ts else -ts*5
    for k in range(3):s.line([(CX+9*math.cos(a+k*2.094),TOP-34+9*math.sin(a+k*2.094)),(CX+25*math.cos(a+k*2.094),TOP-34+25*math.sin(a+k*2.094))],4,STEEL)
    # ropes: one belly between wheel and cabin, pressed flat where they meet the wall
    yc=cabin(t);y0,y1=TOP-20,yc-CHh/2-20;lim=(SR-SL)/2-9;A=amp(t);w=2*math.pi/.74;hits=[]
    for k,o in enumerate((-13,0,13)):
        L=[]
        for i in range(61):
            u=i/60;x=o+A*(math.sin(math.pi*u)**.9*math.sin(w*t-.9-.10*k)+.16*math.sin(2*math.pi*u)*math.sin(w*1.9*t+k*.4));L.append((CX+max(-lim+(o+13)*.30,min(lim-(13-o)*.30,x)),y0+(y1-y0)*u))
        s.line(L,6.6,(18,20,25));s.line(L,4.4,ROPE)
    B=math.sin(w*t-.9)*A
    # sparks of dust each time the ropes meet the wall
    for m in range(1,12):
        th=(m*math.pi-math.pi/2+.9)/w                # moments of the largest swing
        for_a=amp(th)
        if for_a<lim or th>3.0:continue
        dt=t-(th-math.acos(min(1,lim/for_a))/w)
        if 0<=dt<.40:
            sd=1 if m%2 else -1;x=CX+sd*(lim+5);ym=(y0+y1)/2;g=1-dt/.40
            s.glow(x,ym,120,YEL,.95*g**2)
            for q in range(9):
                an=math.pi/2+sd*0+(q-4)*.36;r0=16+190*dt*(1+.3*(q%3));r1=r0+34*g;ux=-sd*abs(math.cos(an-math.pi/2));uy=math.sin((q-4)*.36);s.line([(x+ux*r0,ym+uy*r0*1.5),(x+ux*r1,ym+uy*r1*1.5)],5.4*g+.8,YEL)
    # cabin: the same tile as in the floor plan, seen from the side
    st=t>=ts;q=sm((t-ts)/.05);fl=(1 if (int((t-ts)*24)%5 in(1,2) and t<ts+.5) else 0) if st else 0;lamp=RED if st else GRN
    li=1-.50*q-(.25*fl);x0,x1,yt,yb=CX-CW/2,CX+CW/2,yc-CHh/2,yc+CHh/2;inn=tuple(int(LIT[c]*(li if c==0 else li*(1-.17*q) if c==1 else li*(1-.25*q))) for c in range(3))
    s.rect(CX-26,yt-20,CX+26,yt+2,WALL);s.rect(x0-7,yt-6,x1+7,yb+7,WALL);s.rect(x0,yt+2,x1,yb-1,(48,54,64));s.rect(x0+5,yt+30,x1-5,yb-6,inn)
    dk=lambda c:tuple(int(v*(li*.92+.05)) for v in c);dx=43;s.rect(CX-dx-5,yt+44,CX+dx+5,yb-6,dk((120,128,140)));s.rect(CX-dx,yt+49,CX-1.2,yb-6,dk(STEEL));s.rect(CX+1.2,yt+49,CX+dx,yb-6,dk(STEEL))      # closed doors in front of him
    tc=YEL if not st else (96,84,52)
    s.poly([(CX-14,yt+9),(CX-5,yt+24),(CX-23,yt+24)],tc);s.poly([(CX+14,yt+24),(CX+23,yt+9),(CX+5,yt+9)],(96,84,52))
    s.rr(CX+dx+11,yc-6,CX+dx+21,yc+26,2,dk((92,100,112)));s.el(CX+dx+16,yc+19,2.9,2.9,RED if st else dk(STEEL))
    if t>3.36 and t<3.52 or t>3.76:s.glow(CX+dx+16,yc+19,16,RED,.8)
    man(s,CX-2,yb-6,116,t,.98*li+.10)
    s.el(CX+52,yt-15,9.5,9.5,WALL);s.el(CX+52,yt-15,7,7,lamp);p=.75+.25*math.sin((t-ts)*7) if st else .55;s.glow(CX+52,yt-15,62 if st else 34,lamp,p)
    if st:s.glow(CX,yt+18,130,RED,.17*q*p)
    im=cv2.resize(s.im,(W,H),interpolation=cv2.INTER_AREA).astype('f4');ov=np.zeros((H,W),'f4')
    for ph,y,L,v,al,wd in STR:                   # the wind itself: thin streaks from left to right, in front of everything
        X=(ph*2600+v*t)%2600-760;yy=y+9*math.sin(X/210+ph*9);cv2.line(ov,(int(X*16),int(yy*16)),(int((X+L)*16),int((yy+4)*16)),float(al),int(wd),cv2.LINE_AA,4)
    ov=cv2.GaussianBlur(ov,(0,0),sigmaX=14,sigmaY=.7)[...,None]*wind;return im*(1-ov)+np.array([236,230,222],'f4')*ov
if __name__=='__main__':
    if len(sys.argv)>1:
        o=[cv2.resize(np.clip(frame(float(x)),0,255).astype('u1'),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[1:]];o+=[np.zeros_like(o[0])]*(-len(o)%5);cv2.imwrite('t_sway.jpg',np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)]),[1,90]);sys.exit()
    v=Out('sway.mp4')
    for n in range(round(T*24)+3):v.add(frame(n/24))
    v.end()

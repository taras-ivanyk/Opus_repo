"""Shots 2, 3 and 5. World in metres on a real photo of Dubai (Pexels 17865557): the Burj Khalifa (828 m = tip to foot in the photo), behind the houses a drawn tower of 5,000 m, true to scale.
The light is that of shot 1: clear blue sky, sun from the left, the city stands in fog. The evening sky of the photo is taken out and its houses are put into daylight; the fog is a real sea of clouds (Pexels 97464), the thin clouds are real ones too (9011099).
rise.mp4: the camera rises along the tower, the line lands on 5 km, then everything in one view. nine.mp4: the line climbs on to 9 km.
rise.py [stills t t t]"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
K=.6975                                        # canvas pixels per metre (half the photo's own size: 1,155 px = 828 m)
LX,RX,UP,DN=600,1000,int(12.2*697.5),2300      # what is added left, right, above the ground, below the ground
ph=cv2.resize(cv2.imread('src/p17865557c.jpg'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).astype('f4');h,w=ph.shape[:2];G=1071   # row of the ground in the photo
W=w+LX+RX;AX=LX+1500;BX=LX+1289;RG=UP          # width of the canvas, axis of the drawn tower, axis of the Burj Khalifa, row of the ground
mix=lambda a,b,k:a*(1-k)+b*k
smooth=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
LUM=np.array([.114,.587,.299],'f4');rng=np.random.default_rng(8)
wide=lambda a:np.concatenate([a[:,:LX][:,::-1],a,a[:,-RX:][:,::-1]],1)
def cloudy(n,H,B,asp=2.2):                      # soft random field, mean 0, spread 1
    q=cv2.resize(rng.normal(0,1,(n,max(4,int(n*B/H/asp)))).astype('f4'),(B,H),interpolation=cv2.INTER_CUBIC);return (q-q.mean())/q.std()
def city():                                     # houses of the photo without its evening sky: colour in daylight and coverage
    q=cv2.resize(ph[:G],(w//8,G//8),interpolation=cv2.INTER_AREA);n,b=q.shape[:2];y,x=np.mgrid[0:n,0:b].astype('f4');x=x/b*2-1;y=y/n*2-1
    B=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1);L=q@LUM;ok=(L>np.percentile(L,72,axis=1)[:,None]-3)
    for _ in range(12):
        c=np.linalg.lstsq(B[ok],q[ok],rcond=None)[0];r=L-(B@c)@LUM;ok=(r>-5)&(r<14)
    y,x=np.mgrid[0:h,0:w].astype('f4');x=x/w*2-1;y=np.minimum(y,G)/G*2-1;sky=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1)@c.astype('f4')
    d=(sky-ph)@LUM;d[:770]*=(abs(np.arange(w)-1289)<75)                              # above row 770 stands only the Burj Khalifa
    a=smooth((d-9)/16)*(np.arange(h)[:,None]>470)
    s=cv2.blur((d>15).astype('f4'),(3,16),anchor=(1,0),borderType=cv2.BORDER_REPLICATE)>.86;top=np.where(s.any(0),s.argmax(0),h);a=np.maximum(a,(np.arange(h)[:,None]>=top[None]+2).astype('f4'));a[G-14:]=1       # below the first solid row of a column everything is house
    t=.70;J=np.clip((ph-sky*(1-t))/t,0,255);l=J@LUM;v=smooth((l-42)/(178-42));tint=(J-l[...,None])*.22                                                       # evening haze off, then shade blue, light warm
    b=mix(np.array([112,82,58],'f4'),np.array([214,226,236],'f4'),v[...,None])+tint
    b+=(b-cv2.GaussianBlur(b,(0,0),1.6))*.7
    x=np.arange(w,dtype='f4')-1289;e=(np.exp(-(x/40)**4)[None]*(np.arange(h)[:,None]<985))[...,None];b=mix(b,(b+46)*(1.17-.60*smooth(x/34+.5))[None,:,None],e)           # the Burj Khalifa in the same sun: silver, left side lit
    f=(.16+.34*np.clip((np.arange(h)-(G-420))/420,0,1)**1.4)[:,None,None]*(1-.55*e);return np.clip(mix(b,np.array([208,184,164],'f4'),f),0,255),a
KM=[0,.35,.9,1.7,2.8,4.2,6,8.5,12.5];SK=np.array([[212,190,172],[206,172,144],[194,144,96],[186,124,48],[178,106,10],[160,92,0],[134,74,0],[106,56,4],[78,40,8]],'f4')          # BGR of the sky by height in km, taken from shot 1
def sky(alt):return np.stack([np.interp(alt,KM,SK[:,c]) for c in range(3)],-1).astype('f4')
def tower(S):                                   # tubes of different height like the Burj Khalifa itself: each round, lit from the left; floors, fins, dark technical floors
    Q=2;k=K*Q;M=190;H=int(5000*k)//2*2;B=int(2*M*k)//4*4;X=((np.arange(B)+.5)/k-B/k/2).astype('f4');alt=((H-np.arange(H)-.5)/k).astype('f4')
    st=[(900,165),(1750,150),(2550,133),(3250,115),(3850,96),(4300,76),(4620,55),(4760,30)];T=[];lo=0
    for z,v in st:
        r=.34*v;n=z-lo;T+=[(-(v-r),0,r,z),(v-r,0,r,z),(-.31*v,.52*v,.31*v,lo+.62*n),(.33*v,.46*v,.30*v,lo+.86*n),(0,.62*v,.24*v,lo+.34*n),(0,.1*v,.5*v,z)];lo=z
    c=np.zeros((H,B,3),'f4');a=np.zeros((H,B),'f4');cut=[0]+sorted({t[3] for t in T});hi_=np.array([249,250,248],'f4');lo_=np.array([116,80,50],'f4')
    for z0,z1 in zip(cut[:-1],cut[1:]):
        D=np.full(B,-1e9,'f4');nx=np.zeros(B,'f4');arc=np.zeros(B,'f4');tp=np.zeros(B,'f4')
        for cx,cz,r,z in T:
            if z<z1:continue
            u=(X-cx)/r;q=cz+r*np.sqrt(np.clip(1-u*u,0,1));f=(abs(u)<1)&(q>D);D[f]=q[f];nx[f]=u[f];arc[f]=(r*np.arcsin(np.clip(u,-1,1)))[f];tp[f]=z
        on=D>-1e8;v=max(1,abs(X[on]).max());nz=np.sqrt(np.clip(1-nx*nx,0,1));d=1.16*np.clip(-.60*nx+.80*nz,0,1)**1.25*(1-.68*smooth((X/v+.28)/.85))                # the right side lies in shade
        d=d*(.90+.10*np.cos(2*np.pi*arc/6.6));sp=np.clip(-.36*nx+.93*nz,0,1)**60*(X<.35*v)
        i=(alt>z0)&(alt<=z1);al=alt[i];n=len(al)
        if not n:continue
        fl=(al/4.2)%1;tex=np.where(fl<.60,.80,1.10)[:,None]*(1+.035*rng.normal(0,1,(n//6+1,B//5+1)).repeat(6,0)[:n].repeat(5,1)[:,:B]);m5=al%500;m2=(al+250)%500
        tex=tex*np.where(m5<24,.55,np.where(m5<32,1.16,1))[:,None]*np.where(m2<11,.72,1)[:,None]
        e=tp[None]-al[:,None];tex=tex*np.where(e<7,1.22,np.where(e<13,.70,1))
        s=np.clip(d[None]*tex*(1+.0*al[:,None]),0,1)[...,None];p=mix(lo_,hi_,s)*np.clip(.70+.30*tex,0,1.1)[...,None]+(sp[None]*tex*46)[...,None]
        c[i]=p;a[i]=on[None]
    i=alt>4760;hw=(12*(1-(alt[i]-4760)/250)+1.0)[:,None];u=X[None]/hw;s=np.clip(.62-.55*u,0,1)[...,None];c[i]=mix(lo_,hi_,s);a[i]=(abs(u)<1)
    gl=(rng.random((H//6+1,B//5+1))>.9965).repeat(6,0)[:H].repeat(5,1)[:,:B]&(alt%4.2<2.6)[:,None]&(alt<4600)[:,None];c=np.where(gl[...,None],np.array([226,246,255],'f4'),c)                   # a few windows flash in the sun
    c=cv2.resize(c*a[...,None],(B//2,H//2),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(B//2,H//2),interpolation=cv2.INTER_AREA)[...,None];y=RG-H//2;x=AX-B//4;bg=S[y:RG,x:x+B//2]
    hz=(.10+.42*np.exp(-(H//2-np.arange(H//2))/K/420))[:,None,None];S[y:RG,x:x+B//2]=bg*(1-a)+c*(1-hz)+bg*hz*a
def world():
    alt=(RG-np.arange(UP+DN))/K/1000;S=np.repeat(sky(alt)[:,None],W,1);S+=rng.normal(0,.9,(UP+DN,W,1)).astype('f4');tower(S)
    b,a=city();b,a=wide(b),wide(a)[...,None];y=RG-G;S[y:y+h]=S[y:y+h]*(1-a)+b*a
    cl=cv2.imread('src/p97464.jpg').astype('f4');cl=cl[int(.18*len(cl)):int(.72*len(cl)),:int(.56*cl.shape[1])];top=340;n=DN+top;t=cv2.resize(cl,(W,n),interpolation=cv2.INTER_CUBIC);r=np.arange(n)[:,None,None]
    l=t@LUM;t=mix(np.array([184,152,124],'f4'),np.array([250,246,242],'f4'),smooth((l-22)/180)[...,None]);v=(.16+.50*np.exp(-r/380.));t=mix(t,np.array([226,212,200],'f4'),v)*(1-.20*smooth((r-900)/1300))   # fog: the light and shade of the clouds, calm at the feet of the houses
    ed=top-46+30*cloudy(3,n,W,1.0)[0]+(24*cloudy(11,n,W,1.5))+(11*cloudy(34,n,W,1.8));f=smooth((np.arange(n)[:,None]-ed)/124+.5)*.985
    g=.50*smooth((np.arange(n)[:,None]-(ed-62+20*cloudy(14,n,W,2.6)))/120+.5);f=((1-(1-f)*(1-g))*smooth(np.arange(n)[:,None]/110))[...,None]                                          # a thin veil higher up, so that the towers fade into the fog as in shot 1
    S[RG-top:]=S[RG-top:]*(1-f)+t*f
    return S
S0=world()
sk=cv2.imread('src/sky.png').astype('f4');sl=sk.mean(2);sl=(sl-60)/150
def bank(y0,y1,rows,al,seed):                   # a flat layer of real clouds: alpha and light
    t=cv2.resize(sl[y0:y1],(W+900,rows),interpolation=cv2.INTER_CUBIC);t=np.roll(t,seed,1);e=np.sin(np.pi*np.linspace(0,1,rows))[:,None]**.8;a=np.clip((t-.20)*1.9,0,1)*e*al;return cv2.GaussianBlur(a,(0,0),4),t
CL=[(1500,)+bank(350,1500,560,.92,0),(3300,)+bank(900,1800,300,.60,700)]
clo=np.zeros((len(S0),W+900),'f4');cll=np.zeros_like(clo)
for a0,a,t in CL:
    y=RG-int(a0*K)-len(a)//2;clo[y:y+len(a)]=np.maximum(clo[y:y+len(a)],a);cll[y:y+len(a)]=t
S0=np.clip(S0,0,255).astype('u1');clo=(np.clip(clo,0,1)*255).astype('u1');cll=(np.clip(cll*.5+.25,0,1)*255).astype('u1')
def pyr(a):
    L=[a]
    for _ in range(2):L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
PS,PA,PL=pyr(S0),pyr(clo),pyr(cll)
def look(P,s,xa,yf,dx=0):                       # screen: s px per metre, axis of the tower at x = xa, ground at y = yf
    z=s/K;l=0 if z>.6 else 1 if z>.3 else 2;f=2**l;k=z*f;o=(f-1)/(2*f)
    A=np.float32([[k,0,xa-((AX+dx)/f-o)*k],[0,k,yf-(RG/f-o)*k]]);return cv2.warpAffine(P[l],A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('f4')
YEL=(64,214,255);Y3=(255,214,64);WH=(255,255,255)
def txt(im,s,x,y,size,col,al=1,sc=1,w=800):C.paste(im,C.text_layer(((s,col),),size,w,900),x,y,sc,al)
def pt(x,y):return int(round(x*16)),int(round(y*16))
def ruler(im,L):                                # all black edges first, then all yellow: line, ticks and pointer are one clean shape
    o=np.clip(im,0,255).astype('u1')
    for a,b,th in L:cv2.line(o,pt(*a),pt(*b),(0,0,0),int(th*1.7)+2,cv2.LINE_AA,4)
    for a,b,th in L:cv2.line(o,pt(*a),pt(*b),YEL,max(2,int(round(th))),cv2.LINE_AA,4)
    im[:]=o
def frame(s,xa,yf,top,t,num=1.,blur=0,bar=0):    # bar 0..1: the top tick grows to the left until it touches the tip of the tower
    im=look(PS,s,xa,yf)
    a=look(PA,s,xa,yf,450-t*26)[...,None]/255;l=look(PL,s,xa,yf,450-t*26)[...,None]/255
    c=np.array([206,176,152],'f4')*(1-l)+np.array([255,250,246],'f4')*l;im=im*(1-a)+c*a
    if blur>2:im=cv2.blur(im,(1,int(blur)|1))
    xl=xa+320*s;th=6+9.5*s;yt=yf-top*s;e=70*s;R=[]
    if top>5:
        R.append(((xl,min(yf,2100)),(xl,max(yt,-60)),th))
        for k in range(0,int(top/1000+.001)+1):
            y=yf-k*1000*s
            if -60<y<1990:
                R.append(((mix(xl-e,xa+4,bar) if k==int(top/1000+.001) else xl-e,y),(xl+e,y),th*.85))
                if num>0 and 1<=k<5 and y<1230:txt(im,f'{k} km',xl+e+92,y,78,WH,num)
        ruler(im,R)
    return im,xl,yt
T1=.7533;N=77                                   # the film enters at 1.333 s, the line lands at 2.087 s, on "five kilometres"
def path(t):                                     # -> px per metre, x of the axis, y of the ground, top of the line in metres
    if t<=T1:
        u=t/T1;p=(u**3-2*u*u+u)*.75+(3*u*u-2*u**3)+(u**3-u*u)*.05;s=mix(.635,.60,p);yf=mix(1560,700+5000*.60,p);xa=mix(535,455,p);lead=mix(1130,700,min(1,u*1.05)**.9);return s,xa,yf,min(5000,max(0,(yf-lead)/s))
    v=t-T1;tip=700+20*v;s=.60*(1-.012*v);q=ease((v-.58)/.95);s=np.exp(mix(np.log(s),np.log(.205*(1+.018*max(0,v-1.1))),q));tip=mix(tip,236,q);return s,mix(455,488,q),tip+5000*s,5000
def rise(t):
    s,xa,yf,top=path(t);s2,x2,y2,_=path(t+1/24);g=min(1,max(0,(t-T1+.05)/.16));im,xl,yt=frame(s,xa,yf,top,t,1-ease((t-T1-.55)/.25),abs((y2-960)-(yf-960))*.34 if t<T1-.05 else 0,smooth(g))
    if t>=T1-.03:
        v=t-T1;q=ease((v-.58)/.95);txt(im,'5 km',mix(xl+10,xl+192,min(1,q*1.5)),mix(yt-165,yt+4,q),mix(290,150,q),Y3,g,.8+.2*C.back(g))
    al=ease((t-T1-1.42)/.2)
    if al>0:
        bx=xa-(AX-BX)/K*s;by=yf-828*s;txt(im,'TALLEST TODAY',bx-222,by-54,58,WH,al,1,600);txt(im,'828 m',bx-222,by+18,112,WH,al);o=np.clip(im,0,255).astype('u1')
        for col,th in(((0,0,0),11),((255,255,255),6)):cv2.line(o,pt(bx-82,by+6),pt(bx-18,by+4),col,th,cv2.LINE_AA,4)
        im=im*(1-al)+o*al
    return im
def nine(t):
    u=min(1,max(0,(t-.04)/.47));p=1-(1-u)**2.2;s=mix(.33,.1625,p);five=mix(760,1212,p)+10*max(0,t-.5);yf=five+5000*s;top=5000+4000*p;xa=mix(455,440,p)
    im,xl,yt=frame(s,xa,yf,top,t+4,0.,abs(4000*(p-(1-(1-min(1,u+1/24/.47))**2.2)))*s*.35 if u<1 else 0)
    y5=yf-5000*s;txt(im,'5 km',xl+126,y5,84,WH);
    if t>=.05:txt(im,'NEW CONCRETE: MAYBE',540,244+10*max(0,t-.5),78,WH,min(1,(t-.02)/.12),1,600)                  # first the "maybe", where the line will end
    if t>=.50:
        g=min(1,(t-.46)/.16);sc=.8+.2*C.back(g);txt(im,'9 km',540,yt-170,290,Y3,g,sc)                                 # the number on its word
    return im
if __name__=='__main__':
    if len(sys.argv)>1:
        for x in sys.argv[1:]:cv2.imwrite(f't_rise_{x}.png',np.clip(nine(float(x[1:])) if x[0]=='n' else rise(float(x)),0,255).astype('u1'))
        sys.exit()
    v=Out('rise.mp4')
    for n in range(N+2):v.add(rise(n/24))
    v.end();v=Out('nine.mp4')
    for n in range(30):v.add(nine(n/24))
    v.end()

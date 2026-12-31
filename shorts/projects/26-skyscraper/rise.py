"""Opening. World in metres on a real photo of Dubai (Pexels 17865557): the Burj Khalifa (828 m = tip to foot in the photo), beside it a drawn tower of 5,000 m, true to scale, in the haze of the photo;
the sky above is the photo's own sky continued, the clouds are real ones (Pexels 9011099), the fog below too (6868159). rise.mp4: the camera rises along the tower, the line lands on 5 km, then everything in one view. nine.mp4: the line climbs on to 9 km.
rise.py [stills t t t]"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
K=.6975                                        # canvas pixels per metre (half the photo's own size: 1,155 px = 828 m)
LX,RX,UP,DN=600,1000,int(12.2*697.5),2300      # what is added left, right, above the ground, below the photo
ph=cv2.resize(cv2.imread('src/p17865557c.jpg'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).astype('f4');h,w=ph.shape[:2];G=1071   # row of the ground in the photo
ph=np.concatenate([ph[:,:LX][:,::-1],ph,ph[:,-RX:][:,::-1]],1);W=ph.shape[1]
AX=LX+1500;BX=LX+1289                          # axis of the drawn tower, axis of the Burj Khalifa
mix=lambda a,b,k:a*(1-k)+b*k
HAZE,THIN=.94,400                              # brightness of the haze, how far it reaches
def world():
    ab=UP-G;alt=(UP-np.arange(ab))/K/1000      # km of every added row
    km=[1.5,2.6,4.0,5.5,8,12.5];col=np.array([[0,0,0],[196,172,160],[172,142,128],[150,116,100],[116,84,70],[78,54,44]],'f4')          # BGR, dusk: lighter below, deeper above
    top=cv2.GaussianBlur(ph[:60].mean(0)[None],(0,0),160)[0];g=np.stack([np.interp(alt,km[1:],col[1:,c]) for c in range(3)],1)[:,None]
    k=np.clip((alt-1.5)/1.5,0,1)[:,None,None];k=k*k*(3-2*k);sky=top[None]*(1-k)+g*k
    d=ph[:430]-cv2.GaussianBlur(ph[:430],(0,0),120);d=cv2.GaussianBlur(d,(0,0),2.2);n=0;y=ab;f=1.0                       # the photo's own soft clouds go on above it, each time stretched and weaker
    while y>0:
        H=int(430*(1.6+.7*n));q=cv2.resize(d[::-1] if n%2==0 else d,(W,H),interpolation=cv2.INTER_CUBIC);q=q[:,::-1] if n%3==1 else q;a=max(0,y-H);e=np.clip(np.minimum(np.arange(H),np.arange(H)[::-1])/160,0,1)[:,None,None] if n else 1.;q=q*e*f;sky[a:y]+=q[H-(y-a):];y=a;n+=1;f=[1,.9,.75,.6,.5,.4,.4,.4,.4][min(n,8)]
    s=np.concatenate([sky,ph],0);j=ab;r=cv2.GaussianBlur(s[j-90:j+90],(0,0),18);e=np.clip(1-abs(np.arange(-90,90))/80,0,1)[:,None,None];s[j-90:j+90]=s[j-90:j+90]*(1-e)+r*e
    return s
S0=world();RG=UP                                # row of the ground in the canvas
S0*=np.array([.93,.90,.90],'f4')                # a little later in the evening
c0=RG-640;q=S0[c0:RG+417];m=cv2.GaussianBlur(q,(0,0),60);S0[c0:RG+417]=q+(q-m)*(.55*np.clip(np.arange(len(q))/300,0,1))[:,None,None]            # the far city a little clearer
def halfw(a):                                   # half width of the tower in metres at height a
    st=[(0,165),(900,150),(1750,133),(2550,115),(3250,96),(3850,76),(4300,55),(4620,30),(4760,12)];r=0
    for z,v in st:
        if a>=z:r=v
    if a>4760:r=max(1.2,12*(1-(a-4760)/240))
    return r if a<=5000 else 0
def tower(S):
    r=np.random.default_rng(8);y0=RG-int(5000*K);H=RG-y0;hw=np.array([halfw((H-i)/K) for i in range(H)],'f4')*K;hw=np.maximum(hw,.6);X=np.arange(-140,141,dtype='f4');u=X[None]/hw[:,None]
    a=np.clip(hw[:,None]-abs(X[None])+.5,0,1)
    lum=1.0-.22*np.clip(u,-1,1);lum=lum*(1+.10*((abs(u)>.30)&(abs(u)<.36)));alt=(H-np.arange(H))/K;fl=(np.arange(H)%3==0);lum=lum*np.where(fl,.93,1.0)[:,None]
    band=(alt%500<26)[:,None];lum=np.where(band,lum*.70,lum)
    c=lum[...,None]*np.array([84,60,52],'f4')
    win=(r.random((H,281))>.985)&(np.arange(H)%3==1)[:,None]&(abs(u)<.9)&~band&(alt<4600)[:,None];c=np.where(win[...,None],np.array([96,150,196],'f4')*(.75+.4*r.random((H,281,1))),c).astype('f4')
    bg=S[y0:RG,AX-140:AX+141];hz=(.10+.52*np.exp(-alt/1500))[:,None,None];c=c*(1-hz)+cv2.GaussianBlur(bg,(0,0),30)*hz
    L=cv2.GaussianBlur(bg@np.array([.114,.587,.299],'f4'),(0,0),.8);front=np.clip((150-L)/12,0,1)*(alt<620)[:,None]          # houses of the photo that stand in front of its foot
    a=(a*(1-front))[...,None];S[y0:RG,AX-140:AX+141]=bg*(1-a)+c*a
tower(S0)
fr=frames('burjsky.mp4')[4].astype('f4')[1338+92:1920];fr=cv2.resize(fr,(W,2080),interpolation=cv2.INTER_CUBIC);fr=np.concatenate([fr,fr[::-1][:DN+170-2080]],0)                       # nearer houses from the clip of the same quarter (Pexels 20242130), in the light of the photo
g=fr@np.array([.114,.587,.299],'f4');g=(g-g.mean())/g.std();k=np.linspace(0,1,DN+170)[:,None,None]
near=(np.array([122,95,88],'f4')+g[...,None]*np.array([40,35,34],'f4'))*(1-.70*k**.8)                          # only light and shade of the clip, in the lilac of the evening: its own brown stays out
S0=np.concatenate([S0,np.zeros((DN,W,3),'f4')],0);b=len(S0)-DN-170;k=np.clip(np.arange(DN+170)/165,0,1)[:,None,None];k=k*k*(3-2*k);S0[b:]=S0[b:]*(1-k)+near*k
q=np.r_[S0[RG-420:RG-300,LX:AX-160].reshape(-1,3),S0[RG-420:RG-300,AX+160:W-RX].reshape(-1,3)].mean(0)*HAZE*np.array([1.01,.975,.965]);r=np.arange(len(S0)-RG,dtype='f4')          # evening haze in the colour of the sky above the skyline lies over the seam of the two pictures and thins out towards the viewer
A=np.clip((r+20)/250,0,1);A=A*A*(3-2*A)*np.where(r>430,np.exp(-np.clip(r-430,0,None)/THIN),1)*.97
n=cv2.imread('src/sky.png').astype('f4').mean(2)[900:1800];n=cv2.GaussianBlur(cv2.resize(n,(W,len(r)),interpolation=cv2.INTER_CUBIC),(0,0),14);n=(n-n.mean())/n.std();A=np.clip(A[:,None]*(1+.20*n*np.clip((r-430)/300,0,1)[:,None]),0,.97)[...,None]
S0[RG:]=S0[RG:]*(1-A)+(q+5*n[...,None])*A
sk=cv2.imread('src/sky.png').astype('f4');sl=sk.mean(2);sl=(sl-60)/150
def bank(y0,y1,rows,al,seed):                   # a flat layer of real clouds: alpha and light
    t=cv2.resize(sl[y0:y1],(W+900,rows),interpolation=cv2.INTER_CUBIC);t=np.roll(t,seed,1);e=np.sin(np.pi*np.linspace(0,1,rows))[:,None]**.8;a=np.clip((t-.20)*1.9,0,1)*e*al;return cv2.GaussianBlur(a,(0,0),4),t
CL=[(1500,)+bank(350,1500,620,1.0,0),(3300,)+bank(900,1800,300,.62,700)]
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
def seg(im,a,b,th,al=1):
    o=im if al>=1 else im.copy()
    cv2.line(o,pt(*a),pt(*b),(0,0,0),int(th*1.7)+2,cv2.LINE_AA,4);cv2.line(o,pt(*a),pt(*b),YEL,max(2,int(round(th))),cv2.LINE_AA,4)
    if al<1:im[:]=im*(1-al)+o*al
def frame(s,xa,yf,top,t,num=1.,blur=0,lamps=True):
    im=look(PS,s,xa,yf)
    if lamps:
        for i,a in enumerate((900,1750,2550,3250,3850,4300,4995)):                       # red lights for aircraft, breathing slowly
            y=yf-a*s
            if -40<y<1960:
                p=.55+.45*np.sin(t*3.2+i*.9)
                for q in((-1,1) if a<4900 else (0,)):
                    x=xa+q*(halfw(a-5))*s;R=int(26*(.5+s));g=np.zeros((2*R+1,2*R+1),'f4');yy,xx=np.mgrid[-R:R+1,-R:R+1];g=np.exp(-(xx**2+yy**2)/(2*(R/3.2)**2))*p;x0,y0=int(x)-R,int(y)-R
                    if x0<0 or y0<0 or x0+2*R+1>1080 or y0+2*R+1>1920:continue
                    b=im[y0:y0+2*R+1,x0:x0+2*R+1];b+=(np.array([70,70,255],'f4')-b)*(g*.85)[...,None]
    a=look(PA,s,xa,yf,450-t*26)[...,None]/255;l=look(PL,s,xa,yf,450-t*26)[...,None]/255;alt=np.clip((yf-np.arange(1920))/s/1000,0,12)[:,None,None]
    c=(np.array([150,128,122],'f4')*(1-l)+np.array([232,216,214],'f4')*l)*(1-.035*alt);im=im*(1-a)+c*a
    xl=xa+320*s;th=6+9.5*s;yt=yf-top*s;e=70*s
    if top>5:
        seg(im,(xl,min(yf,2100)),(xl,max(yt,-60)),th)
        for k in range(0,int(top/1000+.001)+1):
            y=yf-k*1000*s
            if -60<y<1990:
                seg(im,(xl-e,y),(xl+e,y),th*.85)
                if num>0 and 1<=k<5 and y<1230:txt(im,f'{k} km',xl+e+92,y,78,WH,num)
    if blur>2:im=cv2.blur(im,(1,int(blur)|1))
    return im,xl,yt
T1=1.17;N=91
def path(t):                                     # -> px per metre, x of the axis, y of the ground, top of the line in metres
    if t<=T1:
        u=t/T1;p=(u**3-2*u*u+u)*.75+(3*u*u-2*u**3)+(u**3-u*u)*.05;s=mix(.635,.60,p);yf=mix(1560,700+5000*.60,p);xa=mix(535,455,p);lead=mix(1130,700,min(1,u*1.05)**.9);return s,xa,yf,min(5000,max(0,(yf-lead)/s))
    v=t-T1;tip=700+20*v;s=.60*(1-.012*v);q=ease((v-.58)/.95);s=np.exp(mix(np.log(s),np.log(.205*(1+.018*max(0,v-1.1))),q));tip=mix(tip,236,q);return s,mix(455,488,q),tip+5000*s,5000
def rise(t):
    s,xa,yf,top=path(t);s2,x2,y2,_=path(t+1/24);im,xl,yt=frame(s,xa,yf,top,t,1-ease((t-T1-.55)/.25),abs((y2-960)-(yf-960))*.26 if t<T1-.05 else 0)
    if t>=T1-.03:
        v=t-T1;q=ease((v-.58)/.95);g=min(1,(v+.05)/.16);sc=.8+.2*C.back(g)
        seg(im,(xa+4,yt),(xl,yt),4+3*s,min(1,g))
        txt(im,'5 km',mix(xl+10,xl+192,min(1,q*1.5)),mix(yt-165,yt+4,q),mix(290,150,q),Y3,g,sc)
    al=ease((t-T1-1.42)/.2)
    if al>0:
        bx=xa-(AX-BX)/K*s;by=yf-828*s;txt(im,'TALLEST TODAY',bx-222,by-54,58,WH,al,1,600);txt(im,'828 m',bx-222,by+18,112,WH,al)
        for col,th in(((0,0,0),11),((255,255,255),6)):cv2.line(im,pt(bx-82,by+6),pt(bx-18,by+4),col,th,cv2.LINE_AA,4)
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
        o=[]
        for x in sys.argv[1:]:im=nine(float(x[1:])) if x[0]=='n' else rise(float(x));o.append(cv2.resize(np.clip(im,0,255).astype('u1'),(432,768),interpolation=cv2.INTER_AREA))
        r=[np.hstack(o[i:i+5]+[np.zeros_like(o[0])]*(5-len(o[i:i+5]))) for i in range(0,len(o),5)];cv2.imwrite('t_rise.jpg',np.vstack(r),[1,88]);sys.exit()
    v=Out('rise.mp4')
    for n in range(N+2):v.add(rise(n/24))
    v.end();v=Out('nine.mp4')
    for n in range(30):v.add(nine(n/24))
    v.end()

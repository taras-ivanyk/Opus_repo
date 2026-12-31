"""Two pictures from one real photo (Pexels 2683365, Felgueiras lighthouse, Porto, on the Atlantic; the tower is 10 m tall = rows 1800-3015, so 121 pixels per metre, water at the foot of the wall in row 3710).
Drawn on it, to scale: water 4.6 m high (Hood Canal, 1979) and 29.1 m high (RRS Discovery, 2000). The spray of the photo drifts. -> low.mp4 (N1 frames), high.mp4 (N2 frames);  waves.py low 1.0  = one picture"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
N1,N2=52,43;PM=120.;BASE=3710.;CL,CR=110,3000;PX=620-CL;YEL=(255,214,64);WH=(255,255,255)
ph=cv2.imread('src/px_2683365.jpg');H0,W0=ph.shape[:2];rnd=np.random.default_rng(3)
ph=cv2.copyMakeBorder(ph[:,CL:CR],0,0,620,900,cv2.BORDER_REFLECT_101).astype('f4')      # without the pale edges of the scan and the second pier at the right; mirrored at the sides. Column c of the photo = column c+PX here
# more sea in front: the foam of the photo itself, larger towards the viewer
EXT=1900;foam=ph[3790:4235];can=np.zeros((H0+EXT,ph.shape[1],3),'f4');can[:H0]=ph;y=H0-70
y=H0-int(100*1.45)-20
for z,off,fl in ((1.45,300,1),(2.1,900,0),(3.0,1500,1)):
    st=cv2.resize(foam[:,::-1] if fl else foam,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)[:,off:off+can.shape[1]];h=min(len(st),len(can)-y)
    if h<=0:break
    bl=int(100*z);top=np.clip((np.arange(h)[:,None]-40*z*(1+np.sin(np.arange(st.shape[1])/(170*z))*.5+np.sin(np.arange(st.shape[1])/(61*z))*.4)[None])/(bl*.6),0,1)[...,None].astype('f4');top=top*top*(3-2*top)
    can[y:y+h]=can[y:y+h]*(1-top)+st[:h]*top;y+=h-int(330*z*.62)
can[H0-40:]*=np.linspace(1,.62,len(can)-H0+40)[:,None,None]
hf=cv2.resize(can,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);HH,WW=hf.shape[:2]                       # work at half size
g=hf@np.array([.114,.587,.299],'f4');x0=PX//2
# tower, hut and wall stand still: everything dark on the left
m=((g<128)*1).astype('u1');m[:, x0+668:]=0;m[:830]=0;m[int(3722/2):]=0;m[int(3010/2):int(3700/2),:x0+632]=1;m[int(2800/2):int(3040/2),x0+318:x0+632]=1
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(m);m=(np.isin(l,[i for i in range(1,n) if st[i,4]>350])).astype('u1')
mask=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),'u1')).astype('f4'),(0,0),1.0)
q=.25;sm=cv2.resize(hf,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);mm=cv2.dilate(cv2.resize(m,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_AREA),np.ones((5,5),'u1'));fill=cv2.inpaint(np.clip(sm,0,255).astype('u1'),mm,5,cv2.INPAINT_TELEA);fill=cv2.resize(fill,(WW,HH),interpolation=cv2.INTER_CUBIC).astype('f4')
back=hf*(1-cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),'u1')).astype('f4'),(0,0),1.5)[...,None]);k=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),'u1')).astype('f4'),(0,0),1.5)[...,None];back=back+fill*k
# velocity of the spray (half-size pixels per second): away from the foot of the wall, with eddies; the sea runs to the left
yy,xx=np.mgrid[0:HH,0:WW].astype('f4');fx,fy=(x0+640.),BASE/2;dx,dy=xx-fx,yy-fy;r=np.sqrt(dx*dx+dy*dy)+1
up=lambda a,b,s:cv2.resize(rnd.normal(0,1,(a,b)).astype('f4'),(WW,HH),interpolation=cv2.INTER_CUBIC)*s
psi=up(16,12,420)+up(34,24,150);ex,ey=cv2.Sobel(psi,cv2.CV_32F,0,1,ksize=5)/64,-cv2.Sobel(psi,cv2.CV_32F,1,0,ksize=5)/64;lim=lambda v:np.clip(v,-26,26)
air=np.clip((BASE/2+4-yy)/14,0,1);vx=air*(dx/r*np.clip(r/16,0,34)+lim(ex));vy=air*(dy/r*np.clip(r/16,0,34)-8+lim(ey));sea=1-air;vx+=sea*(-26+lim(ex)*.4);vy+=sea*lim(ey)*.25
rnd2=rnd.normal(0,1.6,(1920,1080,1)).astype('f4')
def view(t,z,by,cx):                                               # z output pixels per photo pixel, by = row on the screen of the water at the wall, cx = photo column in the middle of the frame
    kx,ky=np.meshgrid(((np.arange(1080)-540)/z+cx+PX)/2,((np.arange(1920)-by)/z+BASE)/2);kx=kx.astype('f4');ky=ky.astype('f4')
    U=cv2.remap(vx,kx,ky,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);V=cv2.remap(vy,kx,ky,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);o=0;Lc=1.5
    for p in (0,.5):
        f=(t/Lc+p)%1;w=1-abs(2*f-1);o=o+w*cv2.remap(back,kx-U*(f-.5)*Lc,ky-V*(f-.5)*Lc,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=cv2.remap(mask,kx,ky,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None];o=np.clip(o*(1-a)+cv2.remap(hf,kx,ky,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*a,0,255)
    yt=int(by-BASE*z)
    if yt>-50:                                                     # above the photo: its own sky, without stripes
        n=yt+70;c=cv2.GaussianBlur(np.repeat(o[max(0,yt)+4:n].mean(0)[None],3,0),(0,0),90,borderType=cv2.BORDER_REPLICATE)[:1];w=np.clip((n-np.arange(n,dtype='f4'))/66,0,1)[:,None,None];o[:n]=o[:n]*(1-w)+(c+rnd2[:n])*w
    return o
def water(im,t,m,z,by,al=1.):                                      # m metres of drawn water above the foot of the wall
    x=np.arange(1080);top=by-m*PM*z+(5+1.5*min(1,m/29))*np.sin(x/71+t*3.1)+3.2*np.sin(x/31-t*4.3);d=np.arange(1920,dtype='f4')[:,None]-top[None].astype('f4');low=np.clip((by-np.arange(1920,dtype='f4')[:,None])/26+1,0,1)       # ends at the real water
    a=np.clip(d+.5,0,1)*low;b=(a*(.50+.10*np.exp(-np.clip(d,0,None)/90))*al)[...,None];col=np.array([150,96,22],'f4')+np.array([60,62,34],'f4')*np.exp(-np.clip(d,0,None)/160)[...,None];im=im*(1-b)+col*b
    foam=np.exp(-((d-3)/7)**2)*low;return im*(1-.92*al*foam[...,None])+np.array([255,250,240],'f4')*.92*al*foam[...,None],float(by-m*PM*z)
def vline(im,x,y0,y1,c,w=7):
    c=tuple(float(v) for v in c[::-1])
    for col,ww in (((10.,12.,16.),w+7),(c,w)):
        cv2.line(im,(x,int(y0)),(x,int(y1)),col,ww,cv2.LINE_AA)
        for yv,sg in ((y0,1),(y1,-1)):
            for dx_ in (-20,20):cv2.line(im,(x,int(yv)),(x+dx_,int(yv+sg*27)),col,ww,cv2.LINE_AA)
Z1,B1,X1=.56,1232,860.
def low(t):
    u=t/(N1/24);z=Z1*(1+.03*u);im=view(t,z,B1,X1);h=4.6*ease((t-.05)/.5);im,y=water(im,t,h,z,B1)
    a=ease((t-.35)/.2)
    if a>0:vline(im,900,y+10,B1-4,WH);C.paste(im,C.text_layer((('UNDER 5 m',WH),),128,800,520),690,y-84,1,a)
    return im
def high(t):
    q=ease((t-.10)/.95);z=Z1*1.03*(.300/(Z1*1.03))**q*(1-.006*max(0,t-1.05));by=B1+(1292-B1)*q;cx=X1+(1500-X1)*q;im=view(t+2.2,z,by,cx);h=4.6*(29.1/4.6)**q;im,y=water(im,t+2.2,h,z,by)
    y5=by-4.6*PM*z
    if q>.02:
        for x in range(0,1080,44):cv2.line(im,(x,int(y5)),(x+24,int(y5)),(255.,255.,255.),4,cv2.LINE_AA)
    if q>.02:C.paste(im,C.text_layer((('5 m',WH),),74,800,300),104,y5-44,1,ease((t-.25)/.25))
    a=ease((t-.55)/.3)
    if a>0:vline(im,900,y+12,by-6,YEL);C.paste(im,C.text_layer((('29.1 m',YEL),),190,800,640),580,y+150,1,a)
    return im
if __name__=='__main__':
    if len(sys.argv)>2:
        for t in sys.argv[2:]:cv2.imwrite(f'{sys.argv[1]}_{float(t):.2f}.jpg',np.clip({'low':low,'high':high}[sys.argv[1]](float(t)),0,255).astype('u1'),[1,92])
    else:
        from concurrent.futures import ProcessPoolExecutor
        cv2.setNumThreads(1)
        for f,n in ((low,N1),(high,N2)):
            v=Out(f.__name__+'.mp4')
            with ProcessPoolExecutor(3) as p:
                for im in p.map(f,[i/24 for i in range(n)]):v.add(im)
            v.end();print(f.__name__)

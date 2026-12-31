"""Shot 2: real clip of Dubai (Pexels 20242130). A line six times as high as the Burj Khalifa, true to scale: 828 m = tip to foot in the clip. The camera follows it up; the sky above the clip is its own top edge plus real clouds."""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
F=frames('burjsky.mp4');TIP=int(sys.argv[1]);FOOT=int(sys.argv[2]);BX=int(sys.argv[3])
km=(FOOT-TIP)/.828;TOP=FOOT-5*km;up=int(-TOP+900)
f0=F[0].astype('f4');row=cv2.GaussianBlur(f0[:40],(0,0),30).mean(0).mean(0)
sky=cv2.imread('src/sky.png').astype('f4');sky=cv2.resize(sky,(1080,1920));L=cv2.GaussianBlur(sky,(0,0),2).mean(2);L=(L-L.min())/(L.max()-L.min())
ext=np.zeros((up,1080,3),'f4');deep=np.array([92,52,24],'f4')
for y in range(up):
    k=(up-y)/up;ext[y]=row*(1-k)**1.3+deep*(1-(1-k)**1.3)
cl=np.zeros((up,1080),'f4');s=min(up,1920);cl[up-s:]=L[1920-s:]
if up>1920:cl[:up-1920]=L[::-1][1920-(up-1920):]
fade=np.clip((up-np.arange(up))/900,0,1)[:,None]**1.4*np.clip(np.arange(up)/500+.25,0,1)[:,None]
ext+=(cl*fade)[...,None]*np.array([95,88,92],'f4')*.95
def txt(img,s,x,y,size,col,al=1):C.paste(img,C.text_layer(((s,col),),size,800,940),x,y,1,al)
YEL=(255,214,64);WH=(255,255,255)
v=Out('flight.mp4');N=62
for n in range(N):
    t=n/24;f=F[min(n+4,len(F)-1)].astype('f4')*1.3
    r=(cv2.GaussianBlur(f[:40],(0,0),30).mean(0).mean(0)-row*1.3)*np.linspace(0,1,up)[:,None]**2;e=np.vstack([ext*1.3+r[:,None],f]);kk=np.clip(np.arange(160)/160,0,1)[:,None,None]
    e[up:up+160]=f[:160]*kk+e[up-1][None]*(1-kk)
    cam=(up+0)-(up+TOP-640)                                     # total travel
    c=cam*ease((t-.55)/1.15);y0=up-c
    A=np.float32([[1,0,0],[0,1,-y0]]);im=cv2.warpAffine(e,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    S=lambda y:y+c                                              # clip y -> screen y
    grow=5*ease((t-.42)/1.25);x=BX+78
    y1=S(FOOT-grow*km);yb=S(FOOT)
    a=(int(x),int(min(yb,2100)));b=(int(x),int(max(y1,-100)))
    if grow>.02:
        cv2.line(im,a,b,(0,0,0),20,cv2.LINE_AA);cv2.line(im,a,b,(64,214,255),12,cv2.LINE_AA)
    for k in range(1,6):
        if grow>=k-.02:
            y=S(FOOT-k*km)
            if -80<y<2000:
                cv2.line(im,(x-46,int(y)),(x+46,int(y)),(0,0,0),18,cv2.LINE_AA);cv2.line(im,(x-44,int(y)),(x+44,int(y)),(64,214,255),10,cv2.LINE_AA)
                if k<5 and y<1225:txt(im,f'{k} km',x+165,y,84,WH)
    y=S(TIP)
    if y<1500:
        txt(im,'TALLEST TODAY',x-40,y-250,74,WH,min(1,.2+t/.12)*(1-ease((t-.5)/.16)));txt(im,'828 m',x-40,y-140,150,WH,min(1,.2+t/.12)*(1-ease((t-.5)/.16)))
    if grow>4.95:
        al=ease((t-1.5)/.15);txt(im,'5 km',x,S(TOP)-150,300,YEL,al)
    v.add(im)
v.end()

"""Ending, own drawing on a real photo of city blocks from straight above (Pexels 20416555): the ground floor cut open, 100 fields; field after field becomes an elevator, one is left. Counter = number of fields. The tower at the side is straight, because the 99 % are calculated for a straight one whose floors are all full of offices (the space of the shafts not subtracted); in our estimate the share grows in step with the height (5 km = 99 %)."""
import sys,math;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ph=Image.open('src/p20416555.jpg').convert('RGB')
Z=2.0                                                             # drawing scale: 1 screen pixel at camera zoom 1 = Z pixels
cwp=1050;cx=.305*3022;crop=ph.crop((int(cx-cwp/2),20,int(cx+cwp/2),20+int(cwp*16/9)));base=crop.resize((int(1080*Z),int(1920*Z)),Image.LANCZOS)
FX,FY,FS=140,440,800;cell=FS/10                                    # the floor on the screen
u=lambda v:int(round(v*Z))
def rr(d,b,r,**k):d.rounded_rectangle([u(x) for x in b],u(r),**k)
base=Image.fromarray((np.asarray(base)*np.clip(1.0-(np.arange(base.height)/Z-1215)/110,.42,1)[:,None,None]).astype('u1'))
floor=base.copy()
sh=Image.new('L',base.size,0);ImageDraw.Draw(sh).rectangle([u(FX-26),u(FY-14),u(FX+FS+40),u(FY+FS+46)],fill=190);sh=sh.filter(ImageFilter.GaussianBlur(u(16)));floor=Image.composite(Image.new('RGB',base.size,(8,8,10)),floor,sh)
d=ImageDraw.Draw(floor)
d.rectangle([u(FX-16),u(FY-16),u(FX+FS+16),u(FY+FS+16)],fill=(38,40,46));d.rectangle([u(FX),u(FY),u(FX+FS),u(FY+FS)],fill=(226,214,192))
for i in range(20):                                               # wooden floor / tiles
    for j in range(20):
        if (i+j)%2:d.rectangle([u(FX+i*40),u(FY+j*40),u(FX+i*40+40)-1,u(FY+j*40+40)-1],fill=(219,206,183))
d.rectangle([u(FX+350),u(FY+FS-2),u(FX+450),u(FY+FS+18)],fill=(150,205,235))           # the entrance
rnd=np.random.default_rng(4)
def sofa(x,y,w,h,c):
    rr(d,(x+4,y+6,x+w+4,y+h+6),10,fill=(186,172,148));rr(d,(x,y,x+w,y+h),10,fill=c);dd=tuple(int(q*.8) for q in c);rr(d,(x+8,y+(8 if h<w else 8),x+w-8,y+h-4),7,fill=dd)
def table(x,y,r,c=(140,96,60)):
    for a in range(4):
        q=math.pi/4+a*math.pi/2;X=x+math.cos(q)*r*1.35;Y=y+math.sin(q)*r*1.35;d.ellipse([u(X-8),u(Y-8),u(X+8),u(Y+8)],fill=(70,78,92))
    d.ellipse([u(x-r+3),u(y-r+5),u(x+r+3),u(y+r+5)],fill=(186,172,148));d.ellipse([u(x-r),u(y-r),u(x+r),u(y+r)],fill=c)
def desk(x,y,w=58,h=30):
    rr(d,(x+4,y+6,x+w+4,y+h+6),4,fill=(186,172,148));rr(d,(x,y,x+w,y+h),4,fill=(158,112,72));rr(d,(x+w/2-13,y+5,x+w/2+13,y+12),2,fill=(30,34,42));d.ellipse([u(x+w/2-11),u(y+h+3),u(x+w/2+11),u(y+h+25)],fill=(60,72,92))
def plant(x,y,r=15):
    for a in range(9):
        q=a*2*math.pi/9;X=x+math.cos(q)*r*.7;Y=y+math.sin(q)*r*.7;d.ellipse([u(X-r*.55),u(Y-r*.55),u(X+r*.55),u(Y+r*.55)],fill=(58+a*3,120+a*5,62))
def man(d,x,y,c,s=1,z=None):
    f=(lambda v:int(round(v*z))) if z else u
    d.ellipse([f(x-13*s),f(y-7*s),f(x+13*s),f(y+7*s)],fill=c);d.ellipse([f(x-6.5*s),f(y-7*s),f(x+6.5*s),f(y+6*s)],fill=(66,44,32))
WALL=(70,72,80)
for a in ((0,250,250,250),(250,0,250,190),(550,0,550,190),(550,250,800,250),(0,540,230,540),(570,540,800,540)):d.line([u(FX+a[0]),u(FY+a[1]),u(FX+a[2]),u(FY+a[3])],fill=WALL,width=u(8))
for i in range(3):
    for j in range(2):desk(FX+22+i*74,FY+30+j*100)
for i in range(3):
    for j in range(2):desk(FX+572+i*74,FY+30+j*100)
sofa(FX+290,FY+20,90,34,(196,92,70));sofa(FX+420,FY+20,90,34,(196,92,70));table(FX+400,FY+110,22)
for x,y in ((70,330),(170,330),(70,450),(170,450)):table(FX+x,FY+y,24,(176,58,52))
for x,y in ((640,330),(735,330),(640,450),(735,450)):table(FX+x,FY+y,24,(58,110,140))
sofa(FX+30,FY+590,34,110,(70,104,142));sofa(FX+150,FY+590,34,110,(70,104,142));table(FX+107,FY+650,18);sofa(FX+610,FY+590,34,110,(92,128,86));sofa(FX+735,FY+590,34,110,(92,128,86));table(FX+690,FY+650,18)
rr(d,(FX+300,FY+640,FX+500,FY+676),14,fill=(120,80,50))
for x,y in ((20,775),(230,775),(570,775),(780,775),(270,225),(530,225),(20,275),(780,275)):plant(FX+x,FY+y)
for k in range(26):
    x,y=rnd.uniform(30,770),rnd.uniform(200,790)
    man(d,FX+x,FY+y,[(202,60,56),(48,86,140),(236,236,236),(60,120,90),(230,170,60)][k%5])
# one elevator seen from above: steel shaft, cabin, doors, the sign everybody knows
def lift(px,on=1.0):
    S=px*3;i=Image.new('RGB',(S,S),(24,27,33));g=ImageDraw.Draw(i);q=S/80
    g.rectangle([3*q,3*q,77*q,77*q],fill=(92,100,112));g.rectangle([8*q,8*q,72*q,64*q],fill=(48,54,64))
    for a in range(5):g.rectangle([8*q+a*.8*q,8*q+a*.8*q,72*q-a*.8*q,64*q-a*.8*q],outline=(56+a*7,63+a*7,74+a*7))
    g.rectangle([14*q,67*q,39.2*q,73*q],fill=(190,198,208));g.rectangle([40.8*q,67*q,66*q,73*q],fill=(190,198,208))
    c=tuple(int(v*on+48*(1-on)) for v in (255,206,58))
    g.polygon([(27*q,24*q),(37.5*q,48*q),(16.5*q,48*q)],fill=c);g.polygon([(53*q,48*q),(63.5*q,24*q),(42.5*q,24*q)],fill=c)
    return i.resize((px,px),Image.LANCZOS)
LAST=(6,5)                                                        # the field that stays
core=[(4,4),(5,4),(4,5),(5,5)]
rest=[(i,j) for i in range(10) for j in range(10) if (i,j) not in core and (i,j)!=LAST]
rest.sort(key=lambda p:(max(abs(p[0]-4.5),abs(p[1]-4.5)),math.atan2(p[1]-4.5,p[0]-4.5)))
order=core+rest
def room(im,cxs,cys,s,z):                                         # what is left: one small lit room with a desk and one man
    g=ImageDraw.Draw(im);f=lambda v:int(round(v*z));x,y=cxs,cys
    g.rectangle([f(x),f(y),f(x+s),f(y+s)],fill=(250,236,204));k=s/80
    g.rectangle([f(x),f(y),f(x+s)-1,f(y+s)-1],outline=(255,214,64),width=max(2,f(4*k)))
    R=lambda a,b,c,d,r,col:g.rounded_rectangle([f(x+a*k),f(y+b*k),f(x+c*k),f(y+d*k)],f(r*k),fill=col)
    O=lambda cx,cy,rx,ry,col:g.ellipse([f(x+(cx-rx)*k),f(y+(cy-ry)*k),f(x+(cx+rx)*k),f(y+(cy+ry)*k)],fill=col)
    R(12,14,70,36,3,(214,196,160));R(10,11,68,33,3,(168,118,74));R(10,11,68,14,2,(188,138,92))          # desk with its shadow
    R(28,13,50,16.5,1,(36,40,50));R(29,17,49,26,1.2,(196,204,214));R(31,18.5,47,22.5,.6,(92,100,114))    # laptop
    R(54,18,63,28,.8,(248,248,244));O(18,22,3.6,3.6,(240,240,238));O(18,22,2.5,2.5,(92,58,36))           # paper, cup of coffee
    R(27,49,51,68,6,(214,196,160));R(26,46,50,66,6,(58,64,76))                                          # chair
    for q,w in ((29,33.5),(49,43.5)):g.line([f(x+q*k),f(y+46*k),f(x+w*k),f(y+27*k)],fill=(44,104,176),width=f(5.4*k));O(w,26.5,2.7,2.7,(224,172,136))
    R(25,41,53,54,6.4,(44,104,176));O(39,46,7.6,8.2,(70,46,32));O(39,40.6,2.2,1.8,(224,172,136))        # shoulders, hair, nose
    for t in range(8):
        q=t*math.pi/4;O(67+4*math.cos(q),66+4*math.sin(q),3.4,3.4,(58+t*5,124+t*6,64))
def field(count,frac,z=Z,blink=0):
    im=floor.copy();c=u(cell)
    for n,(i,j) in enumerate(order[:math.ceil(count)]):
        a=min(1,(count-n)/3.0) if n>=4 else 1;s=max(2,int(c*(.5+.5*C.back(a))));s=min(s,int(c*1.12))
        L=lift(c) if s==c else lift(s)
        im.paste(L,(u(FX+(i+.5)*cell)-s//2,u(FY+(j+.5)*cell)-s//2))
    if count>99:room(im,FX+LAST[0]*cell,FY+LAST[1]*cell,cell,z)
    return im
def cam(im,zoom,fx,fy,sx=540,sy=960):                              # screen point (sx,sy) shows drawing point (fx,fy)
    k=zoom/Z;A=np.float32([[k,0,sx-fx*Z*k],[0,k,sy-fy*Z*k]]);a=np.asarray(im)[:,:,::-1].astype('f4')
    return cv2.warpAffine(a,A,(1080,1920),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def txt(img,s,x,y,size,col,w=800):C.paste(img,C.text_layer(((s,col),),size,w,950),x,y)
def side(im,km):                                                    # the tower of the estimate: straight, as wide at 5 km as on the ground; a dark floor every 500 m where people change elevators
    B,PX,X0,w=1262,150,108,26;H=km*PX;box=lambda x0,y0,x1,y1,c:cv2.fillPoly(im,[np.round(np.array([[x0,y0],[x1,y0],[x1,y1],[x0,y1]])*16).astype('i4')],c,cv2.LINE_AA,4)
    box(X0-w+4,B-H+5,X0+w+5,B,(10,9,8));box(X0-w,B-H,X0+w,B,(208,198,190));box(X0+w-15,B-H,X0+w,B,(170,160,152))
    for i in range(1,int(H/PX*2+.001)+1):
        if i*PX/2<H-3:box(X0-w,B-i*PX/2-3,X0+w,B-i*PX/2+3,(112,103,97))
    cv2.line(im,(X0-52,B),(X0+52,B),(208,198,190),5,cv2.LINE_AA)
    txt(im,f'{max(1,int(km+.02))} km' if km>=1 else f'{int(round(km*10))*100} m',X0+2,B-H-42,58,YEL)
def shade(im):n=430;im[:n]*=(.35+.65*np.linspace(0,1,n,dtype='f4')**1.2)[:,None,None];return im
YEL=(255,214,64);WH=(255,255,255)
if __name__=='__main__':
    import functools;lift=functools.lru_cache(None)(lift)
    T1=float(sys.argv[1]);T2=float(sys.argv[2])
    only=[float(x) for x in sys.argv[3:]]
    v=None if only else Out('plan1.mp4')
    for n in range(round(T1*24)):
        t=n/24
        if only and not any(abs(t-o)<.02 for o in only):continue
        q=max(0,min(1,(t-.40)/(T1-.40-.42)));cnt=4+95*(q**1.25)
        im=shade(cam(field(cnt+(3 if q>=1 else 0),0),.955+.045*t/T1,540,840,580,862))
        txt(im,'5 km OF FULL OFFICE FLOORS',540,186,78,WH,600);txt(im,f'ELEVATORS: {min(99,int(cnt))} %',540,302,150,YEL);txt(im,'OUR ESTIMATE',540,398,50,(206,212,220),600)
        side(im,5*min(99,cnt)/99)
        if only:cv2.imwrite(f'plan_{t:.2f}.jpg',im)
        else:v.add(im)
    if v:v.end()
    
    if T2<=0:sys.exit()                                              # plan.py 2.875 0 = only the first picture
    # sharp version for the close picture: draw the corner again at four times the size
    ZB=5.0;bw,bh=int(1080*ZB/2.2),0
    v=None if only else Out('plan2.mp4')
    gx0,gy0,gx1,gy1=300,400,1000,1290                           # part of the drawing the camera can see
    ZZ=5.0;part=floor.crop((u(gx0),u(gy0),u(gx1),u(gy1))).resize((int((gx1-gx0)*ZZ),int((gy1-gy0)*ZZ)),Image.LANCZOS)
    c=int(cell*ZZ);LL=lift(c)
    for (i,j) in order:
        x,y=int((FX+i*cell-gx0)*ZZ),int((FY+j*cell-gy0)*ZZ)
        if x+c>0 and y+c>0:part.paste(LL,(x,y))
    room(part,FX+LAST[0]*cell-gx0,FY+LAST[1]*cell-gy0,cell,ZZ)
    a=np.asarray(part)[:,:,::-1].astype('f4')
    for n in range(round(T2*24)):
        t=n/24
        if only and not any(abs(t-o)<.02 for o in only):continue
        zoom=3.0-.28*ease(t/2.0)-.04*t;fx,fy=FX+(LAST[0]+.5)*cell,FY+(LAST[1]+.5)*cell;sx,sy=540,1000
        k=zoom/ZZ;A=np.float32([[k,0,sx-(fx-gx0)*zoom],[0,k,sy-(fy-gy0)*zoom]]);b=cv2.GaussianBlur(a,(0,0),.45/k) if k<.7 else a
        q=ease((t-.15)/.9);yy,xx=np.mgrid[0:1920,0:1080].astype('f4');half=cell*zoom/2;dd=np.hypot(np.clip(abs(xx-sx)-half,0,None),np.clip(abs(yy-sy)-half,0,None));lamp=(.34+.66*np.exp(-(dd/150)**2));lamp=1-q*(1-lamp)
        im=(cv2.warpAffine(b,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))*lamp[...,None]
        if only:cv2.imwrite(f'planb_{t:.2f}.jpg',im)
        else:v.add(im)
    if v:v.end()

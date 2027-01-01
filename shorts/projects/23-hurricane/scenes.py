"""Own composed scenes of Short 23, made from real pictures (NASA).  scenes.py NAME [second,second] -> NAME.mp4, or with seconds -> sheets/s_NAME.jpg"""
import sys,cv2,numpy as np,subprocess,glob
cv2.setNumThreads(2);W,H,F=1080,1920,24
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
rd=lambda n:cv2.imread(glob.glob(f'nasa/*{n}*')[0])
yy,xx=np.mgrid[0:H,0:W].astype('f4')
_p={}
def storm(n,cx,cy,s,t,w=.16,turn=0,X=540,Y=960,core=.05):
    """photo n with the eye (cx, cy in photo pixels) at X, Y; s = photo pixels per output pixel; the cloud turns (northern storm: against the clock), faster inside, the land and the far clouds stand still"""
    if n not in _p:_p[n]=rd(n).astype('f4')
    im=_p[n];dx,dy=(xx-X)*s,(yy-Y)*s;r=np.sqrt(dx*dx+dy*dy);R=im.shape[1]*w
    a=.20*t*np.exp(-(r/R)**2)+turn;c,q=np.cos(a),np.sin(a)
    f=im
    if s>1.4:
        k=(n,round(s,1))
        if k not in _p:_p[k]=cv2.GaussianBlur(im,(0,0),s*.42)
        f=_p[k]
    return cv2.remap(f,cx+dx*c-dy*q,cy+dx*q+dy*c,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101).clip(0,255)
def glow(img,x,y,r,k,col=(225,245,255),soft=3.2):
    d=np.sqrt((xx-x)**2+(yy-y)**2);g=np.clip(1-(d-r)/2,0,1)+.75*np.exp(-np.clip(d-r,0,None)/(r*soft+1))
    lit=.55+.45*img.mean(2)/255;g=np.clip(g,0,1.4)*k*lit;return (img+(np.array(col,'f4')*1.05-img*.35)*g[...,None]).clip(0,255)
def text(img,s,x,y,z,c=(255,255,255)):
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('../../.cache/fonts/BarlowCondensed-800.ttf',z);I=Image.fromarray(img.clip(0,255).astype('u1')[...,::-1]);d=ImageDraw.Draw(I);d.text((x,y),s,c[::-1],font=f,anchor='mm',stroke_width=7,stroke_fill=(14,16,22));return np.asarray(I)[...,::-1].astype('f4')
def arrow(img,p,q,c=(64,214,255),w=7,h=24):
    p,q=np.array(p,'f4'),np.array(q,'f4');d=(q-p)/max(1,np.linalg.norm(q-p));n=np.array([-d[1],d[0]]);P=lambda v:tuple(int(a*8) for a in v);o=img.clip(0,255).astype('u1').copy()
    for col,k in (((12,14,18),w+6),(c,w)):
        cv2.line(o,P(p),P(q),col,k,cv2.LINE_AA,3)
        for m in (n,-n):cv2.line(o,P(q),P(q-d*h+m*h*.62),col,k,cv2.LINE_AA,3)
    return o.astype('f4')
EYE=dict(fefa=('sts043',0,0))
def fefa(t,s,turn=0,X=540,Y=960,w=.30):
    h,wd=(_p.get('sts043') if 'sts043' in _p else _p.setdefault('sts043',rd('sts043').astype('f4'))).shape[:2]
    o=storm('sts043',.507*wd,.465*h,s*wd/1080,t,w,turn,X,Y);g=o.mean(2,keepdims=True);o=(g+(o-g)*1.5)/255;return (255*o.clip(0,1)**2.3*np.array([.98,.80,.70],'f4')).clip(0,255)
def deep(t,s,X=540,Y=960):                                 # the eye of Typhoon Neoguri from the space station
    im=_p.setdefault('iss040',rd('iss040e045634').astype('f4'));o=storm('iss040',.535*im.shape[1],.40*im.shape[0],s*im.shape[1]/1080,t,.30,0,X,Y)/255
    return (255*o.clip(0,1)**1.35*np.array([1.0,.93,.88],'f4')).clip(0,255)
def bomb(t,D):                                              # a dark dot falls into the eye, a flash lights the clouds from inside
    s=.36-.10*ease(t/D);o=deep(t*.8,s);th=1.05
    if t<th:
        k=t/th;y=430+(900-430)*k*k;z=62*(1-k)+9;cv2.ellipse(o,(540,int(y)),(int(z*.40+2),int(z+2)),0,0,360,(22,20,18),-1,cv2.LINE_AA)
    else:
        u=t-th;k=np.exp(-u*1.1)*min(1,u/.05+.4);o=glow(o,540,900,20+40*ease(u/.5),2.6*k,soft=8);d=np.sqrt((xx-540)**2+(yy-900)**2);m=np.clip((14+44*ease(u/.5)-d)/6+.5,0,1)[...,None];o=o*(1-m)+np.array([215,246,255],'f4')*m
    return o
def scale(t,D):                                             # 6 km against 40 km, true to scale to each other
    o=deep(t*.8,.33,540,800);R=420;k=ease(t/.5)
    q=np.sqrt((xx-540)**2+(yy-800)**2);o=glow(o,540,800,R*6/40*ease(t/.35),1.9,soft=.35)
    o=arrow(o,(540,800+R-170),(540-R*k,800+R-170),(255,255,255));o=arrow(o,(540,800+R-170),(540+R*k,800+R-170),(255,255,255))
    o=text(o,'FIREBALL 6 km',540,670,80,(64,214,255))
    if t>1.55:o=text(o,'EYE 40 km',540,1135,92)
    return o
_r=np.random.default_rng(12);SP=[(_r.uniform(0,6.28),_r.uniform(.0,1)**.7) for _ in range(72)]
def many(t,D):                                              # 72 flashes, one after the other, ever faster
    o=fefa(t*2.2,.50,X=540,Y=930,w=.34);n=1+71*(ease(t/(D-.45)))**1.3
    for i in range(72):
        on=next((j/24 for j in range(int(D*24)+1) if 1+71*(ease(j/24/(D-.45)))**1.3>=i+1),9);u=t-on
        if u<0:continue
        a,r=SP[i];a-=.44*t*np.exp(-(r*.9)**2);x,y=540+np.cos(a)*(40+r*440),930+np.sin(a)*(40+r*620);z=9;k=.30+1.0*np.exp(-u*5)
        x0,x1,y0,y1=int(max(0,x-120)),int(min(W,x+120)),int(max(0,y-120)),int(min(H,y+120))
        d=np.sqrt((xx[y0:y1,x0:x1]-x)**2+(yy[y0:y1,x0:x1]-y)**2);g=(np.clip(1-(d-z)/2,0,1)+.8*np.exp(-np.clip(d-z,0,None)/(18+14*np.exp(-u*5))))*k*np.clip((118-d)/40,0,1);c=o[y0:y1,x0:x1]
        c+=(np.array([120,215,255],'f4')-c*.25)*np.clip(g,0,1.2)[...,None]
    return o
def arthur(t,s,X=540,Y=960,w=.15):
    im=_p.get('e001043')
    if im is None:im=_p['e001043']=rd('e001043').astype('f4')
    return storm('e001043',.393*im.shape[1],.332*im.shape[0],s*im.shape[1]/1080,t,w,0,X,Y)
def swirl(a0,t,X,Y,S,reach,width):
    """a cloud that leaves the eye along the arms of the spiral; 0..1"""
    dx,dy=(xx-X)/S,(yy-Y)/S;r=np.sqrt(dx*dx+dy*dy)+1e-4;a=np.arctan2(dy,dx);m=0
    for k in a0:
        d=np.angle(np.exp(1j*(a-(k-1.75*np.log(r/.05+1)))));m=m+np.exp(-(d/width)**2)*np.clip((reach-r)/.12,0,1)
    return np.clip(m+np.exp(-(r/.10)**2),0,1)
_n=cv2.GaussianBlur(np.random.default_rng(2).random((H//6,W//6)).astype('f4'),(0,0),4);_n=cv2.resize((_n-_n.min())/(_n.max()-_n.min()),(W,H),interpolation=cv2.INTER_CUBIC)
def fallout(t,D):                                           # fallout runs along the arms to the coast
    s=.58;X,Y=600,760;o=arthur(t*1.6,s,X,Y);m=swirl((.6,2.7,4.8),t,X,Y,620,.14+1.0*ease(t/D*1.05),.50);m=cv2.GaussianBlur(m.astype('f4'),(0,0),16)*(.45+.75*_n)
    g=o.mean(2,keepdims=True);y=np.array([30,205,235],'f4')*(g/255*.75+.3);return o*(1-.82*m[...,None])+y*.82*m[...,None]
def cool(t,D):                                              # the sea as a heat map, one patch ahead of the storm turns cold
    s=.69;X,Y=520,640;o=arthur(t*1.4,s,X,Y);im=_p['e001043'];b,g,r=cv2.split(o);L=o.mean(2)
    # the sea of the photograph: dark and blue, found in the photo itself
    dx,dy=(xx-X),(yy-Y);sea=np.clip((b-np.maximum(r,g*.96)-3)/10,0,1)*np.clip((150-L)/50,0,1);sea=cv2.GaussianBlur(sea.astype('f4'),(0,0),2.5)
    east=1/(1+np.exp(-(xx-(300+.15*yy))/40));sea=np.clip(sea*1.3,0,1)*east
    warm=np.stack([36+20*_n,62+74*_n,222+20*_n],-1);k=ease((t-.45)/.9);d=np.sqrt(((xx-830)/350)**2+((yy-960)/470)**2)+(_n-.5)*.35;c=np.clip((1-d)/.22,0,1)*k;cold=np.array([225,140,30],'f4')
    col=warm*(1-c[...,None])+cold*c[...,None];return o*(1-.8*sea[...,None])+col*.8*sea[...,None]+c[...,None]*.22*np.array([120,50,0],'f4')
def opener(t,D):                                            # the generated view from the eye: the boat heaves, the ring of clouds turns, the sea moves
    im=_p.setdefault('eye',cv2.resize(cv2.imread('src/eye.png'),(1080,1890),interpolation=cv2.INTER_AREA).astype('f4'));h=1890;hz=1376.;heave=9*np.sin(t*2.1);roll=.010*np.sin(t*1.5+.5);z=1.05+.055*ease(t/D)
    u=(xx-540)/z+540;v=(yy-900)/z+905;u,v=540+(u-540)*np.cos(roll)-(v-1000)*np.sin(roll),1000+(u-540)*np.sin(roll)+(v-1000)*np.cos(roll);v=v+heave
    cx,cy=572.,732.;dx,dy=u-cx,v-cy;r=np.sqrt(dx*dx+dy*dy);a=-.10*t*np.clip((r-60)/200,0,1)*np.clip((620-r)/260,0,1)*np.clip((hz-90-v)/200,0,1);su=cx+dx*np.cos(a)-dy*np.sin(a);sv=cy+dx*np.sin(a)+dy*np.cos(a)
    q=np.clip((v-hz-6)/90,0,1);boat=np.clip((90-np.sqrt(((u-548)/2.5)**2+((v-1890)/1.9)**2))/14,0,1);q=q*(1-boat);dep=np.clip((v-hz)/500,0,1)
    su=su+q*dep*(10*np.sin(v*.045-t*5+u*.006)+6*np.sin(u*.03+t*3.3));sv=sv+q*(2+9*dep)*np.sin(u*.017+v*.05-t*4.2)
    o=cv2.remap(im,su.astype('f4'),sv.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);return (o*1.10+4).clip(0,255)
def ending(t,D):                                            # generated: the sky is still blue, the wall of cloud comes closer
    im=_p.setdefault('eye2',cv2.resize(cv2.imread('src/eye2b.png'),(1080,1890),interpolation=cv2.INTER_AREA).astype('f4'));hz=1240.;k=1.06+.16*(t/D)**1.3
    u=(xx-540)/1.05+540;v=(yy-960)/1.05+945+7*np.sin(t*1.9);up=v<hz-4;g=np.where(up,k,1.);su=np.where(up,540+(u-540)/k,u);sv=np.where(up,hz-(hz-v)/k,v)
    dep=np.clip((v-hz)/500,0,1);q=np.clip((v-hz)/60,0,1);su=su+q*dep*(10*np.sin(v*.045-t*5+u*.006)+6*np.sin(u*.03+t*3.3));sv=sv+q*(2+9*dep)*np.sin(u*.017+v*.05-t*4.2)
    return cv2.remap(im,su.astype('f4'),sv.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
# ---- cut through the storm: textures of real cloud (sts043, iss040) and sea
def cut(t,D):
    h0=1560;im=_p.setdefault('iss040',rd('iss040e045634').astype('f4'));o=np.zeros((H,W,3),'f4');v=(yy/h0).clip(0,1)[...,None];o[:]=np.array([150,92,40],'f4')*(1-v)+np.array([214,178,140],'f4')*v
    X=540;ex=np.abs(xx-X);top=560+190*np.exp(-(ex/190)**2)                             # the top of the air sinks over the eye
    f2=cv2.resize(np.random.default_rng(5).random((60,34)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);f3=cv2.resize(np.random.default_rng(6).random((150,85)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);puff=(_n-.5)*150+(f2-.5)*80+(f3-.5)*36;lean=165+.16*(h0-yy).clip(0,1000)+puff;wall=1/(1+np.exp(-(ex-lean)/14));fl=(xx*.9+np.where(xx<X,1,-1)*t*26)
    base=cv2.remap(im,(900+fl*1.1+300*(xx>X)).astype('f4')%(im.shape[1]-2),((yy-500)*1.0+300-t*30).astype('f4')%(im.shape[0]-2),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    ragged=740+puff*.8-50*np.exp(-((ex-330)/160)**2)+ex*.06;cl=wall*1/(1+np.exp(-(yy-ragged)/9))*(yy<h0);shade=(.62+.55*np.exp(-((ex-lean)/170).clip(0,None)))*(1-.25*((yy-700)/860).clip(0,1))
    o=o*(1-cl[...,None])+(base*.75+80+(f3-.5)[...,None]*34+(f2-.5)[...,None]*46)*(shade*.25+.82)[...,None]*cl[...,None]
    sea=(yy>=h0)[...,None];w=(yy-h0);ws=np.sin(xx*.05+w*.35+t*3)*9+np.sin(xx*.021-w*.2+t*2)*8+_n*26;o=np.where(sea,np.stack([118+ws-w*.16,82+ws-w*.13,36+ws*.8-w*.07],-1),o)
    k=ease(t/.7);pts=np.array([[x,560+190*k*np.exp(-((x-X)/190)**2)] for x in range(0,W+1,8)]);P=(pts*8).astype('i4');o=o.clip(0,255).astype('u1').copy()
    fill=o.copy();cv2.fillPoly(fill,[np.vstack([P,[[W*8,560*8],[0,560*8]]]).astype('i4')],(40,200,255),cv2.LINE_AA,3);o=cv2.addWeighted(fill,.85,o,.15,0) if k>.02 else o
    for c,z in (((20,22,28),13),((255,255,255),6)):cv2.polylines(o,[P],False,c,z,cv2.LINE_AA,3)
    o=o.astype('f4')
    if t>.5:
        for sg in (-1,1):
            for j,y in enumerate((1215,1100)):
                u=((t*.75+j*.4)%1);a=X+sg*(520-250*u);o=arrow(o,(a+sg*120,y),(a,y),(255,255,255),9,30)
    return o
def frames(f,n,step=1,_c={}):
    if f not in _c:
        v=cv2.VideoCapture(f);_c[f]=[]
        while len(_c[f])<n:
            ok,i=v.read()
            if not ok:break
            _c[f].append(i)
    return _c[f]
def cover(t,D):                                             # the shiny film runs out over the sea (both filmed), the waves under it lie down
    A=frames('src/empty.mp4',90);im=A[min(len(A)-1,int(t*30))];h,w=im.shape[:2];k=H/h;o=cv2.resize(im[:,w//2-304:w//2+304],(W,H),interpolation=cv2.INTER_CUBIC).astype('f4')
    B=frames('src/film.mp4',80);f=cv2.resize(B[min(len(B)-1,int(t*20))],(1080,570)).astype('f4');y0=H*.335
    z=(yy-y0).clip(1,None);u=((xx-540)*420/(z+160)+540).astype('f4')%1079;v=(560-170000/(z+300)).astype('f4')%569;F2=cv2.remap(f,u,v,cv2.INTER_LINEAR)
    d=np.sqrt(((xx-540)/1.5)**2+((yy-1500)/1.05)**2)+(_n-.5)*240;m=np.clip((1500*ease(t/D*.95)-d)/60,0,1)*np.clip((yy-y0)/130,0,1);flat=cv2.GaussianBlur(o,(0,0),14);g=F2.mean(2,keepdims=True);c=g+(F2-g)*.62
    return o*(1-m[...,None])+(flat*.62+c*.42)*m[...,None]
S=dict(ending=(ending,3.5),opener=(opener,2.1),bomb=(bomb,2.0),scale=(scale,2.6),many=(many,2.6),fallout=(fallout,2.3),cool=(cool,2.5),cut=(cut,3.4),cover=(cover,2.2))
if __name__=='__main__':
    n=sys.argv[1];f,D=S[n]
    if len(sys.argv)>2:cv2.imwrite(f'sheets/s_{n}.jpg',np.hstack([cv2.resize(f(float(t),D).clip(0,255).astype('u1'),(360,640),interpolation=cv2.INTER_AREA) for t in sys.argv[2].split(',')]));raise SystemExit
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-threads','2',n+'.mp4'],stdin=subprocess.PIPE)
    for i in range(int(round(D*F))):p.stdin.write(f(i/F,D).clip(0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();print(n,D)

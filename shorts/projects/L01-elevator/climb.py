"""The climb seen from outside: the cabin of ai_clips/cabin_2048.webp (generated) rises along its still cable.
climb.py near|far SECONDS [preview seconds ...]   ->  d_climb.mp4 or d_climbfar.mp4; with preview seconds t_near_1.jpg ... in the scratch folder.
near: sky and clouds of the same picture, the place behind the cabin filled from beside it.   far: a real NASA photo of the Earth (iss038e007550) behind a small cabin.
First: tools/matte.py ai_clips/cabin_2048.webp ai_clips/cabin_matte.png"""
import sys,cv2,numpy as np,subprocess,math
W,H=1920,1080;OUT='/tmp/claude-0/s/550954152888/scratchpad/'
a=cv2.imread('ai_clips/cabin_2048.webp').astype('f4');h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype('f4');CX=787.5       # CX = the rope
sm=lambda u:u*u*(3-2*u);blur=lambda i,s:cv2.GaussianBlur(i,(0,0),s)
def seam(dst,src,x0,x1,y0,y1,keep_left,soft=5.):
    """joins src to dst along the line of the least difference between x0 and x1 (rows y0..y1) -> mask of src"""
    d=np.abs(blur(dst,1.5)-blur(src,1.5)).sum(2)+2*np.abs(cv2.Sobel(dst.sum(2),-1,1,0)-cv2.Sobel(src.sum(2),-1,1,0))/8;d=d[y0:y1,x0:x1];n,m=d.shape;c=d.copy();b=np.zeros((n,m),int)
    for i in range(1,n):
        p=np.stack([np.r_[1e9,c[i-1,:-1]],c[i-1],np.r_[c[i-1,1:],1e9]]);k=p.argmin(0);b[i]=k-1;c[i]+=p.min(0)
    j=int(c[-1].argmin());path=np.zeros(n)
    for i in range(n-1,-1,-1):path[i]=j;j=min(m-1,max(0,j+b[i,j]))
    q=np.zeros((h,w),'f4');q[y0:y1]=(xx[y0:y1]>(path[:,None]+x0)) if keep_left else (xx[y0:y1]<(path[:,None]+x0));return cv2.GaussianBlur(q,(0,0),sigmaX=soft,sigmaY=1.),float(c[-1].min()/n)
_i=np.zeros((h,w),'u1');cv2.ellipse(_i,(1054,946),(62,30),0,0,360,255,-1);SRC=cv2.inpaint(a.round().astype('u1'),_i,5,cv2.INPAINT_TELEA).astype('f4')         # the source of the copies without its island, so that nobody sees it twice
def moved(d):return cv2.warpAffine(SRC,np.float32([[1,0,d],[0,1,0]]),(w,h),borderMode=cv2.BORDER_REFLECT)
def rowmean(im,x,b,n):
    """the mean of the columns x-b..x+b, smoothed over n rows"""
    k=im[:,x-b:x+b].mean(1);return np.stack([np.convolve(np.pad(k[:,c],n,'edge'),np.hanning(2*n+1)/np.hanning(2*n+1).sum(),'valid') for c in range(3)],1)
def level(src,dst,x,b=40,n=90,lim=12):
    """brightness of src brought to that of dst around the column x, only slowly from row to row"""
    return src+np.clip(rowmean(dst,x,b,n)-rowmean(src,x,b,n),-lim,lim)[:,None]
def plate():
    """the picture without the cabin and without the rope"""
    sky=np.repeat(np.stack([np.convolve(np.pad(a[:,980:2040,c].mean(1),12,'edge'),np.ones(25)/25,'valid') for c in range(3)],1)[:,None],w,1);top=np.clip((702-yy)/20+.5,0,1)[...,None]
    d=a.copy();x0,x1=770,806;u=sm(np.clip((xx-x0)/(x1-x0),0,1))[...,None];g=lambda f:cv2.remap(a,f.astype('f4'),yy,cv2.INTER_LINEAR);m=((yy>=955)&(xx>=x0)&(xx<=x1))[...,None]
    d=np.where(m,g(2*x0-xx)*(1-u)+g(2*x1-xx)*u,d);B=d.copy();best=[]                                                            # the rope below the cabin: both sides mirrored into each other
    Y0,Y1=660,1000;L=[];R=[]
    for sh in range(232,480,8):s=level(moved(sh),B,582);m,c=seam(B,s,566,622,Y0,Y1,True);L.append((c,sh,s,m))
    for sh in range(-520,-232,8):s=level(moved(sh),B,998);m,c=seam(B,s,956,1012,Y0,Y1,False);R.append((c,sh,s,m))
    L.sort(key=lambda b:b[0]);R.sort(key=lambda b:b[0])
    for l in L[:6]:
        for r in R[:6]:                                                                                                   # both copies meet in the middle at the same brightness
            D=np.clip((rowmean(l[2],792,60,90)-rowmean(r[2],792,60,90))/2,-16,16)[:,None];A=l[2]-D*sm(np.clip((xx-600)/192,0,1))[...,None];C=r[2]+D*sm(np.clip((984-xx)/192,0,1))[...,None];m,c=seam(A,C,700,884,Y0,Y1,True,9.);best.append((c+l[0]+r[0],(l[0],l[1],A,l[3]),(r[0],r[1],C,r[3]),m))
    _,l,r,m=min(best,key=lambda b:b[0]);print('from the left',l[1],'from the right',r[1]);m=m[...,None];s=l[2]*(1-m)+r[2]*m;k=(l[3]*r[3]*np.clip((Y1-yy)/46,0,1))[...,None]*(yy>=Y0)[...,None]
    d=B*(1-k)+s*k;return np.clip(d*(1-top)+sky*top,0,255)
def cabin():
    """the cabin alone: no colour of the old background at its edges"""
    m=cv2.imread('ai_clips/cabin_matte.png',-1)[...,3].astype('f4')/255;m[:,:600]=0;m[:,980:]=0;m[:385]=0;m[966:]=0
    f=(m>.93).astype('f4');k=cv2.erode(f,np.ones((3,3)));n=a*k[...,None]+0;g=k.copy()
    for s_ in (1.,2.,4.,9.):                                                                                                  # colours of the inside carried outwards
        q=blur(k,s_);c=blur(a*k[...,None],s_)/np.maximum(q,1e-4)[...,None];z=((g<=0)&(q>.02));n[z]=c[z];g[z]=1
    m=np.clip((m-.14)/.78,0,1);return n,m
def rope(X,Y,hw,tone,twist=1.):
    """coverage and colour of a straight steel rope; X = distance from its middle, light from the left"""
    s=np.clip(X/hw,-1,1);l=.42+.58*np.clip(np.cos(np.arcsin(s)+.55),0,1);p=.5+.5*np.cos((Y+X*1.5)*2*np.pi/7.4);v=tone*l*(1-.34*twist*p);return np.stack([v*1.01,v,v*.985],-1)
rg=np.random.default_rng(3)
def grain(f,k):n=cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype('f4'),(0,0),.7);return f+(n*k/n.std())[...,None]
uu,vv=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5);uu=uu.astype('f4');vv=vv.astype('f4')
def draw(t,s):
    """one moment; s = the scene"""
    z=s['z0']+(s['z1']-s['z0'])*sm(np.clip(t/s['T'],0,1))*1. if s.get('ease') else s['z0']+(s['z1']-s['z0'])*t/s['T'];p=s['w']/z/W;x0=s['cx']-s['sx']*W*p;y0=s['yh']-s['sy']*H*p;X=x0+uu*p;Y=y0+vv*p
    f=cv2.remap(s['bg'],X-.5+s['drift']*np.clip(Y-s['yh'],0,None)/(s['bg'].shape[0]-s['yh'])*(t/s['T']-.5),Y-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    d=X-s['cx'];c=(np.clip((s['hw']-np.abs(d))/p+.5,0,1)*min(1,2*s['hw']/p))[...,None];u=np.clip((Y-s['ya'])/(s['yb']-s['ya']),0,1);f=f*(1-c)+rope(d,Y*s['ty'],s['hw'],s['up']+(s['down']-s['up'])*u,s['tw'])*c
    dy=s['a']+(s['b']-s['a'])*t/s['T'];M=np.float32([[p/s['q'],0,(x0+.5*p-s['cx'])/s['q']+s['ax']-.5],[0,p/s['q'],(y0+.5*p-dy)/s['q']+s['ay']-.5]])
    g=cv2.warpAffine(s['cab'],M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderValue=0);return f*(1-g[...,3:])+g[...,:3]
def near(T):
    p=cv2.imread('ai_clips/cabin_plate.png').astype('f4');c,m=cabin();r=np.dstack([c*m[...,None],m])
    return dict(T=T,bg=p,cab=r,q=1.,ax=786.,ay=676.,cx=786.,w=2048.,sx=.3838,sy=.6076,yh=700.,z0=1.13,z1=1.035,drift=34.,hw=2.7,up=165.,down=92.,ya=430.,yb=760.,ty=1.,tw=1.,a=676+98.,b=676-204.)
def far(T):
    g=cv2.imread('nph/iss038e007550_orig.jpg').astype('f4');k=.62;g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);n=520;t=g[:14].mean((0,1));top=np.repeat(np.repeat(t[None,None],n,0),g.shape[1],1).astype('f4');u=np.clip((np.arange(g.shape[0])-0)/90.,0,1)[:,None,None];g=g*u+t*(1-u);l=(cv2.GaussianBlur(g[...,0],(0,0),3)>58).argmax(0);l=np.convolve(np.pad(l,40,'edge'),np.ones(81)/81,'valid');u=np.clip((np.arange(g.shape[0])[:,None]-l[None]+75)/60.,0,1)[...,None].astype('f4');g=g*u+t*(1-u);g=np.vstack([top,g])                     # spots of the lens in the black sky removed
    c,m=cabin();r=np.dstack([c*m[...,None],m]);r=cv2.warpAffine(r,np.float32([[-1,0,2*786.],[0,1,0]]),(w,h));e=.4;r=cv2.resize(r,None,fx=e,fy=e,interpolation=cv2.INTER_AREA)                              # mirrored: here the sun stands on the right
    yh=n+458*k;return dict(T=T,bg=g,cab=r,q=.72,ax=786*e,ay=676*e,cx=780.,w=2470.,sx=.30,sy=.40,yh=yh,z0=1.09,z1=1.,drift=16.,hw=1.9,up=205.,down=215.,ya=0.,yb=9999.,ty=.5,tw=.35,a=yh+190.,b=yh-10.)
def frame(t,s):
    f=sum(draw(t+j/24.*.5/3,s) for j in range(3))/3;return np.clip(grain(f,2.1),0,255).round().astype('u1')                      # half a frame of motion blur
if __name__=='__main__':
    import os
    if not os.path.exists('ai_clips/cabin_plate.png'):cv2.imwrite('ai_clips/cabin_plate.png',plate().round().astype('u1'))
    SC,LEN=sys.argv[1],float(sys.argv[2]);s=globals()[SC](LEN);T=sys.argv[3:]
    if T:
        for i,x in enumerate(T):cv2.imwrite(OUT+f't_{SC}_{i+1}.jpg',frame(float(x),s),[1,93])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','d_climb.mp4' if SC=='near' else 'd_climbfar.mp4'],stdin=subprocess.PIPE)
        for i in range(int(round(LEN*24))+3):p.stdin.write(frame(i/24,s).tobytes())
        p.stdin.close();p.wait()

"""Upright pictures out of wide real photos (nothing is invented, only plain sky, boards and rock are continued beyond the edge of the photo):
src/float_full.jpg  the two I-90 floating bridges, Seattle (Pexels 28374671), plain sky continued upwards
src/fjord.jpg       Hood Canal from space (NASA Landsat, GSFC_20171208_Archive_e000239), brighter
src/sign_full.jpg   the sign in the middle of the bridge in Iceland (josef knecht, CC BY 3.0), boards continued downwards
bridge.mp4          the whole bridge (josef knecht, CC BY 3.0): the camera draws back; above the photo the real sky of the clip Pexels 11980439; our line of 15 m      (plates.py bridge 0.2 1.5 = only pictures)"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
YEL=(255,214,64);WH=(255,255,255);rnd=np.random.default_rng(2)
def skyup(im,n,blur=60):                                            # n rows of plain sky above the picture: its own top edge, blurred, a little grain
    j=im[2:42].mean(0)[None];j=cv2.GaussianBlur(np.repeat(j,3,0),(0,0),blur,borderType=cv2.BORDER_REPLICATE)[:1];up=np.repeat(j,n,0);o=np.vstack([up,im]);k=np.clip((n+130-np.arange(len(o),dtype='f4'))/130,0,1)[:,None,None];k=k*k*(3-2*k)
    big=np.vstack([up,np.repeat(j,len(im),0)]);o=o*(1-k)+big*k;return o+rnd.normal(0,1.3,o.shape[:2]+(1,))*k
def stills():
    a=cv2.imread('src/px_28374671.jpg').astype('f4');z=.70;w=int(1620/z);x=int(5272*.497-w/2);a=cv2.resize(a[:,x:x+w],(1620,int(2962*z)),interpolation=cv2.INTER_AREA);o=skyup(a,2880-len(a));cv2.imwrite('src/float_full.jpg',np.clip(o,0,255).astype('u1'),[1,94])
    a=cv2.imread('src/GSFC_20171208_Archive_e000239_orig.jpg')[2620:7009,5600:8069].astype('f4');a=cv2.resize(a,(1620,2880),interpolation=cv2.INTER_AREA)/255
    g=a@np.array([.114,.587,.299],'f4');wat=np.clip((a[...,0]-a[...,1]*.90+.012)/.03,0,1)*np.clip((.30-g)/.05,0,1)*np.clip((g-.12)/.03,0,1);wat=cv2.GaussianBlur(cv2.morphologyEx(wat,cv2.MORPH_OPEN,np.ones((9,9),'u1')),(0,0),2.0)[...,None]
    b=np.clip(a**.80*1.18,0,1);m=b.mean(2,keepdims=True);b=np.clip(m+(b-m)*1.25,0,1);b=b*(1-.62*wat)+np.array([.46,.27,.10],'f4')*(.75+g[...,None]*1.1)*.62*wat*1.05;cv2.imwrite('src/fjord.jpg',(np.clip(b,0,1)*255).astype('u1'),[1,94])
    a=cv2.imread('src/iceland_sign_up.jpg').astype('f4');H,W=a.shape[:2];L,R=a[1712:2560,0:770],a[1712:2560,3040:3840];n=len(L);E=1500                                           # boards left and right of the sign
    mid=np.hstack([R[:,::-1],L,R])[:,:2150];low=np.zeros((E+150,W,3),'f4');full=lambda p:np.vstack([p,p[::-1]])[:E+150];low[:,820:2970]=full(mid)[:, :2150]
    o=np.vstack([a,np.zeros((E,W,3),'f4')]);edge=2412;o[edge:edge+E+148-0,820:2970]=low[:E+148,820:2970][:len(o)-edge]
    for x0,x1 in ((0,822),(2968,W)):                                # boards and posts at the sides: mirrored at the edge of the photo
        p=a[1712:2560,x0:x1];o[2560:2560+n,x0:x1]=p[::-1][:len(o)-2560];r=len(o)-2560-n
        if r>0:o[2560+n:,x0:x1]=p[:r]
    for x0,x1 in ((770,842),(2952,3040)):                           # the two posts go on below the sign
        p=a[2412:2556,x0:x1];q=np.vstack([p[::-1],p]*8)[:len(o)-2556];o[2556:,x0:x1]=q;o[edge:2556,x0:x1]=p
    sh=np.clip((np.arange(len(o),dtype='f4')-edge)/40,0,1)[:,None];o[edge:edge+46,842:2952]*=(.55+.45*np.arange(46,dtype='f4')/46)[:,None,None];o*=np.interp(np.arange(len(o)),(2400,2760,len(o)),(1,.86,.50)).astype('f4')[:,None,None]
    z=.462*1.5;w=int(1620/z);x=int(1902-w/2);o=cv2.resize(o[:,x:x+w],(1620,int(len(o)*z)),interpolation=cv2.INTER_AREA);t=int(146*1.5);o=np.vstack([cv2.GaussianBlur(o[:t][::-1],(0,0),7),o])[:2880];k=t;o[k-14:k+14]=cv2.GaussianBlur(o[k-40:k+40],(0,0),5)[26:54];cv2.imwrite('src/sign_full.jpg',np.clip(o,0,255).astype('u1'),[1,94]);print('stills')
def bridge(only=()):
    a=cv2.imread('src/iceland_bridge_up.jpg').astype('f4');H,W=a.shape[:2];p=cv2.resize(a[2030:2552,::-1],None,fx=2.0,fy=2.0,interpolation=cv2.INTER_CUBIC)[:,2100:2100+W];y0=2560-330;c=np.vstack([a,np.zeros((y0+len(p)-H,W,3),'f4')])      # nearer rock in front: the rock of the photo, turned round and larger
    e=np.arange(len(p),dtype='f4')[:,None]-(170+60*np.sin(np.arange(W)/190.)+38*np.sin(np.arange(W)/71.+1)+20*np.sin(np.arange(W)/29.))[None].astype('f4');e=np.clip(e/34+.5,0,1)[...,None];c[y0:]=c[y0:]*(1-e)+p*e;a=c;a*=np.interp(np.arange(len(a)),(2050,2560,len(a)),(1,.78,.45)).astype('f4')[:,None,None]
    sk=frames('icecoast.mp4');SH=900                      # rows of sky in the clip that hold no land; height of the added sky in photo pixels
    ref=a[0:260,300:3500].mean((0,1));T=int(round(68))
    def fr(t):
        q=ease((t+.05)/.95);z=.700*(.444/.700)**q*(1-.010*max(0,t-.9));bx,by=2020.,932.;sy=1040-40*q;im=np.zeros((1920,1080,3),'f4')
        A=np.float32([[z,0,540-bx*z],[0,z,sy-by*z]]);src=a;zz=z
        im=cv2.warpAffine(ah if z<.62 else a,np.float32([[z*(2 if z<.62 else 1),0,540-bx*z],[0,z*(2 if z<.62 else 1),sy-by*z]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        yt=sy-by*z                                                  # row of the photo's upper edge: above it the sky of the clip, slowly faded into the sky of the photo
        s=sk[min(len(sk)-1,int(t*24)+6)][:SH,:1500].astype('f4');k=.83*(z/.444)**.5;s=cv2.warpAffine(s,np.float32([[k,0,540-760*k-22*t],[0,k,yt+225*z/.444-SH*k]]),(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)       # the left part of the clip, no land in it
        lo=cv2.GaussianBlur(im[max(0,int(yt)+4):max(8,int(yt)+90)].mean(0)[None].repeat(3,0),(0,0),120,borderType=cv2.BORDER_REPLICATE)[:1];ls=cv2.GaussianBlur(s,(0,0),70,borderType=cv2.BORDER_REPLICATE)
        up=np.clip((yt+40-np.arange(1920,dtype='f4'))/(700),0,1)[:,None,None];s=(s-ls)*1.05+ls*.35+(lo*(1-.42*up))*.65
        w=np.clip((yt+215*z/.444-np.arange(1920,dtype='f4'))/(205*z/.444),0,1)[:,None,None];w=w*w*(3-2*w);im=im*(1-w)+s*w
        X=lambda c:540+(c-bx)*z;Y=lambda r:sy+(r-by)*z;h=ease((t-.30)/.55);yl=Y(818)-44;xm=(X(1053)+X(2988))/2;c=tuple(float(v) for v in YEL[::-1])
        if h>0:
            x0,x1=xm+(X(1053)-xm)*h,xm+(X(2988)-xm)*h
            for col,wd in (((10.,12.,16.),16),(c,8)):
                cv2.line(im,(int(x0*16),int(yl*16)),(int(x1*16),int(yl*16)),col,wd,cv2.LINE_AA,4)
                for xx in (x0,x1):cv2.line(im,(int(xx*16),int((yl-24)*16)),(int(xx*16),int((yl+24)*16)),col,wd,cv2.LINE_AA,4)
            C.paste(im,C.text_layer((('15 m',YEL),),200,800,640),540,yl-118,.82+.18*C.back(min(1,(t-.30)/.24)),min(1,(t-.30)/.12))
        return im
    ah=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    if only:
        for t in only:cv2.imwrite(f'bridge_{t:.2f}.jpg',np.clip(fr(t),0,255).astype('u1'),[1,92])
    else:
        v=Out('bridge.mp4')
        for n in range(T):v.add(fr(n/24))
        v.end();print('bridge.mp4')
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='bridge':bridge([float(x) for x in sys.argv[2:]])
    else:stills()

"""Only one thing in a photo moves, everything else stays where it is: the thing is cut out as a layer, the place behind it is filled in, the ground, the houses and the water stay in front.
Use it from a small script next to the photo, see projects/09-mountain/sink.py (a rock sinks into the sea) and squash.py (a tower sinks behind its own foot, the foot spreads):
  im = load(photo); M = mask of the thing; F = mask of all that stays in front; P = plate(im, M | F); render('clip.mp4', im, M, F, P, inverse_map, seconds)
cut: the exact outline of a thing from a rough polygon; load: the photo as 1080x1920; line: a polyline in 0..1 as y for every column; top: first dark row of a column; soft: a mask with a soft edge
plate: what is behind the layer, both sides of the picture mirrored inwards row by row (pad = how far around the layer the old picture is not trusted)
render: inv(x, y, t) says where the layer takes its pixel from; sway = (k, mask) lets water or leaves move; preview = [frames] writes t4.jpg instead of the clip"""
import os,sys,cv2,numpy as np,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from compose import wind
W,H=1080,1920
def load(f):
    im=cv2.imread(f);s=max(W/im.shape[1],H/im.shape[0]);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);x=(im.shape[1]-W)//2;return im[:H,x:x+W]
def line(P):                                                # polyline in 0..1 -> y for every column
    P=np.array(P,'f4');return np.interp(np.arange(W)/W,P[:,0],P[:,1])*H
def top(dark,y0,run=14):                                    # first row of the rock in every column
    k=cv2.erode(dark,np.ones((run,1),'u1'),anchor=(0,0));t=np.where(k.any(0),k.argmax(0),H).astype('f4');return np.maximum(t,y0)
def soft(m,s=1.2): return cv2.GaussianBlur(m.astype('f4'),(0,0),s)[...,None]
def plate(im,M,grain=1.5,flat=0,pad=25):                            # what is behind the layer: both sides of the picture, mirrored inwards row by row
    P=im.astype('f4').copy();m=cv2.dilate(M.astype('u1'),np.ones((9,pad),'u1'))
    for y in range(H):
        xs=np.where(m[y])[0]
        if not len(xs):continue
        a,b=xs[0],xs[-1];n=b-a+1;L=im[y,:a].astype('f4') if a>20 else None;R=im[y,b+1:].astype('f4') if W-b>20 else None
        if L is None and R is None:P[y,a:b+1]=P[y-1,a:b+1];continue
        idx=np.arange(n);tl=L[len(L)-1-np.abs((idx+len(L))%(2*len(L))-len(L)).clip(0,len(L)-1)] if L is not None else None;tr=R[np.abs((n-1-idx+len(R))%(2*len(R))-len(R)).clip(0,len(R)-1)] if R is not None else None
        w=np.clip(1-idx/n,0,1)[:,None];w=w*w*(3-2*w);P[y,a:b+1]=tl if tr is None else tr if tl is None else tl*w+tr*(1-w)
    B=cv2.GaussianBlur(P,(0,0),sigmaX=26,sigmaY=5) if flat else cv2.GaussianBlur(P,(0,0),sigmaX=9,sigmaY=3);q=soft(m,6);P=P*(1-q)+B*q+np.random.default_rng(2).normal(0,grain,(H,W,1))*q;return P
def cut(im,polys,out=16,inn=22,it=6):                       # exact outline of a thing from a rough polygon (0..1 of the frame): outside +out px is surely background, inside -inn px surely the thing
    q=np.zeros((H,W),'u1')
    for L in polys:cv2.fillPoly(q,[np.round(np.array(L,'f4')*(W,H)).astype('i4')],1)
    k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1));big=cv2.dilate(q,k(out));core=cv2.erode(q,k(inn));m=np.full((H,W),cv2.GC_BGD,'u1');m[big>0]=cv2.GC_PR_BGD;m[q>0]=cv2.GC_PR_FGD;m[core>0]=cv2.GC_FGD
    y,x=np.where(big);y0,y1,x0,x1=max(0,y.min()-90),min(H,y.max()+90),max(0,x.min()-90),min(W,x.max()+90);c=m[y0:y1,x0:x1].copy();cv2.grabCut(im[y0:y1,x0:x1].copy(),c,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK)
    r=np.zeros((H,W),'u1');r[y0:y1,x0:x1]=(c==1)|(c==3);r=cv2.morphologyEx(r,cv2.MORPH_OPEN,k(1));n,l,st,_=cv2.connectedComponentsWithStats(r);return np.isin(l,[i for i in range(1,n) if st[i,4]>.02*st[1:,4].max()]) if n>1 else r>0
def render(out,im,M,F,P,inv,sec,sway=None,over=None,preview=()):
    gx,gy=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'));A=np.dstack([im.astype('f4')*soft(M,.9),soft(M,.9)]);Fs=soft(F,1.1);p=None;keep=[]
    if not preview:p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for n in range(int(round(sec*24))+2):
        t=n/24
        if preview and n not in preview:continue
        sx,sy=inv(gx,gy,t);a=cv2.remap(A,sx.astype('f4'),sy.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);o=P*(1-a[...,3:])+a[...,:3];fr=im.astype('f4')
        if sway is not None:
            dx,dy=wind(W,H,t,sway[0]);fr=cv2.remap(im,(gx-dx*sway[1]).astype('f4'),(gy-dy*sway[1]).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101).astype('f4')
        if over:o=over(o,t)
        o=np.clip(o*(1-Fs)+fr*Fs,0,255).astype('u1')
        if p:p.stdin.write(o.tobytes())
        else:keep.append(cv2.resize(o,(405,720),interpolation=cv2.INTER_AREA))
    if p:p.stdin.close();p.wait()
    else:cv2.imwrite('t4.jpg',np.hstack(keep),[1,88])

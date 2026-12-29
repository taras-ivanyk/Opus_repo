"""the real ant as a cut-out for our own scenes.  ant(f) -> BGRA float crop 1280x700, alpha 0..1; f = 126..185, fractions are in-between frames (optical flow)
far legs stand on the ground, the edge has no colour of the old background, highlights are less blue for the evening"""
import cv2,numpy as np,glob,os
_c={};_e={};_f={};yy,xx=np.mgrid[0:700,0:1280].astype('f4')
def _g(a,s):return cv2.GaussianBlur(a,(0,0),s)
def seg(L,p,q,w0,w1,c):                                      # a thin leg part, thicker at the top
    v=np.array(q,'f4')-p;l=np.hypot(*v);u=np.clip(((xx-p[0])*v[0]+(yy-p[1])*v[1])/l/l,0,1);d=np.hypot(xx-p[0]-u*v[0],yy-p[1]-u*v[1]);r=w0+(w1-w0)*u;a=np.clip((r-d)/1.6+.5,0,1);col=np.array(c,'f4')*(1+.55*np.clip(1-((xx-p[0]-u*v[0])/np.maximum(r,1)+.3)**2*3,0,1)[...,None]);L[...,:3]=L[...,:3]*(1-a[...,None])+col*a[...,None];L[...,3]=np.maximum(L[...,3],a*255)
def clean(i):                                                # premultiplied, thick parts lose 3 px of their edge, the next pixels take their colour from inside
    if i in _e:return _e[i]
    x=cv2.imread(f'real/{i:03d}.png',-1).astype('f4');a=x[...,3]/255;c=x[...,:3];b1=(a>.5).astype('u1');el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1));bd=cv2.morphologyEx(b1,cv2.MORPH_OPEN,el(13));n,l,st,_=cv2.connectedComponentsWithStats(bd);bd=np.isin(l,[q for q in range(1,n) if st[q,4]>3000]).astype('u1');er=np.clip((_g(bd.astype('f4'),1.8)-.74)/.22,0,1);tm=_g(cv2.dilate(cv2.morphologyEx(b1&(1-cv2.erode(bd,el(4))),cv2.MORPH_OPEN,el(1)),el(1)).astype('f4'),1.);sm=np.clip((_g(a,.8)-.30)/.30,0,1);ring=np.clip(_g(cv2.dilate(bd,el(2)).astype('f4'),1.)*1.,0,1);loose=cv2.dilate(cv2.morphologyEx(b1&(1-cv2.dilate(bd,el(3))),cv2.MORPH_OPEN,el(1)),el(11)).astype('f4');loose=_g(loose,1.5);a2=np.maximum(er,sm*np.clip(tm*1.2,0,1)*np.maximum(1-ring,loose));th=ring;core=np.clip((_g(a,4.)-.93)/.05,0,1)+1e-5;ci=_g(c*core[...,None],5)/_g(core,5)[...,None];ed=(1-np.clip((_g(a,5.)-.86)/.12,0,1))*th;c=c*(1-ed[...,None]*.9)+ci*ed[...,None]*.9
    g=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])*.93);c[...,1]=c[...,1]*.15+g*.85;m=c.max(2,keepdims=True);hi=np.clip((m-60)/90,0,1);c=c*np.array([.80,.93,1.02],'f4')*(1-hi)+(c.mean(2,keepdims=True)*np.array([.86,.98,1.10],'f4'))*hi
    k=np.clip((xx-878)/14,0,1)*(1-th);c=c*(1-k+k*np.minimum(1,42/np.maximum(c.max(2),1)))[...,None];_e[i]=np.dstack([c*a2[...,None],a2]).astype('f4');return _e[i]
def raw(f):                                                  # in-between frames
    i=int(np.floor(f));u=f-i;i=min(185,max(126,i));j=min(185,i+1);A=clean(i)
    if u<.02 or i==j:return A.copy()
    B=clean(j)
    if (i,j) not in _f:
        g=lambda X:np.clip(X[...,:3].mean(2)*1.6+(1-X[...,3])*190,0,255).astype('u1');D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);_f[i,j]=(D.calc(g(A),g(B),None),D.calc(g(B),g(A),None))
        if len(_f)>6:_f.pop(next(iter(_f)))
    p,q=_f[i,j];a=cv2.remap(A,xx-p[...,0]*u,yy-p[...,1]*u,cv2.INTER_LINEAR);b=cv2.remap(B,xx-q[...,0]*(1-u),yy-q[...,1]*(1-u),cv2.INTER_LINEAR);w=np.clip((xx-866)/14,0,1)[...,None];s_=float(u>.5);return a*((1-u)*(1-w)+(1-s_)*w)+b*(u*(1-w)+s_*w)
def ant(f,far=True):
    A=raw(f);a=A[...,3];c=A[...,:3]/np.maximum(a,1e-3)[...,None];al=a*255;xl=140+float(np.where(al[232:246,140:].mean(0)>128)[0][0]);d_=np.clip((158-f)/22,0,1)          # xl = left end of the abdomen
    leg=cv2.fillPoly(np.zeros((700,1280),'u1'),[np.int32([(20,262),(20,225),(120,135),(300,82),(362,92),(362,140),(300,152),(200,200),(110,268)])],1).astype('f4')*np.clip((335-xx)/14,0,1)*np.clip((np.interp(xx[0]-xl,[-60,0,9,28,62,95,130,200],[300,236,199,171,138+13*d_,124+10*d_,119+3*d_,117])[None]-yy)/3+.5,0,1);lA=al*leg;al=al*(1-leg)
    back=np.zeros((700,1280,4),'f4')
    if far:                                                  # hind leg turned down, two others get their lower half, it starts where the real one ends
        M=cv2.getRotationMatrix2D((330,118),37,1);r=cv2.warpAffine(np.dstack([c*(lA/255)[...,None],lA]).astype('f4'),M,(1280,700),flags=cv2.INTER_LINEAR);back[...,:3]=r[...,:3]/np.maximum(r[...,3:]/255,1e-3);back[...,3]=r[...,3]
        w=al[270:345,668:770]>110;n,l,st,_=cv2.connectedComponentsWithStats(w.astype('u1'));ys,xs=np.where(w);x0,y0=(668+float(xs[ys>=ys.max()-3].mean()),270+float(ys.max())) if len(ys) else (716.,316.);seg(back,(x0,y0-6),(x0+30,404),7,3.2,(17,16,22));seg(back,(449,300),(434,398),8,3.2,(17,16,22))
    A_=al[...,None]/255;B=back[...,3:]/255;out=np.zeros((700,1280,4),'f4');out[...,3:]=A_+B*(1-A_);out[...,:3]=(c*A_+back[...,:3].clip(0,255)*B*(1-A_))/np.maximum(out[...,3:],1e-3);return out
if __name__=='__main__':
    o=[]
    for f in(140,147.5,160.3,176):
        x=ant(f);A=x[...,3:];o.append((x[...,:3]*A+np.array([210,215,225],'f4')*(1-A)).clip(0,255).astype('u1')[60:480,20:1240])
    cv2.imwrite('t1.jpg',np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]),[1,88])

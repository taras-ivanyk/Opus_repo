"""draws the simulated shell with the steel of the photo: a mirror-like ball shows for every direction of its surface what it reflects, so the photo of the smooth ball gives the colour of any dent."""
import cv2,numpy as np
from shell import ico
class Shell:
    def __init__(s,f,mat,C,R,fine=6):
        z=np.load(f);s.X=z['X'].astype('f4');V5,_=ico(5);V6,F6=ico(fine);s.F=F6;s.n5=len(V5);s.mat=mat;s.C=C;s.R=R
        from shell import edges
        # points of the finer net: the old ones first, then the middles of the old edges in the order ico() made them
        _,F5=ico(5);E=np.sort(np.concatenate([F5[:,[0,1]],F5[:,[1,2]],F5[:,[2,0]]]),1);s.U=np.unique(E,axis=0);e=np.sort(np.concatenate([F6[:,[0,1]],F6[:,[1,2]],F6[:,[2,0]]]),1);s.E6=np.unique(e,axis=0);s.deg=np.bincount(s.E6.ravel(),minlength=len(V6)).astype('f4')[:,None]
    def lap(s,P):a,b=s.E6[:,0],s.E6[:,1];S=np.stack([np.bincount(a,P[b,j],len(P))+np.bincount(b,P[a,j],len(P)) for j in range(3)],1)/s.deg;return S-P
    def lap3(s,P):a,b=s.E6[:,0],s.E6[:,1];return ((np.bincount(a,P[b,0],len(P))+np.bincount(b,P[a,0],len(P)))[:,None]/s.deg)-P
    def mesh(s,k):
        k=np.clip(k,0,len(s.X)-1.001);i=int(k);u=k-i;P=s.X[i]*(1-u)+s.X[i+1]*u;P=np.concatenate([P,P[s.U].mean(1)])
        for _ in range(2):P=P+.55*s.lap(P)
        return P
    def draw(s,k,size=900,ss=2,rot=None):                    # premultiplied BGRA picture size x size, the ball of radius R in its middle
        P=s.mesh(k);P=P if rot is None else P@rot.T;F=s.F;n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.stack([np.bincount(F.ravel(),np.repeat(n[:,j],3),len(P)) for j in range(3)],1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;cv=(s.lap(P)*N).sum(1);cv=np.clip(cv*230,-1,1.6)[:,None]
        for _ in range(3):N=N+.6*s.lap(N);cv=cv+.6*s.lap3(cv)
        N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;cv=cv[:,0]                # >0 = hollow
        xy=N[:,:2]/np.maximum(1,np.linalg.norm(N[:,:2],axis=1)[:,None]/.965)*.965;r=np.linalg.norm(P,axis=1);sh=np.clip(1-.42*np.maximum(0,cv)+.16*np.maximum(0,-cv),.30,1.25)*np.clip(.50+.55*r,.55,1.05);A=np.c_[xy,sh].astype('f4')
        S=size*ss;p=np.c_[P[:,0],-P[:,1]]*s.R*ss+S/2;fr=n[:,2]>0;F=F[fr];z=P[F,2].mean(1);o=np.argsort(z);F=F[o];pt=np.int32(np.round(p[F]*8));fc=A[F].mean(1);im=np.zeros((S,S,3),'f4');m=np.zeros((S,S),'u1')
        for t,c in zip(pt,fc.tolist()):cv2.fillConvexPoly(im,t,c,cv2.LINE_8,3)
        for t in pt:cv2.fillConvexPoly(m,t,255,cv2.LINE_8,3)
        # the direction of the surface is smoothed from pixel to pixel (folds stay sharp), and only then the photo is asked for the colour: no triangle shows
        e=float(np.linalg.norm(P[s.E6[:,0]]-P[s.E6[:,1]],axis=1).mean()*s.R*ss);w=(m>0).astype('f4');g=lambda a,q:cv2.GaussianBlur(a,(0,0),q);k0=g(w,3*e)+1e-4;im=im*w[...,None]+(g(im,3*e)/k0[...,None])*(1-w[...,None]);d=int(2*round(1.5*e)+1)
        im=cv2.bilateralFilter(im,d,.32,.8*e);im=g(im,.28*e);u=s.R*im[...,0]+s.C[0];v=s.C[1]-s.R*im[...,1];c=cv2.remap(s.mat,u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*im[...,2:]
        a=cv2.resize(m.astype('f4')/255,(size,size),interpolation=cv2.INTER_AREA);c=cv2.resize(c*w[...,None],(size,size),interpolation=cv2.INTER_AREA);return np.dstack([c,a]).astype('f4')

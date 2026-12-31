"""The North Atlantic from space (one frame of the NASA animation GSFC_20180801_Greenland_m13025_Hotspot, public domain) with our own line: the shortest way from Newfoundland (Cape Spear) to Ireland (Slea Head), 3,000 km.
The position of the camera is worked out from ten capes, so the line lies where it belongs. The film ends at 33 degrees north: below that the picture fades to dark. -> globe.mp4;  globe.py 0.9 = one picture"""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import *
import compose as C
N=35;YEL=(255,214,64)
c=cv2.VideoCapture('plates.mp4');c.set(cv2.CAP_PROP_POS_MSEC,9880);im0=c.read()[1]
# capes: latitude, longitude, column and row in the frame of second 9.9
K=np.array([(59.77,-43.92,1214,1147),(63.80,-22.72,1644,1035),(50.07,-5.72,2061,1576),(42.88,-9.27,2006,1858),(57.98,7.05,2244,1196),(52.10,-10.47,1928,1511),(46.66,-53.07,807,1557),(48.38,-4.80,2096,1633),(60.39,-64.45,894,983)],'f8')
def xyz(la,lo):la,lo=np.radians(la),np.radians(lo);return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
def proj(p,V):                                                     # camera above (la,lo), rolled, at distance d (earth radii), focal length f, looking at a point e above the centre
    la,lo,ro,d,f,e=p[0],p[1],p[2],p[3],p[4],p[5];z=xyz(la,lo);x=np.array([-np.sin(np.radians(lo)),np.cos(np.radians(lo)),0.]);y=np.cross(z,x);X,Y,Z=V@x,V@y,V@z;c_,s_=np.cos(ro),np.sin(ro);X,Y=X*c_-Y*s_,X*s_+Y*c_
    zz=d-Z;Yc=Y;c2,s2=np.cos(e),np.sin(e);Y2=Yc*c2-zz*s2;Z2=Yc*s2+zz*c2;return np.stack([1707+f*X/Z2,960-f*Y2/Z2],-1),Z
V=xyz(K[:,0],K[:,1]);best=None
for d0 in (3.,6.):
    p=np.array([55.,-15.,0.,d0,1000*d0,0.05]);lam=1.
    res=lambda p:(proj(p,V)[0]-K[:,2:]).ravel()
    r=res(p)
    for _ in range(400):
        J=np.stack([(res(p+h)-r)/h.sum() for h in np.diag([1e-4,1e-4,1e-6,1e-5,1e-2,1e-6])],1);A=J.T@J;q=p-np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-9),J.T@r);r2=res(q)
        if (r2**2).sum()<(r**2).sum():p,r,lam=q,r2,lam*.4
        else:lam*=3
    if best is None or (r**2).sum()<(best[1]**2).sum():best=(p,r)
P,r=best;print('camera',np.round(P,3),'mean error',round(float(np.hypot(*r.reshape(-1,2).T).mean()),1),'pixels')
a,b=xyz(47.52,-52.62),xyz(52.10,-10.47);w=np.arccos(a@b);u=np.linspace(0,1,160)[:,None];G=(np.sin((1-u)*w)*a+np.sin(u*w)*b)/np.sin(w);print('distance',round(6371*w),'km');L=proj(P,G)[0];print('ends',L[0].round(),L[-1].round(),'middle',L[80].round())
S=1.6;src=cv2.resize(im0,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);src=cv2.addWeighted(src,1.35,cv2.GaussianBlur(src,(0,0),1.6),-.35,0)
oc=src[int(1575*S):].astype('f4');src=src.astype('f4');e=cv2.GaussianBlur(src[-60:],(0,0),25,borderType=cv2.BORDER_REPLICATE).mean(0);sea=np.median(e[int(1000*S):int(1800*S)],0);e=cv2.GaussianBlur(np.minimum(e,sea*1.25)[None].repeat(3,0),(0,0),260,borderType=cv2.BORDER_REPLICATE)[1];n=3*len(oc);u=np.clip(np.arange(n,dtype='f4')/110,0,1)[:,None,None];m=np.vstack([oc[::-1],oc,oc[::-1]]);src=np.vstack([src,m*(1-u)+e[None]*u])*1.24;src=np.where(src>176,176+(src-176)*.22,src)              # open sea only, mirrored; the ice is not brighter than the text;HB=int(1920*S)
def frame(t):
    z=.735*(1+.035*t/(N/24));cx,cy=(L[0]+L[-1])/2;sy=1120;A=np.float32([[z/S,0,540-cx*z],[0,z/S,sy-cy*z]]);im=cv2.warpAffine(src,A,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT)
    yb=sy+(1920-cy)*z;yy=np.arange(1920,dtype='f4')[:,None,None];k=np.clip((yy-(yb-170))/430,0,1);k=k*k*(3-2*k);im=im*(1-.93*k);im=255*np.clip(im/255*1.12,0,1)
    q=ease((t-.06)/.92);n=max(2,int(1+159*q));T=L[:n]*[1,1];T=np.stack([540+(T[:,0]-cx)*z,sy+(T[:,1]-cy)*z],1);pts=[np.round(T*16).astype('i4')]
    glow=np.zeros((1920,1080),'f4');cv2.polylines(glow,pts,False,1.,22,cv2.LINE_AA,4);glow=cv2.GaussianBlur(glow,(0,0),11)[...,None];im=im*(1-.55*glow)+np.array([30,120,170],'f4')*glow*.55
    cv2.polylines(im,pts,False,(20.,16.,10.),16,cv2.LINE_AA,4);cv2.polylines(im,pts,False,tuple(float(v) for v in YEL[::-1]),9,cv2.LINE_AA,4)
    for e,al in ((T[0],1.),(T[-1],1. if q>=.995 else 0)):
        if al:cv2.circle(im,(int(e[0]*16),int(e[1]*16)),17*16,(20.,16.,10.),-1,cv2.LINE_AA,4);cv2.circle(im,(int(e[0]*16),int(e[1]*16)),13*16,tuple(float(v) for v in YEL[::-1]),-1,cv2.LINE_AA,4)
    if q<.995:cv2.circle(im,(int(T[-1][0]*16),int(T[-1][1]*16)),8*16,(255.,255.,255.),-1,cv2.LINE_AA,4)
    a=ease((t-.62)/.2);C.paste(im,C.text_layer((('CANADA',(255,255,255)),),60,800,400),T[0][0]+56,T[0][1]+64,1,ease((t-.05)/.2));C.paste(im,C.text_layer((('IRELAND',(255,255,255)),),60,800,400),540+(L[-1][0]-cx)*z-34,sy+(L[-1][1]-cy)*z+64,1,a)
    return im
if len(sys.argv)>1:
    for t in sys.argv[1:]:cv2.imwrite(f'globe_{float(t):.2f}.jpg',np.clip(frame(float(t)),0,255).astype('u1'),[1,92])
else:
    v=Out('globe.mp4')
    for n in range(N):v.add(frame(n/24))
    v.end();print('globe.mp4')

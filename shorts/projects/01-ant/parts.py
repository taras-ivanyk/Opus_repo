"""the ant with the parts of a real elephant (end.mp4, front view, whole feet).  hybrid(f, K=thickness of the legs 0..1, drop=how far the body hangs down, ear=0..1, flap=-1..1, heave=breathing, dx=lean of the legs) -> BGRA crop 1280x700 like giant.ant;  FOOT = the line of the feet for stand()"""
import cv2,numpy as np
from giant import xx,yy,ant
_x=cv2.imread('ele2/040.png',-1).astype('f4');_h=_x.shape
def _sm(P,n=9):                                              # smooth closed curve through the points
    P=np.array(P,'f4');k=len(P);t=np.linspace(0,1,n,endpoint=False)[:,None];o=[]
    for i in range(k):
        a,b,c,d=P[i-1],P[i],P[(i+1)%k],P[(i+2)%k];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.concatenate(o)
def _mask(P,s=1.):
    m=np.zeros(_h[:2],'u1');cv2.fillPoly(m,[np.round(_sm(P)*16).astype('i4')],255,cv2.LINE_AA,4);return cv2.GaussianBlur(m.astype('f4')/255,(0,0),s)
def _lift(c,g,w):                                            # light into the deep shadow of noon, warmer
    c=255*(np.clip(c,0,255)/255)**g;return c*np.array(w,'f4')
_a=_x[...,3]/255;_m=_mask([(250,640),(330,632),(402,640),(398,800),(388,900),(385,1000),(390,1080),(391,1160),(383,1200),(388,1255),(378,1290),(330,1299),(250,1290),(207,1266),(188,1240),(216,1200),(249,1160),(262,1090),(268,1040),(262,950),(251,850),(246,740)])
_v=np.clip((np.arange(_h[0])-640)/64,0,1)[:,None];_m=_m*(_v*_v*(3-2*_v))*np.maximum(_a,(xx[:1]*0+1)[0,0]*0+(_a>.3));_c=_lift(_x[...,:3],.80,(.96,1.0,1.06))
_c=_c*(1.24-.52*np.clip((xx[:1,:950]-248)/140,0,1))[...,None];_c=_c+(_c-cv2.GaussianBlur(_c,(0,0),7))*.8;LEG=np.dstack([np.clip(_c,0,255)*_m[...,None],_m])[640:1304,176:410]
_e=_mask([(352,66),(300,51),(215,56),(150,81),(100,121),(62,166),(41,216),(29,264),(6,344),(21,384),(56,414),(86,431),(120,452),(160,474),(205,499),(250,509),(300,498),(338,452),(356,380),(362,300),(352,226),(334,150),(338,95)],1.1);_e*=np.clip((_a-.35)/.4,0,1)
_ce=_lift(_x[...,:3],.86,(.98,1.0,1.04));EAR=np.dstack([_ce*_e[...,None],_e])[40:520,0:370]
def _put(O,L,M):l=cv2.warpAffine(L,np.float32(M),(1280,700),flags=cv2.INTER_LINEAR);return O*(1-l[...,3:])+l
def _bl(L,s):return cv2.GaussianBlur(L,(0,0),max(.01,.42/s-.4)) if s<.6 else L
def body(f):
    A=ant(f,far=False);a=A[...,3]
    def band(P,r):
        d=np.full((700,1280),1e9,'f4')
        for p,q in zip(P,P[1:]):
            v=np.array(q,'f4')-p;u=np.clip(((xx-p[0])*v[0]+(yy-p[1])*v[1])/(v@v),0,1);d=np.minimum(d,np.hypot(xx-p[0]-u*v[0],yy-p[1]-u*v[1]))
        return d<r
    rm=(band([(262,306),(195,390),(100,445)],22)|((xx<330)&(yy>304))|((xx>=480)&(xx<604)&(yy>280+15*np.cos(np.clip((xx-548)/62,-1,1)*np.pi/2)))|band([(744,252),(764,274),(812,342),(864,410),(918,444)],21)|((xx>835)&(yy>392)&(xx<960))|((xx>414)&(xx<484)&(yy>300+13*np.cos(np.clip((xx-449)/35,-1,1)*np.pi/2)))|((xx>680)&(xx<760)&(yy>288)))
    ar=np.zeros((700,1280),'u1');cv2.fillPoly(ar,[np.int32([(462,60),(530,60),(524,170),(508,200),(484,206)])],1);rm|=ar>0;a=a*(1-cv2.GaussianBlur(rm.astype('f4'),(0,0),1.1))
    n,l,st,_=cv2.connectedComponentsWithStats((a>.4).astype('u1'));k=l==1+st[1:,4].argmax();a=a*cv2.GaussianBlur(cv2.dilate(k.astype('u1'),np.ones((7,7),'u1')).astype('f4'),(0,0),1)
    k=(band([(424,172),(350,232),(272,294)],15)&(a>.5)).astype('u1');c=cv2.inpaint(np.clip(A[...,:3],0,255).astype('u1'),k*255,6,cv2.INPAINT_TELEA).astype('f4');w_=(a>.6).astype('f4');cb=cv2.GaussianBlur(c*w_[...,None],(0,0),17)/(cv2.GaussianBlur(w_,(0,0),17)[...,None]+1e-3);c=c*.35+cb*.65;q=cv2.GaussianBlur(cv2.dilate(k,np.ones((9,9),'u1')).astype('f4'),(0,0),6)[...,None];return np.dstack([(A[...,:3]*(1-q)+c*q)*a[...,None],a]).astype('f4')
NEAR=[(352,226,482,1.0,1),(556,214,540,1.12,1),(668,206,494,1.0,1)];FAR=[(262,226,444,.80,1),(456,226,446,.80,1),(612,222,448,.80,1)]
FOOT=(np.arange(0,1280,4.),np.array([min(((abs(x-p[0]),p[2]) for p in NEAR+FAR))[1] for x in np.arange(0,1280,4.)],'f4'))
_b={}
def hybrid(f,K=1,drop=0,ear=0,flap=0,heave=0,dark=1.,lean=0):
    k=round(f*4)/4
    if k not in _b:
        if len(_b)>8:_b.pop(next(iter(_b)))
        _b[k]=body(k)
    B=_b[k]
    if heave:                                                # the chest swells around its middle
        w=np.exp(-((xx-600)/150)**2-((yy-215)/120)**2)+.8*np.exp(-((xx-335)/150)**2-((yy-212)/110)**2);B=cv2.remap(B,(xx-(xx-600)*.10*heave*w/(1+np.exp(-(xx-500)/9))).astype('f4'),(yy-(yy-215)*.16*heave*w).astype('f4'),cv2.INTER_LINEAR)
    O=np.zeros((700,1280,4),'f4')
    def legs(S,O,d):
        h,w=LEG.shape[:2]
        for x,top,foot,wd,mi in S:
            s=.40*wd;sy=max(.03,foot-top-drop)/h;sx=s*(.18+.82*K);bx=(150 if mi>0 else w-150)*sx;L=LEG if mi>0 else LEG[:,::-1];O=_put(O,_bl(L,s)*np.array([d]*3+[1],'f4')*min(1,K*4),[[sx,lean*.12*(1 if d>.8 else .7),x-bx-lean*.12*(foot-top)],[0,sy,top+drop]])
        return O
    def ears(O,near):
        h,w=EAR.shape[:2];s=.60*ear*(1 if near else .78);bx,by=(806,150+drop) if near else (828,166+drop);g=1-.34*max(0,flap) if near else 1-.30*max(0,-flap);g*=1. if near else .80;return _put(O,_bl(EAR,max(s,.02))*np.array([(1.05 if near else .62)*dark]*3+[1],'f4'),[[s*g,-.10*s*flap,bx-356*s*g+.10*s*flap*180],[.05*s*flap,s,by-190*s]])
    if K>0:O=legs(FAR,O,.62*dark)
    if ear>0:O=ears(O,False)
    if K>0:O=legs(NEAR,O,1.*dark)                            # all legs come out from under the body
    O=_put(O,B,[[1,0,0],[0,1,drop]])
    if ear>0:                                                # soft shadow of the near ear on the head
        sh=np.exp(-(((xx-(812))/26)**2+((yy-(178+drop))/95)**2))*.55*min(1,ear);O[...,:3]*=(1-sh)[...,None];O=ears(O,True)
    a=O[...,3:];return np.dstack([np.divide(O[...,:3],np.maximum(a,1e-3)),a])

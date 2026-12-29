"""r2: the glass cabin climbs the cable.  lift.py [frames ... preview]"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('r2.png');yy,xx=np.mgrid[0:H,0:W].astype('f4')
box=[(.305,.325),(.50,.322),(.70,.330),(.695,.455),(.69,.572),(.505,.616),(.335,.568),(.315,.45)]
M=cut(im,[box],out=10,inn=26);M|=cv2.fillPoly(np.zeros((H,W),'u1'),[np.int32([(x*W,y*H) for x,y in ((.33,.345),(.68,.350),(.675,.55),(.505,.59),(.345,.55))])],1)>0
F=np.zeros((H,W),bool);P=plate(im,M|((abs(xx-.505*W)<16)&(yy>.28*H)&(yy<.70*H)),grain=1.0,pad=31)
# horizon behind the cabin: rows of the free left and right sides, sharp
L=im[:,int(.02*W):int(.27*W)].astype('f4');R=im[:,int(.75*W):int(.98*W)].astype('f4');n=W
tl=np.concatenate([L,L[:,::-1]]*3,1)[:,:n];tr=np.concatenate([R[:,::-1],R]*3,1)[:,:n][:,::-1];w=np.clip((np.arange(n)/n-.35)/.3,0,1)[None,:,None];w=w*w*(3-2*w);syn=tl*(1-w)+tr*w
q=cv2.GaussianBlur((cv2.dilate(M.astype('u1'),np.ones((25,25),'u1'))).astype('f4'),(0,0),5)[...,None];P=im*(1-q)+syn*q
# below the cabin the cable is drawn to its old place, thin and grey like the rest of it
lx=.4945*W;row=im[int(.68*H):int(.74*H),int(lx)-12:int(lx)+12].astype('f4');j=int(np.argmin(row.mean((0,2))));lx=int(lx)-12+j;col=tuple(float(v) for v in row[:,max(0,j-1):j+2].mean((0,1)))
dy=lambda t:(lambda u:.17*H*(u*u*.6+u*.4)-.03*H)(t/1.75)
up=im[int(.12*H):int(.24*H),int(.49*W):int(.53*W)].astype('f4');ju=int(np.argmax(up.mean((0,2))));ux=int(.49*W)+ju;cu=np.array(up[:,max(0,ju-1):ju+2].mean((0,1)),'f4')
def cable(o,t):
    yt=.352*H-dy(t)
    if yt>.27*H:
        L=np.zeros((H,W),'f4');cv2.line(L,(ux,int(.27*H)),(ux,int(yt)),1.,6,cv2.LINE_AA);L=cv2.GaussianBlur(L,(0,0),.8)[...,None];o=o*(1-L)+cu*L
    y0=.612*H-dy(t);y1=.66*H
    if y0<y1:
        L=np.zeros((H,W),'f4');cv2.line(L,(int(.503*W*16),int(y0*16)),(int(lx*16),int(y1*16)),1.,5,cv2.LINE_AA,4);L=cv2.GaussianBlur(L,(0,0),.8)[...,None]*.92;o=o*(1-L)+np.array(col,'f4')*L
    return o
def inv(x,y,t):
    return x,y+dy(t)
render('lift.mp4',im,M,F,P,inv,1.75,over=cable,preview=[int(v) for v in sys.argv[1:]])

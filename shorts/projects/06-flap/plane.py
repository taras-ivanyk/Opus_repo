"""cut-outs of the two real NASA photos, cleaned: dae.png = Daedalus 88 without logos, without its pilot and without the propeller (for scenes that never happened to him), dae_prop.png;
eag.png = the Light Eagle without advertising and without the propeller, its pilot untouched (only used over the same dry lake), eag_prop.png"""
import cv2,numpy as np
def ell(sh,cx,cy,rx,ry):y,x=np.mgrid[0:sh[0],0:sh[1]];return ((x-cx)/rx)**2+((y-cy)/ry)**2<1
def rect(sh,x0,x1,y0,y1):m=np.zeros(sh,bool);m[y0:y1,x0:x1]=1;return m
def feather(m,s):return cv2.GaussianBlur(m.astype('f4'),(0,0),s)[...,None]
def patch(c,m,dx,dy,s=1.6):q=feather(m,s);return c*(1-q)+np.roll(c,(-dy,-dx),(0,1))*q
def erase(c,P,thr=165,r=4):                                  # letters on a white surface, only inside the polygon P
    m=np.zeros(c.shape[:2],'u1');cv2.fillPoly(m,[np.int32(P)],1);k=((c.min(2)<thr)&(m>0)).astype('u1');k=cv2.dilate(k,np.ones((5,5),'u1'))*m;w=cv2.inpaint(np.clip(c,0,255).astype('u1'),k*255,r,cv2.INPAINT_TELEA).astype('f4');return w+np.random.default_rng(3).normal(0,2,(*k.shape,1))*k[...,None]
def split(c,a,box):
    p=np.zeros_like(a);x0,x1,y0,y1=box;p[y0:y1,x0:x1]=a[y0:y1,x0:x1];return p
# Daedalus
x=cv2.imread('EC88-0059cut.png',-1).astype('f4');c,a=x[...,:3].copy(),x[...,3].copy();sh=a.shape
c=erase(c,[(1279,1231),(1431,1221),(1432,1241),(1279,1251)],200);c=patch(c,rect(sh,634,670,948,1026),0,82);c=patch(c,ell(sh,646,1168,34,34),0,72)
up,dn=split(c,a,(1688,1722,860,1081)),split(c,a,(1692,1740,1099,1315));pr=np.maximum(up,dn);cv2.imwrite('dae_prop.png',np.dstack([c,pr])[850:1326,1600:1826]);a=a-pr       # hub at (1711,1087) -> (111,237) of the crop
cab=np.zeros(sh,'u1');cv2.fillPoly(cab,[np.int32([(1412,1203),(1470,1202),(1590,1258),(1560,1296),(1545,1300),(1468,1306),(1440,1290),(1428,1262),(1418,1238),(1412,1215)])],1)
fr=np.zeros(sh,'u1');cv2.line(fr,(1470,1200),(1588,1262),1,3);cv2.line(fr,(1432,1244),(1558,1236),1,2)
win=np.array([176,150,128],'f4')+np.random.default_rng(1).normal(0,2.2,(*sh,1));yy,xx=np.mgrid[0:sh[0],0:sh[1]];win=win*(1.08-.20*np.clip((yy-1200)/105,0,1))[...,None];q=feather(cab,1.3);f=feather(fr,.8);keep=c.copy();c=c*(1-q)+win*q;c=c*(1-f)+np.array([62,70,78],'f4')*f;cv2.imwrite('dae.png',np.dstack([c.clip(0,255),a]).astype('u1'));cv2.imwrite('dae_cab.png',(q[...,0]*(1-f[...,0])*255).astype('u1'))
# Light Eagle
x=cv2.imread('EC87-0014cut.png',-1).astype('f4');c,a=x[...,:3].copy(),x[...,3].copy();sh=a.shape
c=patch(c,rect(sh,464,524,696,812),0,240);c=patch(c,rect(sh,452,549,812,904),0,136,2.);c=erase(c,[(1514,1125),(1600,1121),(1700,1116),(1745,1112),(1762,1107),(1798,1107),(1798,1141),(1745,1148),(1650,1154),(1514,1158)],215)
up,dn=split(c,a,(1894,1948,585,838)),split(c,a,(1892,1932,862,1125));dn[862:925,1892:1897]=0;pr=np.maximum(up,dn);cv2.imwrite('eag_prop.png',np.dstack([c,pr])[570:1140,1800:2030]);a=a-pr                              # hub at (1913,850) -> (113,280)
fw=np.zeros(sh,'u1');cv2.fillPoly(fw,[np.int32([(1886,896),(1938,904),(1938,915),(1886,920)])],1);fq=feather(fw,.8);c=c*(1-fq)+np.array([172,166,164],'f4')*fq;a=np.maximum(a,fq[...,0]*255);cv2.imwrite('eag.png',np.dstack([c.clip(0,255),a]).astype('u1'))
v=[]
for n in('dae.png','eag.png'):
    z=cv2.imread(n,-1).astype('f4');A=z[...,3:]/255;v.append(cv2.resize((z[...,:3]*A+np.array([120,160,200],'f4')*(1-A)).astype('u1')[300:1420],(1080,500),interpolation=cv2.INTER_AREA))
z=cv2.imread('dae.png',-1).astype('f4');A=z[...,3:]/255;w=(z[...,:3]*A+np.array([120,160,200],'f4')*(1-A)).astype('u1')[1080:1380,1250:1750];v.append(cv2.resize(w,(1080,648)));z=cv2.imread('eag.png',-1).astype('f4');A=z[...,3:]/255;w=(z[...,:3]*A+np.array([120,160,200],'f4')*(1-A)).astype('u1')[820:1200,1330:1960];v.append(cv2.resize(w,(1080,651)))
cv2.imwrite('t1.jpg',np.vstack(v),[1,90])

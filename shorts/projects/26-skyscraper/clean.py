"""Brands and faces out of the real photos: the two EMAAR signs in the opening photo, maker's marks on the helmet, the bit of face between helmet and mask lies in the shadow of the helmet, one small face among the workers is softened, signs on the Dubai skyline."""
import cv2,numpy as np
def patch(a,x0,y0,x1,y1,m=8):                    # a box gets the rows above and below it, blended, with the grain of the photo
    h=y1-y0;up=a[y0-h-m:y0-m,x0:x1].astype('f4');dn=a[y1+m:y1+m+h,x0:x1].astype('f4');k=np.linspace(0,1,h)[:,None,None];n=up*(1-k)+dn*k
    w=np.zeros((h,x1-x0),'f4');w[4:-4,4:-4]=1;w=cv2.GaussianBlur(w,(0,0),2.5)[...,None];a[y0:y1,x0:x1]=(a[y0:y1,x0:x1]*(1-w)+n*w).astype('u1')
a=cv2.imread('src/p6868159.jpg');patch(a,2016,1724,2080,1754,2);patch(a,1274,1604,1332,1636,2);cv2.imwrite('src/p6868159c.jpg',a,[1,96])
b=cv2.imread('src/p9409990.jpg');hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV)
M=np.zeros(b.shape[:2],'u1')
for x0,y0,x1,y1 in((715,1180,870,1365),(985,1170,1070,1350)):
    s=hsv[y0:y1,x0:x1];q=((s[...,1]>42)&(s[...,0]>18)&(s[...,0]<95)).astype('u1');M[y0:y1,x0:x1]=q
M[1165:1268,778:866]=0                             # the green knob stays
M=cv2.dilate(M,np.ones((9,9),'u1'));b=cv2.inpaint(b,M,7,cv2.INPAINT_TELEA)
P=np.array([[640,1300],[700,1290],[800,1345],[930,1392],[985,1395],[975,1440],[900,1424],[800,1420],[700,1440],[652,1420]],'i4');f=np.zeros(b.shape[:2],'u1');cv2.fillPoly(f,[P],1);f=cv2.GaussianBlur(f.astype('f4'),(0,0),7)[...,None]
bl=cv2.GaussianBlur(b,(0,0),13).astype('f4')*np.array([.44,.42,.42],'f4');b=(b*(1-f)+bl*f).astype('u1');cv2.imwrite('src/p9409990c.jpg',b,[1,96])
c=cv2.imread('src/p20591230.jpg');x0,y0,x1,y1=1700,880,1830,985;w=np.zeros((y1-y0,x1-x0),'f4');cv2.ellipse(w,(66,54),(40,38),0,0,360,1,-1);w=cv2.GaussianBlur(w,(0,0),6)[...,None];r=c[y0:y1,x0:x1].astype('f4');c[y0:y1,x0:x1]=(r*(1-w)+cv2.GaussianBlur(r,(0,0),11)*.8*w).astype('u1');cv2.imwrite('src/p20591230c.jpg',c,[1,96])
import shutil,os
if os.path.exists('src/p20591230.depth.png'):shutil.copy('src/p20591230.depth.png','src/p20591230c.depth.png');shutil.copy('src/p9409990.depth.png','src/p9409990c.depth.png')
d=cv2.imread('src/p17865557.jpg')
for q in((2218,1808,2302,1840),(1954,1920,1992,1954)):patch(d,*q,2)
r=d[1942:2068,2140:2176].copy();L=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY);m=np.zeros(L.shape,'u1');m[:]=(L>np.median(L)+14);m=cv2.dilate(m,np.ones((5,5),'u1'));d[1942:2068,2140:2176]=cv2.inpaint(r,m,5,cv2.INPAINT_TELEA);cv2.imwrite('src/p17865557c.jpg',d,[1,96])

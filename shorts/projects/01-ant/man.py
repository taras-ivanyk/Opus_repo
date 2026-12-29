"""the tourist of bg2 as a cut-out: man.png (BGRA, whole 1080x1920 frame)"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
im=load('bg2.png');v=lambda L:[(x/768,y/1344) for x,y in L]
P=[v([(576,918),(588,900),(610,896),(632,900),(646,925),(642,950),(628,952),(640,962),(664,978),(674,1040),(672,1090),(664,1130),(656,1140),(658,1180),(678,1300),(648,1300),(634,1215),(628,1215),(632,1314),(594,1314),(588,1200),(574,1140),(556,1142),(554,1100),(566,1040),(574,980),(594,958),(590,945)])]
M=cut(im,P,out=12,inn=9,it=6);a=cv2.GaussianBlur(cv2.erode(M.astype('u1'),np.ones((3,3),'u1')).astype('f4'),(0,0),1.0);a[1430:1570,956:]=0;a[1570:1640,944:]=0;a[1640:1692,926:]=0;cv2.imwrite('man.png',np.dstack([im,(a*255).astype('u1')]))
A=a[...,None];o=(im*A+np.array([200,120,60])*(1-A)).astype('u1')[1240:1900,700:1040];q=im[1240:1900,700:1040];cv2.imwrite('t1.jpg',np.hstack([q,o]),[1,90])

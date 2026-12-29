"""real NASA footage (GSFC_20160519_SPB_m12262_Balloons, 13.0-15.9 s): the caption, which stands over plain sky, is painted out and the sky is continued upwards so that the whole balloon fits into 9:16"""
import cv2,numpy as np,subprocess,sys
c=cv2.VideoCapture('spb_near.mp4');F=[]
while len(F)<89:
    ok,f=c.read()
    if not ok:break
    F.append(f)
h,w=F[0].shape[:2];S=.86;X0,X1=1150,2406;EXT=int(round(1920/S))-h;rn=np.random.default_rng(4);yy,xx=np.mgrid[-EXT:h,X0:X1].astype('f4');B=np.c_[np.ones(yy.size),(yy.ravel()/h),(xx.ravel()/w),(yy.ravel()/h)**2]
gy,gx=np.mgrid[0:h:16,0:w:16];ok_=((gx>2700)&(gx<3000))|((gx>2700)&(gy>300))|((gx<1100)&(gy>520)&(gy<1300));P=np.c_[np.ones(ok_.sum()),gy[ok_]/h,gx[ok_]/w,(gy[ok_]/h)**2]
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30000/1001','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','near.mp4'],stdin=subprocess.PIPE)
for n,f in enumerate(F):
    q=np.linalg.lstsq(P,f[gy[ok_],gx[ok_]].astype('f8'),rcond=None)[0];sky=(B@q).reshape(yy.shape+(3,)).astype('f4')+rn.normal(0,1.5,yy.shape+(1,));o=sky.copy();o[EXT:]=f[:,X0:X1]
    m=((yy<300)&(xx<2064)|(yy<480)&(xx<1200)).astype('f4')*(yy>-1)
    if n==0:g=np.abs(f[:,X0:X1].astype('f4')-sky[EXT:]).mean(2)
    top=(np.abs(f[286:320,X0:X1].astype('f4')-sky[EXT+286:EXT+320]).mean(2)>26);m=cv2.GaussianBlur(m,(0,0),2.0)[...,None];e=np.clip((yy+14)/28,0,1)[...,None];o=o*(1-m)+sky*m;o=sky*(1-e)+o*e
    o=cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA).clip(0,255).astype('u1');p.stdin.write(o.tobytes())
    if n in(0,40,80):cv2.imwrite(f'n{n}.jpg',cv2.resize(o,(405,720),interpolation=cv2.INTER_AREA))
p.stdin.close();p.wait();cv2.imwrite('t.jpg',np.hstack([cv2.imread(f'n{n}.jpg') for n in(0,40,80)]),[1,88])

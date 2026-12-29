"""all layers of the machine at frame size (premultiplied BGRA float32): R = radius of the wheel in frame pixels, L = hinge to ball, RB = radius of a ball; LV, LA, LB = layer pixels per frame pixel"""
import cv2,numpy as np,os
W,H=1080,1920;D=os.path.dirname(os.path.abspath(__file__))
R,L,RB=335.,141.,36.;CX,CY=540.,956.
z=np.load(os.path.join(D,'wheel.npz'));sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
def shrink(a,k):h,w=a.shape[:2];return cv2.resize(a.astype('f4'),(int(round(w/k)),int(round(h/k))),interpolation=cv2.INTER_AREA)
KW=float(z['R'])/R;Q=1.12;WHEEL=shrink(z['WHEEL'],Q);LV=KW/Q;HUB=shrink(z['HUB'],Q);BOLT=shrink(z['BOLT'],Q);LIGHT=z['LIGHT'].astype('f4');HUBS=1.0;BR=137./float(z['R'])*R
q=np.load(os.path.join(D,'raw_arm.npz'));w=q['w'].astype('f4');yy,xx=np.mgrid[0:w.shape[0],0:w.shape[1]].astype('f4');t,b=np.polyval(q['lt'],xx),np.polyval(q['lb'],xx);x0,x1=205.,1130.
e=np.clip(38-(xx-x0),0,38);rd=38-np.sqrt(np.maximum(38**2-e**2,0));m=np.clip(yy-t-rd-1,0,1)*np.clip(b-rd-1-yy,0,1)*np.clip(xx-x0,0,1)*np.clip(x1-xx,0,1);br=((sm(w[...,2]-w[...,0],1.2)>30)&(xx>312)&(xx<402)&(yy>478)&(yy<504)).astype('u1');br=cv2.morphologyEx(br,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));m=np.maximum(m,sm(br,1.)*(yy<505))
ya=int(round((t+b)[0,700]/2));ARM=np.dstack([w*m[...,None],m])[ya-115:ya+115,190:1140];HX_=356-190;KA=(1183-356)/L;QA=2.2;ARM=shrink(ARM,QA);HX=HX_/QA;LA=KA/QA
bx,by,br_=1970,566,154.;s=164;c=w[by-s:by+s,bx-s:bx+s];y,x=np.mgrid[-s:s,-s:s];a=np.clip((br_-np.hypot(x,y))/2+.5,0,1);BALL=np.dstack([c*a[...,None],a]);KB=br_/RB;QB=1.6;BALL=shrink(BALL,QB);LB=KB/QB
f=os.path.join(D,'shop.png')
if os.path.exists(f):BG=cv2.imread(f)
else:                                                             # only until the empty workshop is there
    BG=cv2.imread(os.path.join(D,'w20bx.png'));y,x=np.mgrid[0:BG.shape[0],0:BG.shape[1]].astype('f4');k=np.clip((960-np.hypot(x-1080,y-1882))/40,0,1)[...,None];BG=(BG*(1-k)+cv2.GaussianBlur(BG,(0,0),70)*k*.5).astype('u1')
BS=BG.shape[1]/1080./1.0159;BG=cv2.copyMakeBorder(BG,0,0,0,0,cv2.BORDER_REPLICATE).astype('f4');BX=(BG.shape[1]/BS-1080)/2         # the photo is a little wider than the frame
f=os.path.join(D,'mag.png')
if os.path.exists(f):u=cv2.imread(f,-1).astype('f4');MAG=shrink(np.dstack([u[...,:3]*u[...,3:]/255,u[...,3]/255]),1.7);LM=448./1.7/118.

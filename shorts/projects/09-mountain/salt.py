"""m12c: next to grains of salt (about .4 mm) the mountain must be under a millimetre high, so it is cut out, made smaller and put back"""
import cv2,numpy as np
im=cv2.imread('m12c.png');H,W=im.shape[:2];S=.50
m=np.full((H,W),cv2.GC_BGD,'u1');cv2.rectangle(m,(80,480),(556,905),cv2.GC_PR_BGD,-1)
P=np.int32([[318,492],[400,600],[470,640],[535,735],[540,790],[470,820],[430,865],[330,885],[230,850],[150,810],[95,770],[100,720],[180,620],[250,540]]);cv2.fillPoly(m,[P],cv2.GC_PR_FGD)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);dark=(hsv[...,2]<120);inn=np.zeros((H,W),'u1');cv2.fillPoly(inn,[P],1);m[(inn>0)&dark]=cv2.GC_FGD
cv2.fillPoly(m,[np.int32([[446,850],[536,835],[545,960],[446,960]])],cv2.GC_BGD);cv2.fillPoly(m,[np.int32([[556,760],[670,760],[670,900],[556,900]])],cv2.GC_BGD)
a,b=np.zeros((1,65)),np.zeros((1,65));cv2.grabCut(im,m,None,a,b,8,cv2.GC_INIT_WITH_MASK);M=((m==1)|(m==3)).astype('u1');M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((5,5),'u1'));n,l,st,_=cv2.connectedComponentsWithStats(M);M=(l==1+st[1:,4].argmax()).astype('u1')

fb=cv2.GaussianBlur(im,(0,0),.8).astype('f4');teal=(fb[...,0]-fb[...,2]>9)&(np.arange(H)[:,None]>742);hole_=M.copy()
for _ in range(34):                                          # eat the bluish pixels from the edge inwards
    ring=(M>0)&(cv2.erode(M,np.ones((3,3),'u1'))==0);e=ring&teal
    if not e.any():break
    M[e]=0
M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((5,5),'u1'));M=cv2.erode(M,np.ones((3,3),'u1'))
yy,xx=np.mgrid[0:H,0:W].astype('f8');ys,xs=np.where(M);print('mountain',xs.min(),xs.max(),ys.min(),ys.max())
hole=cv2.dilate(hole_,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)));cv2.fillPoly(hole,[np.int32([[130,760],[440,880],[430,960],[400,1090],[300,1100],[170,960]])],1)
salt=np.zeros((H,W),'u1');cv2.fillPoly(salt,[np.int32([[440,838],[500,828],[545,850],[548,770],[600,762],[680,770],[768,860],[768,960],[560,1000],[440,1000]])],1);
cub=np.zeros((H,W),'u1')
for q in ([(493,828),(541,852),(541,910),(495,938),(447,912),(447,852)],[(604,761),(660,784),(660,843),(622,866),(562,828),(562,777)],[(586,820),(625,835),(624,884),(583,903),(552,884),(552,836)]):cv2.fillPoly(cub,[np.int32(q)],1)
cub=cv2.erode(cub,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));shd=np.zeros((H,W),'u1');cv2.fillPoly(shd,[np.int32([(541,872),(552,884),(583,903),(624,884),(660,843),(660,800),(768,800),(768,1040),(470,1040),(470,925),(495,938),(541,910)])],1)
keep=np.maximum(cv2.GaussianBlur(cub.astype('f4'),(0,0),1.0),cv2.GaussianBlur(shd.astype('f4'),(0,0),11))[...,None]
ok=(cv2.dilate(hole,np.ones((25,25),'u1'))==0)&(salt==0)&(yy>330)&(yy<1290)&(xx<760);Y,X=np.where(ok);i=np.random.default_rng(1).choice(len(Y),50000,replace=False);Y,X=Y[i],X[i]
B=lambda x,y:np.stack([(x/W-.5)**p*(y/H-.6)**q for p in range(6) for q in range(6) if p+q<=6],-1);G=cv2.GaussianBlur(im,(0,0),5).astype('f8')
c=np.linalg.lstsq(B(X.astype('f8'),Y.astype('f8')),G[Y,X],rcond=None)[0];f=B(xx,yy)@c;F_=im.astype('f4');d=F_-cv2.GaussianBlur(F_,(0,0),2);s=d[1150:1290,200:600].std();N=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(H,W,1)),(0,0),.8)[...,None];f+=N/N.std()*s
h=cv2.GaussianBlur(hole.astype('f4'),(0,0),6)[...,None];h=np.maximum(h,cv2.GaussianBlur(((salt>0)&(cub==0)&(shd==0)&(xx<560)).astype('f4'),(0,0),4)[...,None])*(1-keep);ext=np.zeros((H,W),'f4');cv2.fillPoly(ext,[np.int32([(536,690),(590,690),(603,758),(560,776),(549,836),(541,850),(512,832),(520,760)])],1);h=np.maximum(h,cv2.GaussianBlur(ext,(0,0),4)[...,None]*(1-keep));bg=im*(1-h)+f*h
A=cv2.GaussianBlur(M.astype('f4'),(0,0),1.6)[...,None];bx,by=360.,885.;tx,ty=352.,905.      # its foot goes next to the salt
T=np.array([[S,0,tx-S*bx],[0,S,ty-S*by]]);src=cv2.GaussianBlur(im,(0,0),.9);lay=cv2.warpAffine(np.dstack([src*A,A]).astype('f4'),T,(W,H),flags=cv2.INTER_CUBIC)
R=np.array([[S,0,tx-S*bx],[0,-S*.9,ty+S*.9*(by-14)]]);ref=cv2.GaussianBlur(cv2.warpAffine(np.dstack([src*A,A]).astype('f4'),R,(W,H)),(0,0),7);fade=np.clip(1-(yy-ty)/110,0,1)[...,None]*.13;o=bg*(1-ref[...,3:]*fade)+ref[...,:3]*fade
al=lay[...,3];dn=lambda k:np.roll(al,k,0)
# the shadow falls like the shadows of the grains: to the right and down, and it is darkest where the rock touches the ground
yb=ty-14;PR=np.float32([[1,-.62,.62*yb],[0,-.40,1.40*yb]]);cast=cv2.warpAffine(al,PR,(W,H));cast=np.maximum(cv2.GaussianBlur(cast,(0,0),4)*.75,cv2.GaussianBlur(cast,(0,0),12))*np.clip(1.15-(yy-yb)/95,0,1)
con=np.clip(cv2.GaussianBlur(np.maximum(dn(3),dn(6)),(0,0),3)-al*.0,0,1)*np.clip((yy-(ty-62))/50,0,1)
foot=np.where((al>.5).any(0),H-1-(al>.5)[::-1].argmax(0),-1).astype('f4');ok_=foot>0;fx=np.arange(W);foot=np.interp(fx,fx[ok_],foot[ok_]);foot=cv2.GaussianBlur(foot[None].astype('f4'),(0,0),3)[0]
end=np.clip((fx-fx[ok_].min()+4)/16,0,1)*np.clip((fx[ok_].max()+16-fx)/22,0,1);dy=yy-foot[None];under=np.where(dy>-3,np.exp(-np.clip(dy,0,None)/6)*.62+np.exp(-np.clip(dy,0,None)/24)*.40,0)*end[None];under=cv2.GaussianBlur(under.astype('f4'),(0,0),1.5)
free=1-cv2.GaussianBlur(cub.astype('f4'),(0,0),1.2);ra=im[902:925,628:650].reshape(-1,3).mean(0)/im[1010:1040,600:700].reshape(-1,3).mean(0);print('shadow',ra.round(2))
sh=(np.clip(cast*.95,0,1)*free)[...,None];o=o*(1-sh*(1-ra));sh=(np.clip(under,0,1)*free)[...,None];o=o*(1-sh*np.array([.52,.60,.70]))
o=o*(1-lay[...,3:])+lay[...,:3]
cv2.imwrite('m12d.png',np.clip(o,0,255).astype('u1'));r=lambda q:cv2.resize(np.clip(q,0,255).astype('u1'),(540,945),interpolation=cv2.INTER_AREA);z=np.clip(o,0,255).astype('u1')[620:620+int(1344/1.9),190:190+int(768/1.9)]
cv2.imwrite('t1.jpg',np.hstack([r(o),r(bg),cv2.resize(z,(540,945),interpolation=cv2.INTER_CUBIC)]))

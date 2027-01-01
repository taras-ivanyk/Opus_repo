"""clean cut-outs with BiRefNet (tools/matte.py): src/cut_hand.png, src/cut_heart.png from hand.mp4, src/cut_silver.png, src/cut_chair.png from chair2.png.  Run once, needs 7 GB"""
import sys,os,cv2,numpy as np
sys.path.insert(0,'../../tools');os.cpu_count=lambda:3

_n=[0]
def alpha(im):
    f=f'.matte/{_n[0]}.npy';_n[0]+=1
    if not os.path.exists(f):
        import matte;os.makedirs('.matte',exist_ok=True);np.save(f,matte.alpha(im))
    return np.load(f).astype('f4')
v=cv2.VideoCapture('src/hand.mp4');v.set(1,int(4.9*25));ok,f=v.read();h,w=f.shape[:2];y0=int(.18*h);a=np.zeros((h,w),'f4');a[y0:int(.62*h)]=alpha(f[y0:int(.62*h)]);ya,xa=int(.44*h),int(.38*w);a2=alpha(f[ya:int(.62*h),xa:]);a2=np.pad(a2,((ya,h-ya-a2.shape[0]),(xa,0)))
g=f.astype('f4');b,gr,r=cv2.split(g);red=((r-np.maximum(b,gr)>72)&(gr<.42*r)).astype('u1')
n,l,st,_=cv2.connectedComponentsWithStats(red);m=(l==1+np.argmax(st[1:,4])).astype('u1');m[ya+168:]=0
m=cv2.morphologyEx(np.pad(m,80),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)))[80:-80,80:-80]
ty=ya+125                                       # above this line everything that is not background is balloon, except the finger on the left
bal=a.copy();low=np.arange(h)[:,None]>ya+110;hull=m.copy().astype('f4');bal=np.where(low,np.minimum(a,cv2.GaussianBlur(hull,(0,0),1.5)),a);bal[ya+170:]=0
# hand: everything of the matte below the balloon that is not red; holes in the arm are filled
hand=a2*(1-cv2.dilate(m,np.ones((9,9),'u1')));hand[:ya+112]=0;n,l,st,_=cv2.connectedComponentsWithStats((hand>.5).astype('u1'));k=(l==1+np.argmax(st[1:,4])).astype('u1');c,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k[:]=0;cv2.drawContours(k,c,-1,1,-1);hand=np.where(k>0,np.maximum(hand,(cv2.erode(k,np.ones((5,5),'u1'))>0)),0)
hand=cv2.GaussianBlur(cv2.erode(hand.astype('f4'),np.ones((3,3),'u1')),(0,0),1)
hc=g.copy();rr=cv2.GaussianBlur(((r-np.maximum(b,gr)>62)&(gr<.5*r)).astype('f4'),(0,0),2)[...,None].clip(0,1);hc=hc*(1-rr)+hc.mean(2,keepdims=True)*np.array([.34,.42,.62])*rr   # red remains between the fingers -> shadow
# balloon: 3 px in, pink rim of the white wall -> deep red
bin_=(bal>.5).astype('u1');bin_=cv2.erode(bin_,cv2.getStructuringElement(2,(7,7)));d=cv2.distanceTransform(bin_,cv2.DIST_L2,5);al=np.clip(d/2.2,0,1);al=cv2.GaussianBlur(al,(0,0),.9)
e=(np.exp(-(d/85)**2)*np.clip((np.minimum(b,gr)-.25*r)/40,0,1))[...,None];L=g.mean(2,keepdims=True);loc=cv2.GaussianBlur(L,(0,0),14)[...,None];rim=(.62*r[...,None]+1.3*(L-loc)).clip(0,255)*np.array([.14,.09,1.]);hi=np.clip((np.minimum(b,gr)-95)/90,0,1)[...,None];bc=g*(1-hi)*np.array([1.2,.50,1.02])+g*hi;bc=bc*(1-e*.95)+rim*e*.95          # pink rim of the white wall -> deep red, with its folds; orange -> red
def save(n,c,a,box):y,Y,x,X=box;cv2.imwrite(n,np.dstack([c,a*255])[y:Y,x:X].clip(0,255).astype('u1'))
ys,xs=np.where(al>.5);print('heart',xs.min(),xs.max(),ys.min(),ys.max());save('src/cut_heart.png',bc,al,(0,h,0,w));save('src/cut_hand.png',hc,hand,(0,h,0,w))
im=cv2.imread('src/chair2.png');H,W=im.shape[:2];a=alpha(im);q=(a>.5).astype('u1');q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((9,9),'u1'));q[int(.545*H):]=0;save('src/cut_silver.png',im,cv2.GaussianBlur(cv2.erode(q,np.ones((5,5),'u1')).astype('f4'),(0,0),1.2),(0,H,0,W))
c=im[H//2:];b=alpha(c);b[:int(.24*len(b))]=0;save('src/cut_chair.png',c,b,(300,700,560,1010))

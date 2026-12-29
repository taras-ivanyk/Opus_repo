"""d4b: the thin rod above the apple becomes a sewing needle: it ends with an eye, well below the label"""
import cv2,numpy as np
im=cv2.imread('d4b.png').astype('f4');h,w=im.shape[:2];y1=int(.318*h);g=im[int(.05*h):int(.28*h),int(.45*w):int(.60*w)].mean((0,2));bgv=np.median(g);c=int(.45*w)+int(np.argmax(g));xs=np.where(g>bgv+12)[0]+int(.45*w);a,b=xs.min()-3,xs.max()+3;print('rod',a,b,c)
P=im.copy()
for y in range(0,y1+30):l=im[y,a-14:a-1].mean(0);r=im[y,b+2:b+15].mean(0);k=np.linspace(0,1,b-a+1)[:,None];P[y,a:b+1]=l*(1-k)+r*k
hf=im-cv2.GaussianBlur(im,(0,0),2.5);P[:y1+30,a:b+1]+=np.roll(hf,36,1)[:y1+30,a:b+1]
Q=6;hw=(b-a-5)/2;cx=(a+b)/2;m=np.zeros((h*Q//4,w*Q),'f4');oy=int(.27*h);Y=lambda y:int((y-oy)*Q)
cv2.ellipse(m,(int(cx*Q),Y(y1+26)),(int((hw+1.6)*Q),int(30*Q)),0,180,360,1.,-1,cv2.LINE_AA);cv2.rectangle(m,(int((cx-hw-1.6)*Q),Y(y1+26)),(int((cx+hw+1.6)*Q),Y(y1+34)),1.,-1);cv2.fillPoly(m,[np.int32([[(cx-hw-1.6)*Q,Y(y1+33)],[(cx+hw+1.6)*Q,Y(y1+33)],[(cx+hw)*Q,Y(y1+70)],[(cx-hw)*Q,Y(y1+70)]])],1.);cv2.ellipse(m,(int(cx*Q),Y(y1+28)),(max(2,int(hw*.46*Q)),int(17*Q)),0,0,360,0.,-1,cv2.LINE_AA)
m=cv2.resize(m,(w,h//4),interpolation=cv2.INTER_AREA);M=np.zeros((h,w),'f4');M[oy:oy+h//4]=m[:h-oy];row=im[y1+70:y1+90,a:b+1].mean(0);S=P.copy()
for y in range(oy,y1+72):S[y,a:b+1]=row*(.82+.25*np.clip((y-y1)/70,0,1))
o=np.where((np.arange(h)<y1+68)[:,None,None],P*(1-M[...,None])+S*M[...,None],im);cv2.imwrite('d4c.png',np.clip(o,0,255).astype('u1'))

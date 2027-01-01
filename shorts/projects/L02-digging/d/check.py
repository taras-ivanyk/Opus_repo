"""check.py sheet : two moments of every piece with the editor's labels -> drawings_final.jpg   check.py calm : biggest jump between two frames of every clip"""
import sys;m=sys.argv[1];sys.argv=['x'];import pieces as P;from mat import *
def grab(n,t):
    c=cv2.VideoCapture(f'{D}/{n}.mp4');c.set(cv2.CAP_PROP_POS_FRAMES,int(t*24));return c.read()[1]
K=sorted(P.PC,key=lambda n:(P.PC[n]['line'],n))
if m=='sheet':
    I=[]
    for n in K:
        q=P.PC[n]
        for t in(max(.2,min(q['hit']*.6,q['T']*.3)),q['T']-.6):
            f=P.lab(grab(n,t).astype(F4)/255,q,t);f=(np.clip(f,0,1)*255).astype('u1');f=cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA);I.append(f)
    cv2.imwrite(f'{D}/drawings_final.jpg',np.vstack([np.hstack(I[i:i+8]) for i in range(0,72,8)]),[1,90])
else:
    for n in K:
        c=cv2.VideoCapture(f'{D}/{n}.mp4');a=None;d=[];N=0
        while 1:
            ok,f=c.read()
            if not ok:break
            g=cv2.resize(f,(240,135),interpolation=cv2.INTER_AREA).astype(F4);N+=1
            if a is not None:d.append(np.abs(g-a).mean())
            a=g
        d=np.array(d);i=int(d.argmax());print(n,N/24,'max',d.max().round(2),'at',round(i/24,2),'around',np.median(d[max(0,i-4):i+5]).round(2),'mean',d.mean().round(2))

"""Repair 1: plain walker (brighter), face on the field blurred, plates of the laser bench emptied.  Run from shorts/: fix1.py WALK_RAW.mp4 (= pexels.py cut 9928863 0 10)"""
import cv2,numpy as np,subprocess,sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/src/'
subprocess.run(['ffmpeg','-y','-v','error','-ss','3.8','-t','3.2','-i',sys.argv[1],'-vf','eq=gamma=1.45:contrast=1.06:saturation=.95','-an','-c:v','libx264','-crf','15','-pix_fmt','yuv420p',H+'walk2.mp4'],check=True)
b=cv2.imread(H+'66_b_laser.jpg');k=b.shape[1]/1600
for r in((178,198,238,262),(184,284,258,316),(538,302,582,358),(538,386,582,402),(518,433,576,520),(594,522,644,580)):
    x0,y0,x1,y1=[int(v*k) for v in r];m=np.zeros(b.shape[:2],np.uint8);m[y0:y1,x0:x1]=255;q=cv2.inpaint(b[y0-30:y1+30,x0-30:x1+30],m[y0-30:y1+30,x0-30:x1+30],5,cv2.INPAINT_TELEA);f=b.copy();f[y0-30:y1+30,x0-30:x1+30]=np.clip(cv2.GaussianBlur(q,(0,0),4)+np.random.default_rng(1).normal(0,3,q.shape[:2]+(1,)),0,255);a=cv2.GaussianBlur(m.astype('f4')/255,(0,0),2)[...,None];b=(b*(1-a)+f*a).astype(np.uint8)
cv2.imwrite(H+'laser2.jpg',b,[1,96])
v=cv2.VideoCapture(H+'softland.mp4');F=[];fps=v.get(5)
while 1:
    o,f=v.read()
    if not o:break
    F.append(f)
P={}
for s0,x,y,to in((3.4,246,1583,9),(3.4,246,1583,2.815),(2.4,910,1518,2.57),(2.4,910,1518,1.9)):      # seeds read off the frames; between 2.57 and 2.815 s the glider hides her
    i0=round(s0*fps);d=1 if to>s0 else -1;T0=F[i0][y-18:y+62,x-24:x+26].copy()
    for i in range(i0,min(len(F),round(to*fps)) if d>0 else round(to*fps),d):
        X,Y=int(x),int(y);ax,ay=max(0,X-24-45),max(0,Y-18-45);s=F[i][ay:Y+62+45,ax:X+26+45]
        if s.shape[0]<80 or s.shape[1]<50:break
        r=cv2.matchTemplate(s,T0,5);_,c,_,l=cv2.minMaxLoc(r)
        if c<.5:print('lost',i/fps,c);break
        nx,ny=ax+l[0]+24,ay+l[1]+18
        x,y=nx,ny;P[i]=(x,y);T0=F[i][max(0,y-18):y+62,max(0,x-24):x+26].copy()
        if T0.shape[:2]!=(80,50):break
for i in range(round(2.56*fps),round(2.625*fps)):P.setdefault(i,(round(775-540*(i/fps-2.567)),1527))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(fps),'-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',H+'softland2.mp4'],stdin=subprocess.PIPE)
for i,f in enumerate(F):
    if i in P:
        m=np.zeros(f.shape[:2],'f4');cv2.ellipse(m,tuple(int(q) for q in P[i]),(15,20),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),3)[...,None];f=(f*(1-m)+cv2.GaussianBlur(f,(0,0),7)*m).astype(np.uint8)
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print({round(i/fps,2):P[i] for i in sorted(P)[::8]})

"""Makes the materials of the drawings out of free photographs: even light, one colour world.   textures.py FOLDER_WITH_PHOTOS   ->  tex/NAME.jpg
Photographs: Pexels (number in the name), Earth and clouds: NASA Blue Marble (public domain)."""
import sys,os,cv2,numpy as np
P=sys.argv[1];T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')
def load(n):
    for d in('orig','big'):
        f=f'{P}/{d}/{n}.jpg'
        if os.path.exists(f):return cv2.imread(f).astype('f4')/255
def crop(i,y0,y1,x0,x1):h,w=i.shape[:2];return i[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
def flat(i,s=.12,k=.85):                                                      # takes the uneven light of the day out, keeps the grain of the stone
    l=i.mean(2);h,w=l.shape;q=cv2.resize(l,(w//8,h//8),interpolation=cv2.INTER_AREA);b=cv2.resize(cv2.GaussianBlur(q,(0,0),max(h,w)*s/8),(w,h));return i/((b/b.mean())**k)[...,None]
def grade(i,mean,con=1.,sat=1.,tint=(1,1,1)):                                 # mean brightness, contrast around it, colour
    l=i.mean(2,keepdims=True);c=i/np.maximum(l,.02);c=1+(c-1)*sat;z=(l-l.mean())/l.std();l=mean*np.exp(np.clip(z,-3,3)*con);return np.clip(l*c*np.array(tint,'f4'),0,1)
def save(n,i,w=3200):
    i=cv2.resize(i,(w,round(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA if i.shape[1]>w else cv2.INTER_CUBIC);cv2.imwrite(f'{T}/{n}.jpg',(np.clip(i,0,1)*255).astype('u1'),[1,94]);print(n,i.shape,i.mean((0,1)).round(2))
i=crop(load(29032545),.50,.80,.67,1.);h,w=i.shape[:2];i=cv2.warpAffine(i,cv2.getRotationMatrix2D((w/2,h/2),9,1.25),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
save('chalk',grade(flat(i,.10),.60,.20,.25,(.93,.99,1.04)))
save('rock',grade(flat(load(11624970)),.29,.34,.42,(.97,1.,1.03)))
save('basalt',grade(flat(load(11624977)),.20,.38,.6,(1.05,1.,.97)))
save('granite',grade(flat(load(12106844)),.42,.30,.8))
g=crop(load(7794473),.20,.99,.0,1.);l=g.mean(2,keepdims=True);save('green',grade(flat(cv2.rotate(g,cv2.ROTATE_90_CLOCKWISE),.1),.26,.40,.25,(.72,1.10,.92)))
i=crop(load(5207320),.42,1.,.52,1.);save('salt',grade(flat(i,.08,.9),.52,.24,.35,(1.02,1.,.97)))
save('lava',load(14918662));save('web',cv2.rotate(load(17732702),cv2.ROTATE_90_CLOCKWISE));save('ember',load(14735256))
save('ice',grade(flat(load(326240)),.80,.11,.6,(1.05,1.,.97)));save('frost',grade(flat(load(6608608)),.70,.16,.6))
save('water',crop(load(932638),0,1,.0,.75));save('rays',crop(load(15210605),.3,.75,0,1))
i=load(1136454);save('sky',crop(i,0,.72,.0,1.),3840);save('dusk',i,3840)
save('pipes',load(6163727));save('ripple',load(8891606))
q=f'{P}/npm/package/example/';cv2.imwrite(T+'/earth.jpg',cv2.imread(q+'img/earth-blue-marble.jpg'),[1,95]);c=cv2.imread(q+'clouds/clouds.png',-1);print('clouds',c.shape);cv2.imwrite(T+'/clouds.jpg',(c[...,3] if c.shape[2]==4 else c.max(2)),[1,92])
for n in('worker','lamp','rig'):
    a=cv2.imread(f'{P}/{n}.png',-1);ys,xs=np.where(a[...,3]>100);a=a[max(0,ys.min()-3):ys.max()+4,max(0,xs.min()-3):xs.max()+4];k=min(1,1900/a.shape[0]);cv2.imwrite(f'{T}/{n}.png',cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA));print(n,a.shape)

a=cv2.imread(f'{P}/emp.png',-1);ys,xs=np.where(a[...,3]>100);a=a[ys.min():ys.max()+1,max(0,xs.min()-3):xs.max()+4].astype('f4')/255      # the Empire State Building: 443 m with antenna, roof at 381 m; the photo ends about 100 m above the street
h,w=a.shape[:2];m=h/(443-103.);n=int(103*m);e=a[h-n-40:h-40][::-1].copy();e[...,3]=a[h-60:h-40,:,3].mean(0);e=np.vstack([a[:h-40],e,e[-60:][::-1]]);H2=len(e);z=np.clip((np.arange(H2)-h*.72)/(H2-h*.72),0,1)[:,None,None];r=e[int(h*.42):int(h*.50),:,3].mean(0);r=np.maximum(r,r[::-1]);e[int(h*.50):,:,3]=np.maximum(e[int(h*.50):,:,3],r);e[...,:3]*=1-.72*z**1.2
k=1100/H2;cv2.imwrite(f'{T}/empire.png',(np.clip(cv2.resize(e,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),0,1)*255).astype('u1'));print('empire',e.shape)

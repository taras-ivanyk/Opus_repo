"""Two moments of one storm (Pexels 1582317, a walkway on piles; 1920x1080): storm1.mp4 = the biggest wave breaks (source 4.75-6.65 s), storm2.mp4 = a wave swallows the walkway (source 42.4-43.4 s). Speed 0.8: every frame of the clip is one frame of the film.
The walkway stands still at row 1235 (the camera of the clip shakes), sea above it, dark below for the caption. Enlarged with Real-ESRGAN, mixed half and half with the plain picture, so that the water stays water.
.cache/ai/bin/python storm.py        storm.py look = quick sheet without Real-ESRGAN"""
import sys,cv2,numpy as np,subprocess
sys.path.insert(0,'.');sys.path.insert(0,'../../tools')
from vid import Out
YW,K=1235,1920/1080.;N1,N2=57,29
def read(f,a,n):                                                   # n frames, 24 a second, from second a; the clip has 30
    c=cv2.VideoCapture(f);L=[]
    while True:
        ok,i=c.read()
        if not ok:break
        L.append(i)
    return [L[min(len(L)-1,round(a*30)+k)] for k in range(n)]
def track(F,x0,x1):                                                # row of the lower edge of the deck: light above, dark below; blocks hidden by spray do not count
    Y,Q=[],[]
    for f in F:
        g=cv2.GaussianBlur(f[:,:,1],(0,0),2).astype('f4');y,q=[],[]
        for x in range(x0,x1-39,40):
            p=g[:,x:x+40].mean(1);c=np.cumsum(np.r_[0,p]);r=np.arange(600,1030);e=(c[r]-c[r-16])/16-(c[r+44]-c[r+3])/41-.6*abs((c[r+44]-c[r+24])/20-(c[r+24]-c[r+4])/20);i=int(e.argmax());y.append(r[i]);q.append(max(0,e[i]-14))
        y,q=np.array(y,'f8'),np.array(q);o=np.argsort(y);w=np.cumsum(q[o]);Y.append(y[o][np.searchsorted(w,w[-1]/2)] if w[-1]>0 else 0);Q.append(w[-1])
    Y,Q=np.array(Y),np.array(Q);t=np.arange(len(Y));W=lambda s:np.array([(np.exp(-((t-k)/s)**2)*Q*Y).sum()/max(1e-6,(np.exp(-((t-k)/s)**2)*Q).sum()) for k in t]);m=W(3.)
    Q=Q*(abs(Y-m)<40);return W(1.6),Q
def tone(x):                                                       # more light and dark, a little colder: the clip is grey in grey
    x=x.astype('f4')/255;g=x@np.array([.114,.587,.299],'f4');n=np.clip((g-.15)/(.93-.15),0,1);n=n*.5+.5*n*n*(3-2*n);y=n[...,None]+(x-g[...,None])*1.5;s=(1-n)[...,None];return np.clip(y*(1+s*np.array([.16,.03,-.12],'f4')),0,1)*255
def plate(f,cx,yw,big=None):
    w=1080/K;src,z=(f,1.) if big is None else big;x=(cx-w/2);A=np.float32([[K,0,-x*K],[0,K,YW-yw*K]]) if big is None else np.float32([[K/z[0],0,(z[1]-x)*K],[0,K/z[0],YW+(z[2]-yw)*K]])
    im=cv2.warpAffine(src,A,(1080,1920),flags=cv2.INTER_CUBIC if big is None else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);return im
def finish(im,yw):                                               # below the last row of the clip: the same dark, without stripes
    im=tone(im);yy=np.arange(1920,dtype='f4');b=YW+(1080-yw)*K;w=np.clip((yy-(b-150))/140,0,1);w=(w*w*(3-2*w))[:,None,None];d=np.minimum(im[1330:1420].mean((0,1)),(26.,24.,24.)).astype('f4');im=im*(1-w)+d*w
    k=np.interp(yy,(1330,1560,1920),(1,.45,.12)).astype('f4');return im*k[:,None,None]
J={'storm1':('stormA.mp4',.35,N1,(735,770),(200,1400)),'storm2':('stormB1.mp4',1.10,N2,(1590,1594),(0,800))}
if __name__=='__main__':
    if 'look' in sys.argv:
        R=[]
        for n,(f,a,N,c,xr) in J.items():
            F=read(f,a,N);Y,Q=track(F,*xr);print(n,np.round(Y[::4]).astype(int),np.round(Q[::4]).astype(int))
            for k in np.linspace(0,N-1,7).astype(int):R.append(cv2.resize(finish(plate(F[k],c[0]+(c[1]-c[0])*k/N,Y[k]),Y[k]),(330,587),interpolation=cv2.INTER_AREA))
        cv2.imwrite('/tmp/claude-0/s/550954152888/scratchpad/storm.jpg',np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)]),[1,90]);raise SystemExit
    import torch,upscale as U
    torch.set_num_threads(4);a,b=U.weights('realesr-general-x4v3.pth'),U.weights('realesr-general-wdn-x4v3.pth');net=U.Compact();net.load_state_dict({k:a[k]*.4+b[k]*.6 for k in a});net.eval();rnd=np.random.default_rng(1)
    for n,(f,s,N,c,xr) in J.items():
        if len(sys.argv)>1 and n not in sys.argv:continue
        F=read(f,s,N);Y,_=track(F,*xr);v=Out(n+'.mp4')
        for k in range(N):
            cx=c[0]+(c[1]-c[0])*k/N;x0=int(cx-1080/K/2)-8;y0=max(0,int(Y[k]-YW/K)-8);x0=min(x0,1920-624);q=F[k][y0:,x0:x0+624];x=torch.from_numpy(q[:,:,::-1].copy()).permute(2,0,1)[None].float()/255
            with torch.inference_mode():r=net(x)[0].permute(1,2,0).numpy()
            r=cv2.resize(np.clip(r[:,:,::-1]*255,0,255).astype('u1'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);u=plate(None,cx,Y[k],(r,(2.,x0,y0))).astype('f4');p=plate(F[k],cx,Y[k]).astype('f4');im=finish(np.clip(u*.6+p*.4+rnd.normal(0,2.2,(1920,1080,1)),0,255),Y[k]);v.add(im)
            if k%6==0:print(n,k,flush=True)
        v.end();print(n+'.mp4',flush=True)
    print('STORM DONE')

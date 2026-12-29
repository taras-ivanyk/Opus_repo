"""real NASA footage, two spots cleaned: the edge of NASA's own caption box in the sky (spb_up) and the name of a gas company on a trailer (spb), followed while the camera tilts"""
import cv2,numpy as np,subprocess
def run(src,out,fn):
    c=cv2.VideoCapture(src);n=0;p=None
    while 1:
        ok,f=c.read()
        if not ok:break
        f=fn(f,n)
        if p is None:p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{f.shape[1]}x{f.shape[0]}','-r','30000/1001','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        p.stdin.write(f.tobytes());n+=1
    p.stdin.close();p.wait();print(out,n)
def sky(f,n):
    a=2033;w=60;f[40:300,a-w:a]=f[40:300,a+1:a+1+w][:,::-1];return f
T={}
def trailer(f,n):
    x0,x1,y0,y1=2040,2300,1660,1745                          # the part of the trailer that is followed
    if n==0:T.update(t=f[y0:y1,x0:x1].copy(),d=(0,0),on=True)
    if not T['on']:return f
    dx,dy=T['d'];h=y1-y0;w=x1-x0;ya,xa=max(0,y0+dy-6),max(0,x0+dx-20);z=f[ya:min(1920,y1+dy+44),xa:x1+dx+20]
    vis=min(h,z.shape[0]-2)
    if vis<16:T['on']=False;return f
    v=0;l=(0,0)
    if vis>=20:r=cv2.matchTemplate(z,T['t'][:vis],cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(r)
    if v<.75:
        if n<3:print('lost',n,v)
        # the trailer leaves the picture at the bottom: try its upper part alone
        for k in(60,44,30,20):
            if z.shape[0]<=k:continue
            r=cv2.matchTemplate(z,T['t'][:k],cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(r)
            if v>.8:break
        else:T['on']=False;print('gone at frame',n,'score %.2f'%v);return f
    T['d']=(xa+l[0]-x0,ya+l[1]-y0);dx,dy=T['d']
    for a,b,c,d in((2166,2214,1682,1701),):
        a+=dx;b+=dx;c+=dy;d=min(1920,d+dy)
        if c>=1920 or d-c<2:continue
        L=f[c:d,a-7:a-1].astype('f4').mean(1);R=f[c:d,b+1:b+4].astype('f4').mean(1);u=np.clip((np.arange(b-a)-(b-a-10))/10.,0,1)[None,:,None];q=L[:,None]*(1-u)+R[:,None]*u;q=q+np.random.default_rng(n).normal(0,1.2,q.shape[:2]+(1,));f[c:d,a:b]=np.clip(q,0,255).astype('u1')
    return f
import sys
if len(sys.argv)<2:run('spb_up_raw.mp4','spb_up.mp4',sky)
run('spb_raw.mp4','spb.mp4',trailer)

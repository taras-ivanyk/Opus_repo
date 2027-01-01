import cv2,numpy as np,subprocess
src='/home/user/Opus_repo/shorts/work/L02-digging/src/62_b_freefall.mp4'; out='/tmp/claude-0/s/550954152888/scratchpad/dig_D/ff.mp4'
c=cv2.VideoCapture(src)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
last=None;miss=0;n=0
while True:
    ok,f=c.read()
    if not ok: break
    h=cv2.cvtColor(f[450:800,750:1350],cv2.COLOR_BGR2HSV)
    m=((h[:,:,1]<50)&(h[:,:,2]>170)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    best=None
    for ct in cv2.findContours(m,0,2)[0]:
        x,y,w,hh=cv2.boundingRect(ct)
        if 150<w<340 and 25<hh<110 and cv2.contourArea(ct)>0.5*w*hh and (best is None or w*hh>best[2]*best[3]): best=(x+750,y+450,w,hh)
    if best: last=best
    else: miss+=1
    n+=1
    if last:
        x,y,w,hh=last
        # paint the printed white label with the dark cloth around it
        a,b,cc,d=x-6,y-6,x+w+6,y+hh+6
        msk=np.zeros(f.shape[:2],np.uint8); msk[b:d,a:cc]=255
        f=cv2.inpaint(f,msk,5,cv2.INPAINT_NS)
        f[b:d,a:cc]=(f[b:d,a:cc]*0.45).astype(np.uint8)
        f[b-8:d+8,a-8:cc+8]=cv2.GaussianBlur(f[b-8:d+8,a-8:cc+8],(0,0),3)
        for (a,b,cc,d) in [(x-105,y+8,x-15,y+hh+10),(x+20,y+hh+62,x+w-20,y+hh+112)]:
            a,b,cc,d=max(0,a),max(0,b),min(1920,cc),min(1080,d)
            if cc>a and d>b: f[b:d,a:cc]=cv2.GaussianBlur(f[b:d,a:cc],(0,0),4)
    f=cv2.resize(f[0:860,276:1805],(1920,1080),interpolation=cv2.INTER_LANCZOS4)
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print(n,'missed',miss)

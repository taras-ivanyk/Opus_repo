"""a03.jpg, the real NASA photo of the satellite on its tether in 1996: the satellite drifts away from the boom, the tether grows with it -> r_tether.mp4   satdrift.py SECONDS [preview seconds ...]
Nothing is invented: satellite and tether are the light of the photo itself, moved over its own dark background."""
import sys,cv2,numpy as np,subprocess
LEN=float(sys.argv[1]);a=cv2.imread('a03.jpg').astype('f4');H,W=a.shape[:2];k=2.56;yy,xx=np.mgrid[0:H,0:W].astype('f4');g=a.max(2)
m=(cv2.GaussianBlur(g,(0,0),1.5)<np.median(g)+9).astype('f4');m=cv2.erode(m,np.ones((9,9)));w=cv2.GaussianBlur(m,(0,0),60);bg=np.dstack([cv2.GaussianBlur(a[...,c]*m,(0,0),60)/np.maximum(w,1e-3) for c in range(3)])
L=np.clip(a-bg-2.5,0,None);rx,ry,ax,ay=419.*k,288.*k,765.*k,240.*k                                             # the light of the things alone; ring of the boom, point where the tether meets the satellite
sat=L*((xx>742*k)&(xx<885*k)&(yy>165*k)&(yy<300*k))[...,None];sat[:,:int(768*k)]*=(np.abs(yy[:,:int(768*k)]-ay)>9*k)[...,None] if 0 else 1;teth=L*((xx>=rx)&(xx<748*k)&(yy>225*k)&(yy<300*k))[...,None];rest=L-L*((xx>=rx)&(xx<885*k)&(yy>165*k)&(yy<300*k))[...,None]
rg=np.random.default_rng(2);S=1920/W;ez=lambda u:u*u*(3-2*u)
def frame(t):
    u=min(1,t/LEN);u=.75*u+.25*(1-(1-u)**2);X=(590+222*u)*k;Y=ry+(ay-ry)*(X-rx)/(ax-rx);s=1.22-.3*u;q=(742*k-ax)*s+X                            # X,Y = where the satellite is now, s = its size
    M=np.float32([[s,0,X-ax*s],[0,s,Y-ay*s]]);o=cv2.warpAffine(sat,M,(W,H),flags=cv2.INTER_LINEAR);r=(748*k-rx)/(q-rx);xs=rx+(xx-rx)*r;ys=(288*k+(240-288)*k*(xs-rx)/(ax-rx))+(yy-(ry+(Y-ry)*(xx-rx)/(X-rx)));l=cv2.remap(teth,xs,ys,cv2.INTER_LINEAR,borderValue=0)*((xx>=rx)&(xx<=q+4))[...,None]
    f=np.maximum(rest,np.maximum(o,l))+bg;z=S*(1.+.07*t/LEN);f=cv2.warpAffine(f,np.float32([[z,0,960-W/2*z],[0,z,540-(H/2-40)*z-20]]),(1920,1080),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);return np.clip(f*1.12+cv2.GaussianBlur(rg.normal(0,1,(1080,1920)).astype('f4'),(0,0),.7)[...,None]*3.,0,255).astype('u1')
if sys.argv[2:]:
    for i,t in enumerate(sys.argv[2:]):cv2.imwrite(f'/tmp/claude-0/s/550954152888/scratchpad/t_tether_{i+1}.jpg',frame(float(t)),[1,92])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','r_tether.mp4'],stdin=subprocess.PIPE)
    for i in range(int(LEN*24)+3):p.stdin.write(frame(i/24).tobytes())
    p.stdin.close();p.wait()

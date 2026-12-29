"""hook: the real ant, as big as an elephant, in the savanna, a tourist looks up at it.  hero.py [seconds ... preview]"""
exec(open('scene.py').read())
bg=load('bg1.png');m=cv2.imread('man.png',-1).astype('f4');m[...,:3]*=m[...,3:]/255
def tourist(o,k,x,foot):                                     # k = scale, x = middle of the man, foot = where his shoes stand (the last bit is hidden by grass)
    M=np.float32([[k,0,x-866*k],[0,k,foot-1868*k]]);c=cv2.warpAffine(cv2.GaussianBlur(m,(0,0),.36/k),M,(W,H),flags=cv2.INTER_LINEAR);a=c[...,3]/255;h=46*k/.45;g=np.clip((gy-(foot-h*(.75+.5*GN)))/(h*.25),0,1);S=np.exp(-((gx-x-70*k)/(150*k))**2-((gy-foot+6*k)/(20*k))**2)*.5;o=o*(1-S[...,None]);a=a*(1-g);q=np.divide(c[...,:3],np.maximum(c[...,3:]/255,1e-3));return o*(1-a[...,None])+np.clip(q,0,255)*a[...,None]
lo=np.clip((gy-985)/500,0,1)**1.3*9
def frame(t):
    dx,dy=wind(W,H,t,1);b=cv2.remap(bg,(gx-dx*lo).astype('f4'),(gy-dy*lo*.4).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    i=min(185.,140+t*18);o=stand(b,i,.88,-28,793);o=tourist(o,.47,962,1246);z=1.0+.030*t;CX,CY=.5*W,.52*H;return np.clip(cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR),0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(540,960),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','hero.mp4'],stdin=subprocess.PIPE)
    for n in range(61):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

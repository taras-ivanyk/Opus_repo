import subprocess,numpy as np,cv2
FPS=24
class Out:
    def __init__(s,f,crf=12):s.p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf',str(crf),'-preset','medium','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
    def add(s,im):s.p.stdin.write(np.clip(im,0,255).astype('u1').tobytes())
    def end(s):s.p.stdin.close();s.p.wait()
def ease(x):x=min(1,max(0,x));return x*x*x*(x*(6*x-15)+10)
def frames(f,fps=24):
    c=cv2.VideoCapture(f);r=c.get(5);L=[]
    while True:
        ok,i=c.read()
        if not ok:break
        L.append(i)
    return [L[min(len(L)-1,round(k*r/fps))] for k in range(int(len(L)*fps/r))]

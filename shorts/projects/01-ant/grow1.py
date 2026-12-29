"""the ant in the savanna grows from a dot to 5 metres while the tourist watches.  grow1.py [seconds ... preview]"""
src=open('hero.py').read().split('lo=np.clip(')[0];exec(src)
def frame(t):
    u=np.clip((t-.08)/.80,0,1);u=u*u*(3-2*u);s=np.exp(np.log(.035)*(1-u)+np.log(.88)*u);s*=1+(.030*np.exp(-(t-.88)/.10)*np.sin((t-.88)*34) if t>.88 else 0)
    fx,fy=430,1180;o=stand(bg,min(185.,138+t*18),s,fx-520*s,fy-440*s,haze=9);o=tourist(o,.47,962,1246);z=1.02+.05*t;CX,CY=.5*W,.56*H;return np.clip(cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR),0,255).astype('u1')
A=sys.argv[1:]
if A:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in A]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','grow1.mp4'],stdin=subprocess.PIPE)
    for n in range(42):p.stdin.write(frame(n/30).tobytes())
    p.stdin.close();p.wait()

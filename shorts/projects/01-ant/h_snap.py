"""opening: the giant ant stands beside a tourist, its legs tremble and snap in the first second.  hero2.py [seconds ... preview]"""
import sys as _t;_b=_t.argv[1:];_t.argv=['x'];_s2=open('snap.py').read().split("if __name__=='__main__':")[0].replace("from giant import seg","from giant import seg\nSX,SY=-28,793").replace("1.10+.05*t,.44*W,.56*H","1.03+.03*t+.24*(lambda u:u*u*(3-2*u))(np.clip((t+.30)/.45,0,1)),.40*W,.585*H").replace("o=np.clip(o,0,255).astype('u1')\n    for x,y,vx","o=np.clip(tourist(o,.47,962,1246),0,255).astype('u1')\n    for x,y,vx",1)
_h=open('hero.py').read();_h=_h[_h.index("m=cv2.imread('man.png'"):_h.index("lo=np.clip(")];exec(_s2);exec(_h.replace("m=cv2.imread","mm_=cv2.imread").replace("m[...,:3]*=m[...,3:]/255","mm_[...,:3]*=mm_[...,3:]/255").replace("cv2.GaussianBlur(m,","cv2.GaussianBlur(mm_,"))
T0=.95
for d_ in DU:d_['a']*=.42;d_['y']+=40;d_['r1']*=.75
def fr(t):return frame(t-T0+.05).astype('u1')
if __name__=='__main__':
    if _b:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(fr(float(t)),(360,640),interpolation=cv2.INTER_AREA) for t in _b]),[1,90])
    else:
        from multiprocessing import Pool
        cv2.setNumThreads(1);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','h_snap.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as q:
            for x in q.imap(fr,[n/24 for n in range(64)]):p.stdin.write(x.tobytes())
        p.stdin.close();p.wait()

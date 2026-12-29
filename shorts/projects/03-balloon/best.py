"""the balloon filled with nothing as it should be: it shoots out of the clouds and climbs into the dark blue sky, uncrushed.  best.py [seconds ... preview]"""
import sys;_a=sys.argv[1:];sys.argv=['hook.py'];_s=open('hook.py').read();exec(_s[:_s.index("NG=cv2.GaussianBlur")])
bg=load('../10/hi_bg.png').astype('f4');cl=load('../09/mt_bg.png').astype('f4');lum=sm(cl.mean(2),1.5);y0_=int(.60*H);CL=np.dstack([cl[y0_:],np.zeros((H-y0_,W),'f4')]);ca=np.clip((lum[y0_:]-95)/95,0,1);ca=ca*ca*(3-2*ca)*np.clip((gy[y0_:]-y0_)/170,0,1);CL[...,:3]*=ca[...,None];CL[...,3]=ca
G=np.clip(sm(D,1.),0,None)*ball[...,None]*1.35+((np.clip(rr/R,0,1)**7*86+np.clip(rr/R,0,1)**2*13)*np.clip((R+2-rr)/3,0,1))[...,None]*np.float32([1.,.93,.86])                                                          # glass on a dark sky: its light and a bright rim
ra=np.clip((np.abs(sm(D,.7)).max(2)-9)/26,0,1)*(1-np.clip((R-2-rr)/4,0,1))*(gy<Y(690))*(np.abs(gx-X(292))<X(345)-X(292));RP=np.dstack([im*ra[...,None],ra]).astype('f4')
def frame(t):
    z=1.16-.05*t;o=cv2.warpAffine(bg,np.float32([[z,0,.5*W*(1-z)-10*t],[0,z,.5*H*(1-z)+95*np.clip(t/2.4,0,1)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    s=.87-.03*t;e=1-np.exp(-t/.55);an=np.deg2rad(3.2*np.sin(t*1.9+.4));c,n=np.cos(an)*s,np.sin(an)*s;px,py=CX,CY+60;dx,dy=9*np.sin(t*1.6),470*(1-e)-62-24*t+6*np.sin(t*5);M=np.float32([[c,-n,px-c*px+n*py+dx],[n,c,py-n*px-c*py+dy]]);wp=lambda a:cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)
    l=wp(RP);o=o*(1-l[...,3:])+l[...,:3];b=wp(B);o=o*(1-b[...,3:])+b[...,:3];o=o+wp(G.astype('f4'));sx,sy=M@np.array([X(209),Y(293),1.]);d=np.hypot(gx-sx,gy-sy);o=o+(np.exp(-(d/(34+9*np.sin(t*6)))**2)*150+np.exp(-np.abs(gx-sx)/70)*np.exp(-((gy-sy)/3.2)**2)*70+np.exp(-np.abs(gy-sy)/70)*np.exp(-((gx-sx)/3.2)**2)*70)[...,None]*np.float32([.9,.96,1.])
    for k,(q0,v,sc,ox) in enumerate(((-250,2500,1.75,-60),(560,1750,1.35,120),(1180,1500,1.5,-90))):                                      # the clouds fall behind
        yy=q0+v*t+260*t*t
        if yy<H+40:l=cv2.warpAffine(CL,np.float32([[sc,0,.5*W*(1-sc)+ox],[0,sc,yy]]),(W,H),flags=cv2.INTER_LINEAR);l=cv2.GaussianBlur(l,(0,0),sigmaX=3,sigmaY=17);o=o*(1-l[...,3:])+l[...,:3]
    return np.clip(o,0,255).astype('u1')
if _a:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(324,576),interpolation=cv2.INTER_AREA) for t in _a]),[1,90])
else:
    from multiprocessing import Pool
    cv2.setNumThreads(1);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','best.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as q:
        for x in q.imap(frame,[n/24 for n in range(62)]):p.stdin.write(x.tobytes())
    p.stdin.close();p.wait()

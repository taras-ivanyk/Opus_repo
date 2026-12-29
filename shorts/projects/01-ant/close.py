"""closer views of the giant: legs (its thin legs next to the tourist) and body (the body sinks, the legs give way).  close.py legs|body [seconds ... preview]"""
exec(open('scene.py').read())
mode=sys.argv[1];A_=sys.argv[2:]
m=cv2.imread('man.png',-1).astype('f4')
if mode=='legs':
    z0=1.42;b0=load('bg1.png');bg=cv2.warpAffine(b0,np.float32([[z0,0,-.30*W],[0,z0,1010-979*z0]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);far=np.clip((1230-gy)/260,0,1)[...,None];bg=(cv2.GaussianBlur(bg,(0,0),3.2)*far+bg*(1-far))
    S_,AX,AY,F0,SEC=1.62,-462,672,138,2.4
else:
    bg=load('bg2.png');S_,AX,AY,F0,SEC=.97,-92,1102,136,2.6
bg=bg.astype('f4');a0=m[...,3]/255
def man(o,k,x,foot,hid=46):
    M=np.float32([[k,0,x-866*k],[0,k,foot-1868*k]]);c=cv2.warpAffine(cv2.GaussianBlur(np.dstack([m[...,:3]*a0[...,None],a0]),(0,0),.30/k) if k<1 else np.dstack([m[...,:3]*a0[...,None],a0]),M,(W,H),flags=cv2.INTER_LINEAR);h=hid*k/.45;g=np.clip((gy-(foot-h*(.75+.5*GN)))/(h*.2),0,1);S=np.exp(-((gx-x-70*k)/(150*k))**2-((gy-foot+6*k)/(20*k))**2)*.5;o=o*(1-S[...,None]);return o*(1-c[...,3:]*(1-g)[...,None])+c[...,:3]*(1-g)[...,None]
hz=979 if mode=='body' else 1010;lo=np.clip((gy-(1320 if mode=='body' else 1030))/500,0,1)**1.3*(9 if mode=='body' else 12)
def frame(t):
    dx,dy=wind(W,H,t,1);b=cv2.remap(bg,(gx-dx*lo).astype('f4'),(gy-dy*lo*.4).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);i=min(185.,F0+t*(20 if mode=='legs' else 19))
    if mode=='legs':
        o=stand(b,i,S_,AX,AY,hide=54,haze=11);o=man(o,.70,742,1462);z,CX,CY=1.0+.035*t,.55*W,.62*H
    else:
        u=np.clip((t-.25)/1.9,0,1);u=u*u*(3-2*u);sh=1.4*np.sin(t*37)*u;o=stand(b,i,S_,AX,AY,hide=58,haze=13,sink=58*u+sh,bow=16*u);o=o*(1-a0[...,None])+bg*a0[...,None];z,CX,CY=1.0+.035*t,.42*W,.66*H
    return np.clip(cv2.warpAffine(o,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR),0,255).astype('u1')
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(540,960),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p',mode+'2.mp4'],stdin=subprocess.PIPE)
    for n in range(int(SEC*24)+2):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

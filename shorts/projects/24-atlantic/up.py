"""Enlarges the small sources with Real-ESRGAN (run with .cache/ai/bin/python from work/24-atlantic): photos of 960-1280 pixels and 60 frames of the trawler (1280x720, only the part that is shown)."""
import sys,glob,os,cv2,numpy as np,torch,subprocess;sys.path.insert(0,'../../tools');import upscale as U
torch.set_num_threads(4)
J=[('src/cm/USS_Ohio*','ohio',3,.5,'general'),('src/cm/Wea00800_1.jpg','wave',2.5,1.,'general'),('src/cm/*132467725*','walk',4,.5,'general'),('src/cm/Bridge_between_two*','iceland_bridge',4,.5,'general'),('src/cm/Bridge_over_the_Atlantic*','iceland_sign',4,.5,'general')]
for g,n,s,d,m in J:
    o=f'src/{n}_up.jpg'
    if not os.path.exists(o):im=cv2.imread(glob.glob(g)[0]);r=U.upscale(im,m,s,d);cv2.imwrite(o,r,[1,95]);print(o,r.shape,flush=True)
if not os.path.exists('trawler_up.mp4'):                          # ship at x .5 of the frame; window 420 x 720
    a,b=U.weights('realesr-general-x4v3.pth'),U.weights('realesr-general-wdn-x4v3.pth');net=U.Compact();net.load_state_dict({k:a[k]*.6+b[k]*.4 for k in a});net.eval()
    c=cv2.VideoCapture('trawler.mp4');i=0;p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1260x1920','-r','25','-i','-','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p','trawler_up.mp4'],stdin=subprocess.PIPE)
    while True:
        ok,f=c.read()
        if not ok:break
        i+=1
        if not 14<=i<100 or i%2:continue                          # 25 frames a second are shown twice as fast: every second frame is enough
        f=f[:,392:864];x=torch.from_numpy(f[:,:,::-1].copy()).permute(2,0,1)[None].float()/255
        with torch.inference_mode():r=net(x)[0].permute(1,2,0).numpy()
        r=np.clip(r[:,:,::-1]*255,0,255).astype('u1');p.stdin.write(cv2.resize(r,(1260,1920),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close();p.wait();print('trawler_up.mp4',i,flush=True)
print('UP DONE')

"""A real photo of the whole Earth becomes a slowly turning globe: the disc is read as a sphere and turned around its axis.  globe.py PHOTO OUT.mp4 SECONDS RADIUS CENTRE_Y DEG0 DEG1 [preview]
RADIUS and CENTRE_Y are output pixels (1080x1920), DEG0..DEG1 how far it turns (18 degrees at most, the back side is not in the photo). A plain full-disc photo on black is enough, for example GOES or Himawari.
The globe is 2 x RADIUS wide, so a "line" in the edit from x = 90 to 990 fits RADIUS 450 exactly.
When the photo has a glow around the disc, EDGE=70 globe.py ... finds the real rim (brightness 0-255)."""
import sys,cv2,numpy as np,subprocess
f,out,sec,R,cy,d0,d1=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8]);W,H=1080,1920
im=cv2.imread(f);g=cv2.GaussianBlur(im.max(2),(0,0),2)>int(__import__('os').environ.get('EDGE',14));ys,xs=np.where(cv2.morphologyEx(g.astype('u1'),cv2.MORPH_OPEN,np.ones((25,25),'u1')));x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();X,Y,r=(x0+x1)/2,(y0+y1)/2,((x1-x0)+(y1-y0))/4;print('disc',X,Y,r,'aspect',(x1-x0)/(y1-y0))
r*=.997;yy,xx=np.mgrid[0:H,0:W].astype('f4');u=(xx-W/2)/R;v=(yy-cy)/R;q=u*u+v*v;inside=q<1;lat=np.arcsin(np.clip(v,-1,1));c=np.cos(lat);lon=np.arcsin(np.clip(u/np.maximum(c,1e-3),-1,1))
edge=np.clip((1-np.sqrt(q))*R/1.6,0,1)[...,None]
k=r/R;src=im if k<1.3 else cv2.GaussianBlur(im,(0,0),.42*k)
def frame(d):
    l=np.clip(lon-np.deg2rad(d),-1.50,1.50);sx=(X+np.sin(l)*c*r).astype('f4');sy=(Y+v*r).astype('f4');o=cv2.remap(src,sx,sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f4')
    # the limb keeps its own light: the shade of the original disc stays where the Sun put it
    return np.where(inside[...,None],o*edge,0)
glow=np.exp(-np.clip((np.sqrt(q)-1)*R,0,None)/16)*(q>=.985);G=np.dstack([glow*92,glow*58,glow*24])*.9
if len(sys.argv)>8:cv2.imwrite('preview.jpg',np.hstack([cv2.resize(np.clip(np.maximum(frame(d),G*(1-edge)),0,255).astype('u1'),(405,720),interpolation=cv2.INTER_AREA) for d in(d0,(d0+d1)/2,d1)]));sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE);N=int(sec*30)+2
for n in range(N):p.stdin.write(np.clip(np.maximum(frame(d0+(d1-d0)*n/N),G*(1-edge)),0,255).astype('u1').tobytes())
p.stdin.close();p.wait()

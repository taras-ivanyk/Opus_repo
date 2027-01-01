"""Takes the word off the dark edge of the parachute (canopy.mp4, seconds 0 to 4): dark parts are smoothed with a wide median"""
import cv2,numpy as np,subprocess,os
p=os.path.dirname(os.path.abspath(__file__))+'/src/';c=cv2.VideoCapture(p+'canopy.mp4')
o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',p+'canopy2.mp4'],stdin=subprocess.PIPE)
for i in range(100):
    k,f=c.read()
    if not k:break
    y0,y1,x0,x1=250,900,40,620;r=f[y0:y1,x0:x1];m=cv2.medianBlur(r,35);d=(m.max(2)<62).astype('f4');d=cv2.GaussianBlur(cv2.erode(d,np.ones((3,3))),(0,0),2)[...,None];f[y0:y1,x0:x1]=(r*(1-d)+m*d).astype('u1');o.stdin.write(f.tobytes())
o.stdin.close();o.wait()

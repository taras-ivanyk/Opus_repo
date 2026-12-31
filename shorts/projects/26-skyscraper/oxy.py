"""src/p9409990o.jpg: gloves, oxygen bottle and tube out of the photo of a mountaineer (Pexels 9409990). The crop starts below the eyes, so no face has to be painted over. Enlarged twice with Real-ESRGAN; the depth map is cut the same way."""
import sys,cv2;sys.path.insert(0,'../../tools')
import upscale as U
x0,y0,x1,y1=640,1456,1500,2816
a=cv2.imread('src/p9409990.jpg')[y0:y1,x0:x1];o=U.upscale(a,'general',2.,.3);cv2.imwrite('src/p9409990o.jpg',o,[1,95])
d=cv2.imread('src/p9409990.depth.png',0)[y0:y1,x0:x1];cv2.imwrite('src/p9409990o.depth.png',cv2.resize(d,(o.shape[1],o.shape[0]),interpolation=cv2.INTER_CUBIC));print(o.shape)

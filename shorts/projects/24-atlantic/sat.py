"""Satellite pictures for sink.py out of one Landsat 8 scene (public domain, USGS/NASA): LC08_L1TP_047027_20210529_20210608_01_T1, 29 May 2021, bands 2 3 4 5 (30 m) and 8 (15 m) from the public archive gs://gcp-public-data-landsat.
sat.py BANDFOLDER (needs rasterio) -> src/l8_near.png (12 x 20 km, 15 m), src/l8_mid.png (26 x 45 km, 15 m), src/l8_far.png (60 x 94 km, 20 m) and the water in the same three cuts (l8_*_w.png, from the infrared band 5: water is black there).
.cache/ai/bin/python sat.py up -> src/l8_near_x4.jpg (3.75 m, Real-ESRGAN)"""
import sys,cv2,numpy as np
E0,N0=528200.,5300700.
if sys.argv[1]=='up':
    sys.path.insert(0,'../../tools');import torch,upscale as U
    torch.set_num_threads(4);im=cv2.imread('src/l8_near.png');r=U.upscale(im,'general',4,.5);cv2.imwrite('src/l8_near_x4.jpg',r,[1,95]);print(im.shape,r.shape);raise SystemExit
import rasterio
from rasterio.windows import from_bounds
ID=sys.argv[1].rstrip('/')+'/LC08_L1TP_047027_20210529_20210608_01_T1_B';X0,X1,Y0,Y1=482000.,542000.,5228000.,5322000.;sun=np.sin(np.radians(60.73))
def band(b,res):
    with rasterio.open(f'{ID}{b}.TIF') as d:
        a=d.read(1,window=from_bounds(X0-7.5,Y0-7.5,X1-7.5,Y1-7.5,d.transform),out_shape=(int((Y1-Y0)/res),int((X1-X0)/res)),resampling=rasterio.enums.Resampling.bilinear,boundless=False).astype('f4');print(b,d.crs,d.res,a.shape,'empty',round(float((a==0).mean()),3));return (a*2e-5-.1)/sun
B=[band(b,30.) for b in (2,3,4)];nir=band(5,30.);pan=band(8,15.);H,W=pan.shape
up=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);rgb=np.dstack([up(b-np.percentile(b[::4,::4],.4)*.93) for b in B]);p=pan-np.percentile(pan[::4,::4],.4)*.80;lo=up(cv2.resize(p,(W//2,H//2),interpolation=cv2.INTER_AREA));rgb=np.clip(rgb,.0015,None)*np.clip(np.maximum(p,.002)/np.maximum(lo,.002),.6,1.7)[...,None]        # sharper with the 15 m band
im=np.clip(255*1.06*np.clip(rgb/np.array([.235,.27,.27],'f4'),0,1.5)**.60,0,255);g=im.mean(2,keepdims=True);im=np.clip(g+(im-g)*1.12,0,255)
w=np.clip((.085-up(nir))/.035,0,1)*255                              # water
def cut(e,n,we,hn,name,res=15.):
    x,y=int(round((e-X0)/15)),int(round((Y1-n)/15));q,m=[a[y:y+int(hn/15),x:x+int(we/15)] for a in (im,w)]
    if res!=15.:s=(int(we/res),int(hn/res));q,m=[cv2.resize(a,s,interpolation=cv2.INTER_AREA) for a in (q,m)]
    cv2.imwrite(f'src/l8_{name}.png',np.clip(q,0,255).astype('u1'));cv2.imwrite(f'src/l8_{name}_w.png',np.clip(m,0,255).astype('u1'));print(name,q.shape)
cut(E0-6000,N0+10000,12000,20000,'near');cut(E0-13000,N0+21000,26000,45000,'mid');cut(X0,Y1,60000,94000,'far',20.)

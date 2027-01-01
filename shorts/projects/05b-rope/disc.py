"""The Earth seen from 35,786 km: true colour pictures made from the raw data of the weather satellite GOES-16 (NOAA, public domain), 2 September 2019, hurricane Dorian off Florida.  disc.py prepares small true colour files;
bands 1, 2 and 3 (blue, red, near infrared), green after the usual recipe 0.45 red + 0.10 infrared + 0.45 blue, the blue veil of the air roughly taken off"""
import numpy as np,cv2,sys,glob,os
RAW='goes/'                                                          # the .npy files of goes.py
def true(a,g=2.05):
    a=a.astype('f4')/50000.;b,r,v=a[...,0],a[...,1],a[...,2];gr=.45*r+.10*v+.45*b
    b=np.clip(b-.060,0,None)*1.07;gr=np.clip(gr-.036,0,None)*1.04;r=np.clip(r-.013,0,None)*1.015
    o=np.clip(np.stack([b,gr,r],-1),0,1.1)**(1/g)*1.05;o=np.where(o>.8,.8+.24*np.tanh((o-.8)/.24),o);l=o.mean(-1,keepdims=True);o=l+(o-l)*1.34
    o=np.clip(o,0,1);o=o*(1-.16*(1-o)*1.);return (np.clip(o,0,1)*255).astype('u1')
if __name__=='__main__':
    os.makedirs('disc',exist_ok=True)
    for f in sorted(glob.glob(RAW+'*.npy')):
        o='disc/'+os.path.basename(f)[7:11]+'.png'
        if os.path.exists(o):continue
        a=np.load(f);cv2.imwrite(o,true(cv2.resize(a,(1356,1356),interpolation=cv2.INTER_AREA)))
    cv2.imwrite('disc/full.png',true(np.load(RAW+'20192451700.npy')))

"""Paints two stripes of sun glint out of the NASA photo: only the soft light of the stripe goes, the clouds in it stay."""
import cv2,numpy as np
im=cv2.imread('GSFC_20171208_Archive_e001016_orig.jpg').astype('f4');h,w=im.shape[:2]
for P in ([(2010,790),(2075,790),(2260,1190),(2160,1200)],[(2470,800),(2530,800),(2680,1210),(2590,1215)],[(2235,1180),(2300,1160),(2330,1300),(2270,1310)]):
    m=np.zeros((h,w),'u1');cv2.fillPoly(m,[np.int32(P)],1);lo=cv2.GaussianBlur(im,(0,0),9);bg=lo.copy()
    for y in np.where(m.any(1))[0]:
        x=np.where(m[y])[0];a,b=x[0]-26,x[-1]+26;l=np.sort(lo[y,a-46:a],0)[6:26].mean(0);r=np.sort(lo[y,b:b+46],0)[6:26].mean(0);k=np.linspace(0,1,b-a+1)[:,None];bg[y,a:b+1]=l*(1-k)+r*k
    M=cv2.GaussianBlur(cv2.dilate(m,np.ones((25,25),'u1')).astype('f4'),(0,0),13)[...,None];ex=np.clip(cv2.GaussianBlur(im,(0,0),13)-cv2.GaussianBlur(bg,(0,0),9),0,None);im=im-ex*M*.96
cv2.imwrite('earth14.jpg',np.clip(im,0,255).astype('u1'),[1,96]);a=cv2.imread('GSFC_20171208_Archive_e001016_orig.jpg')[700:1400,1900:2800];cv2.imwrite('t1.jpg',np.hstack([a,np.clip(im,0,255).astype('u1')[700:1400,1900:2800]]))

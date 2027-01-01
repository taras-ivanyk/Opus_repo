import sys
from PIL import Image
src,out,cy=sys.argv[1],sys.argv[2],float(sys.argv[3])
im=Image.open(src).convert('RGB');w,h=im.size;ch=min(h,round(w*9/16));cw=min(w,round(ch*16/9))
x=(w-cw)//2;y=max(0,min(h-ch,round(h*cy-ch/2)))
im.crop((x,y,x+cw,y+ch)).save(out,quality=94);print(out,cw,ch)

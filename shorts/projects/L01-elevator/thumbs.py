import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
Y=(255,214,64);W=(255,255,255);ft=lambda s:ImageFont.truetype('../../.cache/fonts/BarlowCondensed-800.ttf',s)
def base(f,z,cx,cy,gain=1.,flip=False):
    a=Image.open(f).convert('RGB')
    if flip:a=a.transpose(Image.FLIP_LEFT_RIGHT)
    w=a.width/z;h=w*9/16;x=min(max(0,cx*a.width-w/2),a.width-w);y=min(max(0,cy*a.height-h/2),a.height-h)
    a=np.asarray(a.crop((int(x),int(y),int(x+w),int(y+h))).resize((1280,720),Image.LANCZOS)).astype('f4')*gain
    return Image.fromarray(np.clip(a,0,255).astype('u1'))
def put(im,t,xy,s,c,anchor='la'):
    sh=Image.new('L',im.size,0);ImageDraw.Draw(sh).text((xy[0],xy[1]+6),t,255,font=ft(s),anchor=anchor,stroke_width=10,stroke_fill=255);sh=sh.filter(ImageFilter.GaussianBlur(14));im.paste((0,0,0),(0,0),sh.point(lambda v:int(v*.85)))
    ImageDraw.Draw(im).text(xy,t,c,font=ft(s),anchor=anchor,stroke_width=5,stroke_fill=(8,8,12))
def arrow(im,p,q,c=Y):
    p,q=np.array(p,float),np.array(q,float);e=(q-p)/np.linalg.norm(q-p);n=np.array([-e[1],e[0]])
    for col,g in (((8,8,12),10),(c,0)):
        d=ImageDraw.Draw(im);d.line([tuple(p-e*g*.4),tuple(q-e*40)],fill=col,width=30+g);d.polygon([tuple(q+e*g*1.3),tuple(q-e*(62+g*.5)+n*(44+g)),tuple(q-e*(62+g*.5)-n*(44+g))],fill=col)
a=base('ph/thumb2.png',1.4,.79,.36,1.1);put(a,'HEAVIER',(580,160),215,W);put(a,'THAN THE',(580,352),118,W);put(a,'SUN',(580,440),255,Y);arrow(a,(800,150),(520,30));a.save('thumbs/1.jpg',quality=92)
b=base('ph/thumb1.png',2.3,.49,.45,1.25);put(b,'SNAPS ON',(50,5),163,W);put(b,'ITS OWN',(690,5),163,Y);b.save('thumbs/2.jpg',quality=92)
c=base('ph/climber.png',1.6,.68,.42,1.08);put(c,'7.5 DAYS',(650,150),185,Y);put(c,'ONE WAY',(650,330),185,W);c.save('thumbs/3.jpg',quality=92)
s=Image.new('RGB',(3*160+40,110),(24,24,24))
for i in range(3):s.paste(Image.open(f'thumbs/{i+1}.jpg').resize((160,90),Image.LANCZOS),(10+i*170,10))
s.save('thumbs/small.jpg',quality=92)
L=Image.new('RGB',(1280,1100));[L.paste(Image.open(f'thumbs/{i+1}.jpg').resize((640,360)),(i%2*640,i//2*360)) for i in range(3)];L.paste(s,(0,740));L.save('/tmp/claude-0/s/550954152888/scratchpad/th.jpg')

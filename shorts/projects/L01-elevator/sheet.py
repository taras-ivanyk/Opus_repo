import json,subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont
S=json.load(open('shots_merged.json'));u=[s for s in S if not s['src'].startswith(('ph/','d_'))];ft=ImageFont.truetype('../../.cache/fonts/BarlowCondensed-600.ttf',20)
im=Image.new('RGB',(8*240,((len(u)+7)//8)*158),(20,20,20));d=ImageDraw.Draw(im)
for i,s in enumerate(u):
    if s['src'].endswith('mp4'):subprocess.run(['ffmpeg','-y','-v','error','-ss',str(s['in']+1.2),'-i',s['src'],'-frames:v','1','-vf','scale=240:135:force_original_aspect_ratio=increase,crop=240:135','/tmp/q.jpg']);f='/tmp/q.jpg'
    else:f=s['src']
    a=Image.open(f).convert('RGB');k=max(238/a.width,134/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1)).crop((0,0,238,134));im.paste(a,(i%8*240,i//8*158));d.text((i%8*240+3,i//8*158+134),f"{s['at']} {s['src'][:14]}",(255,255,255),font=ft)
im.save('look.jpg',quality=82)

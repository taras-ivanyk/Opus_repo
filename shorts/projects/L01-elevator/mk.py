"""The shot list, tied to the lines of script.txt -> shots_merged.json, sources.json.  Footage found by the helpers and its licences: part_a/b/c.json."""
import json,os,re
src={}
for p in 'abc':src.update(json.load(open(f'part_{p}.json'))['sources'])
S=[]
def V(at,f,i=.2,**k):S.append(dict(at=str(at),src=f+'.mp4',**{'in':i},**k))                 # footage
def P(at,f,a=1.,b=1.1,**k):S.append(dict(at=str(at),src=f,**{'in':0},zoom=[a,b],**k))        # real photo
def G(at,n,a=1.,b=1.1,**k):P(at,f'ph/{n}.png',a,b,**k)                                      # generated photo
D=lambda at,n,i=0:V(at,'d_'+n,i)                                                            # diagram to scale
E=dict(zoom=[1.12,1.18])                                                                    # views of the Earth with black borders
# 1 the cable that snapped
P('1','nph/9605284_orig.jpg',1.,1.,py=[.82,.4]);P('1+2.4','a02.jpg',1.1,1.);P('2','a03.jpg');P('3','a04.jpg',1.12,1.);P('4','a05.jpg',1.,1.1)
G('5','platform',1.12,1.);V('6','a06');D('7','climb');V('7+3.7','f04',.2);V('8','a07',0,speed=.86);V('9+1.7','e05b',0)
# 2 an elevator with no building
V('10','a08',zoom=1.22,py=.15);P('11+2','px30082138.jpg',1.,1.05,py=[.88,.27]);V('11+5.6','a09',0);G('11+7.9','tower',1.1,1.);V('12','a10',zoom=[1.05,1.08]);V('13','a12',0,speed=.78)
V('14','a14c',.1,**E);V('15','c08c',2.1,zoom=[1.05,1.12]);V('16','c05',0,speed=.9,**E);D('17','reach');V('17+4.5','a17',1);P('18','px5504455.jpg',1.05,1.2,px=.25,py=.45)
D('19','both');D('20','both',5.8);V('20+2','a21',.6);D('20+4.1','both',10.9);G('21','nightcable',1.,1.1);V('22','a22')
# 3 what one kilogram costs
V('23','a24');V('24+1.2','a25',zoom=[1.,1.06]);D('25','wire');D('27','reach',4);D('28','taper');D('29','formula');V('30','f01',.2,py=.62);D('30+3.8','ask')
V('31','b05');V('32','b06',**E);P('33','vest.jpg',1.05,1.2,py=.33);V('34','b07c',0,speed=.6,zoom=1.65,px=.42,py=.8);V('35','f05',0);V('36','b08');V('37','f02');D('38','list')
# 4 one atom
D('39','tube');P('40','px320335.jpg',1.,1.14,py=.55);P('41','cnt.jpg',1.,1.05,py=[.7,1.]);P('42','a30.jpg',1.15,1.2,px=.18,py=[.05,1.]);G('43','ribbon');D('43+4.1','whole');D('44','bars')
V('46+3.7','a23',0,speed=.76,zoom=[1.3,1.4],py=0.);V('48','b11');V('49','b19');D('49+4','flaw');D('50+1.2','bars2');V('51','b21');V('52','b14',0,speed=.9);D('52+3.8','flaws')
# 5 the climb
G('53','hangdusk',1.,1.14);V('55','b23');V('56','b24c',0);V('56+6.2','b25');V('57','b26');D('58','robot');V('58+3.35','b27');V('59','b28');V('60','f03',.5,speed=1.4);V('60+2.4','c14',**E)
V('61','e03',0);G('61+2.8','cabin');D('62','climbfar');V('62+3.05','c02',1.3);V('63','e02');V('64','c03',.1,**E);P('65','p_iss.jpg');P('66','p_floating.jpg',1.,1.1,py=.55);G('67','cabinfloor');V('68','c04',0,speed=.71,**E);D('69','drop');D('70','mark')
# 6 everything in the way
G('71','lookdown');D('72','layer');V('74','c09');V('74+2.9','c10',.35);V('75','c11',.3);D('75+3.2','ship');G('77','holes');G('78','thumb1')
D('79','wrap');D('80','cut');G('81','fallsea');P('81+1.9','p_meteor.jpg',3.2,3.5,px=.67,py=.59);P('81+4.1','px4792290.jpg',1.,1.08,py=.6)
# 7 where it would work
P('82','p_globe.jpg',1.,1.12,py=.45);V('83','e04',1.5);P('83+2.3','p_earthfar.jpg',py=.1);V('84','c18',**E);V('85','c07');D('86','moon');P('87','p_moonjump.jpg')
D('88','result');V('89','c19',0,speed=.93);V('90','c20',.5);D('91','stars');P('92','p_earthmoon.jpg')

def key(a):n,_,s=re.sub(r'\s','',a).partition('+');return int(n),float(s or 0)
assert [key(s['at']) for s in S]==sorted(key(s['at']) for s in S)
json.dump(S,open('shots_merged.json','w'),indent=0)
W='work/L01-elevator'
for n,t in [('reach 6','distance to the satellite'),('both 13.5','cable down and out'),('mark 6.5','23,500 km'),('cut 4.5','cable cut low down'),('taper 8','cable thicker towards the orbit, width exaggerated'),('wrap 6.2','cable winding around the Earth as in the films')]:
    src[f"d_{n.split()[0]}.mp4"]=dict(licence='public domain (NASA)',**{'from':f'GSFC_20171208_Archive_e002012, GOES-13 full disk, NASA/NOAA; to scale, own drawing: {t}','url':'https://images.nasa.gov/details/GSFC_20171208_Archive_e002012','cmd':f'(in {W}) scale_wide.py {n}'})
for n,t in [('tube 6','perfect nanotube'),('flaw 8','nanotube with one atom in the wrong place')]:src[f"d_{n.split()[0]}.mp4"]=dict(licence='own work',**{'from':f'own drawing, atoms in their true places: {t}','url':'','cmd':f'(in {W}) nanotube.py {n}'})
src['d_cup.mp4']=dict(licence='AI: FLUX.2 klein 4B (Apache-2.0), generated for this video',**{'from':'ph/dropped.png, the cup cut out and dropped','url':'','cmd':f'(in {W}) dropcup.py'})
src['d_robot.mp4']=dict(licence='AI: FLUX.2 klein 4B (Apache-2.0), generated for this video',**{'from':'ph/robotclimb.png, the robot cut out and moved up its cable','url':'','cmd':f'(in {W}) climbrobot.py'})
src['nph/9605284_orig.jpg']=dict(src['a01.jpg'],cmd=f'.cache/venv/bin/python tools/nasa.py get 9605284 {W}/nph')
src['a30.jpg']=dict(licence='public domain (NASA)',**{'from':'0302060: NASA concept art of a space elevator, 2000, artist Pat Rawlings; an invented brand name and the NASA emblem on two tanks painted out','url':'https://images.nasa.gov/details/0302060','cmd':f'.cache/venv/bin/python tools/nasa.py get 0302060 {W}/nph; (in {W}) python -c "import cv2,numpy as np;a=cv2.imread(\'nph/0302060_orig.jpg\');m=np.zeros(a.shape[:2],\'u1\');cv2.circle(m,(2637,648),82,255,-1);cv2.fillPoly(m,[np.array([[1277,2600],[1345,2628],[1405,2830],[1322,2808]])],255);cv2.imwrite(\'a30.jpg\',cv2.inpaint(a,m,9,cv2.INPAINT_TELEA))"'})
src['e01.mp4']={'licence':'Pexels','from':'pexels 18969594: old library, shelves full of books','url':'https://www.pexels.com/video/18969594/','cmd':f'.cache/venv/bin/python tools/pexels.py cut 18969594 3 5 {W}/e01.mp4'}
PX=lambda i,t,a,n,f:{'licence':'Pexels','from':f'pexels {i}: {t}','url':f'https://www.pexels.com/video/{i}/','cmd':f'.cache/venv/bin/python tools/pexels.py cut {i} {a} {n} {W}/{f}.mp4'}
src['e02.mp4']=PX(4511374,'Tokyo with the Skytree, drone',39.3,6.6,'e02');src['e03.mp4']=PX(4712005,'Rainbow Bridge and Tokyo in the evening, drone',.5,4.6,'e03');src['e04.mp4']=PX(4354919,'floor display of a lift',1,6,'e04')
src['e05.mp4']=dict(src['b05.mp4'],**{'from':'GSFC_20160212_SDO_m12144_Year6: the whole Sun, SDO','cmd':f'.cache/venv/bin/python tools/nasa.py cut GSFC_20160212_SDO_m12144_Year6 17 6.5 {W}/e05.mp4'})
src['e05b.mp4']=dict(src['e05.mp4'],cmd=src['e05.mp4']['cmd']+'; the hard left and right edge of the square picture faded to black');src['a14b.mp4']=dict(src['a14.mp4'],cmd=re.sub(r' [\d.]+ [\d.]+ (\S+)$',f' 200 7 {W}/a14b.mp4',src['a14.mp4']['cmd']));src['a14c.mp4']=dict(src['a14b.mp4'],cmd=src['a14b.mp4']['cmd']+'; ffmpeg eq=contrast=1.3:saturation=1.35:brightness=-0.03');src['c08c.mp4']=dict(src['c08.mp4'],cmd=src['c08.mp4']['cmd']+'; the same clip with more contrast and colour (ffmpeg eq)')
src['b24c.mp4']=dict(src['b24.mp4'],cmd=src['b24.mp4']['cmd']+f'; (in {W}) fix6.py heli',**{'from':src['b24.mp4']['from']+'; the cable under it is drawn'});src['b07c.mp4']=dict(src['b07.mp4'],cmd=src['b07.mp4']['cmd']+f'; (in {W}) fix6.py ship',**{'from':src['b07.mp4']['from']+'; one logo blurred'})
src['d_mug.mp4']=dict(licence='AI: FLUX.2 klein 4B (Apache-2.0), generated for this video',**{'from':'ph/mug1.png cut out, falling in front of a real NASA photo of the Earth (S84-27018, the astronaut covered)','url':'https://images.nasa.gov/details/S84-27018','cmd':f'(in {W}) fix6.py mug'})
for n,l,t in [('wire',11.2,'steel wire let down until it snaps, heights true'),('formula',3.6,'formula and inputs of our calculation'),('list',6.2,'the four results'),('bars',10.4,'strength of the materials'),('bars2',2.8,'strength of the nanotube with one wrong atom'),('ship','6.9 sat=2.0 go=3.5 hit=5.7','the ship pulls the cable aside'),('ask',4,'a bag of sugar on the cable, the question'),('drop',6,'at 400 km the station flies past, what is let go falls; on a real photo of the Earth (GSFC_20171208_Archive_e002012, NASA/NOAA)'),('stars',5.4,'stars')]:src[f'd_{n}.mp4']=dict(licence='own work',**{'from':'own drawing: '+t,'url':'','cmd':f'(in {W}) draw.py {n} {l}'})
for n,l,t in [('whole',3.2,'the whole 100,000 km, true scale'),('flaws',4.4,'mistakes along the cable'),('layer',8.2,'low satellites crossing the cable, heights to scale'),('moon',6.3,'cable from the Moon towards the Earth, true scale'),('result',6.4,'result for the Moon')]:src[f'd_{n}.mp4']=dict(licence='public domain (NASA)' if n!='result' else 'own work',**{'from':'own drawing on a real photo'+(' of the Earth (GSFC_20171208_Archive_e002012, NASA/NOAA)' if n!='result' else ' of the Moon (c07.mp4, Pexels 5509496)')+': '+t+(', the Moon from Pexels 5509496' if n=='moon' else ''),'url':'https://images.nasa.gov/details/GSFC_20171208_Archive_e002012','cmd':f'(in {W}) draw.py {n} {l}'})
for i,f,t in [(5504455,'px5504455.jpg','satellite dishes on orange roofs'),(30082138,'px30082138.jpg','candle, ink and a letter on a desk'),(320335,'px320335.jpg','steel strings inside a grand piano'),(9099796,'vest.jpg','body armour vest; the brand patch covered by a plain one, numbers removed (vest.py)'),(4792290,'px4792290.jpg','hand lifting one of two sheets of white paper')]:src[f]=dict(licence='Pexels',**{'from':f'pexels photo {i}: {t}','url':f'https://www.pexels.com/photo/{i}/','cmd':f"curl -L -A Mozilla/5.0 -o {W}/px{i}.jpg https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg"+(f'; (in {W}) vest.py' if f=='vest.jpg' else '')})
src['f01.mp4']=PX(6546261,'sugar poured out of a paper bag',.3,5,'f01');src['f02.mp4']=PX(5987613,'sugar falling on sugar cubes',2,4.6,'f02');src['f03.mp4']=PX(5080921,'view out of a glass lift high above a city',26.5,5,'f03')
src['f04.mp4']=dict(licence='public domain (NASA)',**{'from':'KSC ART II Cause Way Launch low angle: Artemis II lift-off, 1 April 2026','url':'https://images.nasa.gov/details/KSC ART II Cause Way Launch low angle','cmd':f'.cache/venv/bin/python tools/nasa.py cut "KSC ART II Cause Way Launch low angle" 47 4 {W}/f04.mp4'})
src['p_meteor.jpg']=dict(licence='public domain (NASA)',**{'from':'NHQ202508030001: meteor over a forest, 30 s exposure, 3 August 2025','url':'https://images.nasa.gov/details/NHQ202508030001','cmd':f'.cache/venv/bin/python tools/nasa.py get NHQ202508030001 {W}; renamed p_meteor.jpg'})
ZI='AI: Z-Image Turbo (Apache-2.0), generated for this video'
src['d_climb.mp4']=dict(licence=ZI,**{'from':'ai_clips/cabin_2048.webp, a cabin on its cable above the clouds: the cabin cut out and moved up the cable, the place behind it filled from the same picture','url':'https://huggingface.co/Tongyi-MAI/Z-Image-Turbo','cmd':f'tools/matte.py {W}/ai_clips/cabin_2048.webp {W}/ai_clips/cabin_matte.png; (in {W}) climb.py near 3.9'})
src['d_climbfar.mp4']=dict(licence=ZI,**{'from':'the same cabin, small, in front of a real NASA photo: iss038e007550, the edge of the Earth over the sea (public domain)','url':'https://images.nasa.gov/details/iss038e007550','cmd':f'.cache/venv/bin/python tools/nasa.py get iss038e007550 {W}/nph; (in {W}) climb.py far 3.3'})
src['f05.mp4']=dict(licence='public domain (NASA)',**{'from':'GSFC_20160519_SPB_m12262_Balloons: launch of a super pressure balloon in Wanaka, New Zealand, 17 May 2016; cropped, the caption of the film stays outside. Its load cords are PBO, sold as Zylon: ntrs.nasa.gov/citations/20070017848','url':'https://images.nasa.gov/details/GSFC_20160519_SPB_m12262_Balloons','cmd':f'.cache/venv/bin/python tools/nasa.py cut GSFC_20160519_SPB_m12262_Balloons 3.55 4.2 {W}/raw.mp4; ffmpeg -i raw.mp4 -vf crop=2540:1430:874:490,scale=1920:1080 {W}/f05.mp4'})
src['cnt.jpg']=dict(licence='CC BY 3.0',credit='CSIRO ScienceImage 1074, "Carbon nanotubes being spun to form a yarn", CC BY 3.0',**{'from':'Wikimedia Commons, CSIRO ScienceImage 1074: carbon nanotubes being spun to form a yarn, electron microscope, 2005; three black scan lines removed','url':'https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_1074_Carbon_nanotubes_being_spun_to_form_a_yarn.jpg','cmd':'the 1920 pixel version of the page, columns 1277, 1437 and 1597 filled from both sides'})
src['d_result.mp4']=dict(licence='own work',**{'from':'own drawing on two real photos, the Earth (GSFC_20171208_Archive_e002012, NASA/NOAA) and the Moon (c07.mp4, Pexels 5509496): the same bag of sugar on the same steel cable, 100,000 Suns against 8 tonnes','url':'https://images.nasa.gov/details/GSFC_20171208_Archive_e002012','cmd':f'(in {W}) draw.py result 6.4'})
J={j['name']:(f,j) for f in ('photos.json','photos2.json','photos3.json','photos4.json','photos5.json','photos6.json') for j in json.load(open(f))}
for s in S:
    if s['src'].startswith('ph/'):
        n=s['src'][3:-4];src[s['src']]={'licence':'AI: FLUX.2 klein 4B (Apache-2.0), generated for this video','cmd':f'tools/photo.py {W}/{J[n][0]} {W}/ph_orig, then tools/upscale.py','prompt':J[n][1]['prompt'],'seed':J[n][1].get('seed')}
use={s['src'] for s in S};json.dump({k:v for k,v in src.items() if k in use},open('sources.json','w'),indent=1,ensure_ascii=False)
u=[s['src'] for s in S];print(len(S),'missing files',[x for x in use if not os.path.exists(x)],'without source',[x for x in use if x not in src]);print('double',{x:u.count(x) for x in use if u.count(x)>1});print('unused',sorted(k for k in src if k not in use))

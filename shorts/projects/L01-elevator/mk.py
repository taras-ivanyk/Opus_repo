import json
S=[];src={}
for p in 'abc':
    d=json.load(open(f'part_{p}.json'));S+=d['shots'];src.update(d['sources'])
def key(a):
    a=str(a);n,_,s=a.partition('+');return (int(n),float(s or 0))
drop=set("17 18 19 19+3.3 20 20+5.9 28 37 40+3.2 43 44 50 54 58 69 69+3.2 70 72 74 77 71 73+3 79 81 83 83+3.2 91 5".split())
S=[s for s in S if s['at'] not in drop]
Z=lambda n,at,a=1.0,b=1.1,**k:dict(at=at,src=f'ph/{n}.png',zoom=[a,b],**k); D=lambda n,at,i=0:dict(at=at,src=f'd_{n}.mp4',**{'in':i})
S+=[D('reach','17'),D('both','19'),dict(at='20',src='a21.mp4',**{'in':0.2}),D('both','20+2.6',8.5),dict(at='21',src='a19.mp4',**{'in':0}),
    dict(at='5',src='a20.jpg',zoom=[1.95,2.1],py=.62),
    Z('cableup','28'),Z('sugar','37',1.35,1.5),Z('ribbon','43'),Z('worldmodel','44'),Z('drift','50'),Z('nightcable','54'),Z('farclimber','58'),D('mark','69'),
    Z('lookdown','70'),D('layer','71'),Z('nightcable','72',1.25,1.12),Z('storm','74'),Z('platform','74+2.6',1.2,1.05),Z('drift','77',1.3,1.15),D('cut','79'),Z('counterweight','81'),Z('lab','83',1.2,1.05),Z('cableup','83+3',1.25,1.4),
    Z('paper','80+5.5'),Z('desk1895','91',1.3,1.2)]
dropsrc={'b01.mp4','b02.mp4','b10.mp4','b13.mp4','b16.mp4','b22.mp4','b29.mp4','c12.mp4','c15.mp4'}
S=[s for s in S if s['src'] not in dropsrc and not(s['at'] in('78+3.4','81'))]
S+=[D('reach','27',5.5),Z('taper','28+3.6'),Z('pianowire','40'),Z('counterweight','43+3.5'),Z('teststand','46+3'),D('both','52',4.4),Z('shaft','60'),dict(at='78',src='c16.mp4',speed=.72,**{'in':0}),Z('worldmodel','82+2.6',1.25,1.15),Z('hangdusk','81')]
for s in S:
    if s['src'] in ('a14.mp4','a15.mp4','a19.mp4','c03.mp4','c04.mp4','c05.mp4','c14.mp4','c16.mp4','c18.mp4','b06.mp4'):s['zoom']=[1.12,1.18]
S=[s for s in S if not(s['at']=='80+5.5' and s['src']=='c13.mp4')]
S.sort(key=lambda s:key(s['at']));json.dump(S,open('shots_merged.json','w'),indent=0)
for n,t in [('reach','distance to the satellite'),('both','cable down and out'),('mark','23,500 km'),('cut','cable cut low down'),('layer','low satellites')]:src[f'd_{n}.mp4']=dict(licence='public domain (NASA)',**{'from':f'GSFC_20171208_Archive_e002012, GOES-13 full disk, NASA/NOAA; to scale, own drawing: {t}','url':'https://images.nasa.gov','cmd':f'scale_wide.py {n}'})
import os
for s in S:
    if s['src'].startswith('ph/'):src.setdefault(s['src'],{'licence':'AI: FLUX.2 klein 4B (Apache-2.0), generated for this video','cmd':'photos.json / photos2.json'})
json.dump(src,open('sources.json','w'),indent=1,ensure_ascii=False)
u=[s['src'] for s in S];print(len(S),'missing files',[x for x in set(u) if not os.path.exists(x)],'without source',[x for x in set(u) if x not in src]);print('double',{x:u.count(x) for x in u if u.count(x)>1})

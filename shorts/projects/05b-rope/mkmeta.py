"""meta.json and sources.json"""
import json
M=json.load(open('../../music.json'))['tracks'];T=json.load(open('edit.json'))['music']['file'].split('/')[-1][:2]
d='''Hang a steel cable from a satellite, ride it up like an elevator, no rocket needed. It sounds so simple. Here is why the cable cannot even carry itself.
The whole story in eight minutes: "Why We Still Can't Build a Space Elevator", today at 16:05 CET on this channel.

HOW IT WAS CALCULATED (the same numbers as in the long film)
Steel: 5 GPa, one of the strongest wires you can buy, 7,900 kg per cubic metre. Hung up here on Earth, it snaps at about 65 km. Let down from the satellite itself it would last longer, because things weigh less up there: about 8,000 km. That is still more than 27,000 km short.
Thicker towards the top: every piece is made just strong enough for what hangs below it, no safety margin, the rotation of the Earth included. Start with 2 mm, a normal pencil lead. About 1,000 km up the cable is as thick as a person is tall, at 5,500 km it is wider than the Earth, and at 36,000 km it is nine times as wide as the orbit of Neptune. "Solar system" means the planets, out to Neptune.
Carbon nanotubes: strong enough on paper. The longest ones ever grown are about 55 cm (2013) and up to 65 cm (2019). A real cable would have to be spun from countless short tubes, and nobody can do that yet without losing most of the strength. The complete cable would also need a second half beyond the satellite, as a counterweight.

WHAT IS REAL AND WHAT IS NOT
Real: the satellite over the Earth is Syncom IV, photographed from the Space Shuttle in 1984 (NASA). The Earth from 36,000 km was made from the raw data of the weather satellite GOES-16 (NOAA), 2 September 2019, with hurricane Dorian off Florida. The Earth under the snapping cable was filmed from the International Space Station (NASA). The grey microscope picture shows real nanotubes being pulled into a thread. The bridge (Brooklyn Bridge), the hook, the steel, the pencil, the microscope, the tailor and the man at sunset are stock pictures from Pexels.
The station on its cables is NASA concept art from 2000 (artist: Pat Rawlings); we put it in front of the real Earth of GOES-16.
Drawn by us, true to scale: the cable in all its sizes, the satellite, the wire beside Mount Everest and the orbits of the planets. Only thin cables, the satellite and the dots of the planets are drawn larger than they are. No AI-generated pictures. The voice is synthetic.

SOURCES
Taper of a steel cable, about 10^33 in area: N. Pugno 2006, arxiv.org/abs/cond-mat/0601668
Longest nanotubes: Tsinghua University, chemistryworld.com (6365.article, 2013) and tsinghua.edu.cn/en/info/1245/5206.htm (2019)
Height of the stationary orbit, 35,786 km: en.wikipedia.org/wiki/Geostationary_orbit
GOES-16 data: registry.opendata.aws/noaa-goes

PICTURE CREDIT
CSIRO ScienceImage 1074, "Carbon nanotubes being spun to form a yarn", CC BY 3.0 (creativecommons.org/licenses/by/3.0), black scan lines removed

MUSIC
'''+M[T]['credit']+'''

What next: a landing on Jupiter, or stopping a hurricane with a bomb?

#shorts #space #science #spaceelevator #engineering'''
F=[("A satellite that stays above one spot is about 36,000 km up","en.wikipedia.org/wiki/Geostationary_orbit: 35,786 km; own calculation (calc.py) 35,786 km"),
("65 km of the best steel you can buy snap under their own weight","own calculation as in the long film: 5 GPa / (7,900 kg/m3 x 9.81) = 64.5 km, 65.2 km with fading gravity; Scifer wire 5 GPa, Bhadeshia and Harada; laboratory record 7 GPa: pubmed.ncbi.nlm.nih.gov/25238372; en.wikipedia.org/wiki/Specific_strength"),
("65 km of 2 mm wire weigh 1.6 tonnes","own calculation: 3.14 mm2 x 65 km x 7,900 kg/m3 = 1,613 kg"),
("Hook text: nothing on it, it snaps anyway","the same calculation; also a cable of constant thickness let down from the satellite snaps, after about 8,300 km (calc.py)"),
("A pencil lead is 2 mm thin","staples.com: Staedtler Norica 2 mm, usual 2 to 2.2 mm; penciltalk.org: 2.0 mm in a standard pencil"),
("By the top the cable is wider than the solar system (orbit of Neptune)","area ratio about 1.7 x 10^33 for steel: N. Pugno, arxiv.org/abs/cond-mat/0601668 and pugno.dicam.unitn.it/NP_PDF/124-AA09.pdf; own calculation with the steel of the long film 1.69 x 10^33, so 4.1 x 10^16 in width: 2 mm become 8.2 x 10^13 m = 549 AU, the orbit of Neptune is 60 AU across (30.07 AU from the Sun, nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html)"),
("Wider than the Earth from 5,470 km up","calc.py, the same calculation; 12,742 km"),
("On paper carbon nanotubes are strong enough","100 GPa, 1,300 kg/m3: area ratio 1.9 in Pugno 2006, arxiv.org/abs/cond-mat/0601668; an elevator needs at least about 50 GPa: techradar.com 1323426"),
("The longest nanotube is about as long as an arm","chemistryworld.com/news/nanotubes-grow-to-record-lengths/6365.article: 550 mm, 2013; tsinghua.edu.cn/en/info/1245/5206.htm: up to 650 mm, 2019; searched again on 1 January 2027, nothing longer found. Arm of a man of 1.80 m from shoulder to finger tip: 0.44 of the height = 79 cm (Drillis and Contini 1966, en.wikipedia.org/wiki/Anthropometry)"),
("The view from 36,000 km","NOAA GOES-16, 75.2 W, 2 September 2019, 13:00 to 18:50 UTC, bands 1, 2 and 3 of ABI-L2-MCMIPF: registry.opendata.aws/noaa-goes"),
("The satellite is Syncom IV, which went to the stationary orbit","images.nasa.gov/details/41d-32-0067 (STS-41-D, 31 August 1984); en.wikipedia.org/wiki/Syncom"),
("NASA concept, 2000","images.nasa.gov/details/0302060, artist Pat Rawlings")]
json.dump(dict(title="You Can't Hang a Cable From Space",description=d,tags=["space elevator","steel cable","satellite","carbon nanotubes","geostationary orbit","physics","engineering","space","science","science explained","solar system"],category="EDUCATION",ai=False,facts=[dict(claim=a,source=b) for a,b in F]),open('meta.json','w'),indent=1,ensure_ascii=False)
px=lambda i,t,c,k='video':{"licence":"Pexels","from":f"pexels {i}: {t}","url":f"https://www.pexels.com/{k}/{i}/","cmd":c}
ph=lambda i,o,h:f"curl -o src/p{i}.jpg https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg, height {h} pixels -> src/{o}.jpg, tools/depth.py"
S={
"opener.mp4":{"licence":"public domain (NASA)","from":"jsc2022m000172_Earth_in_4K_Expedition_65_Edition, 474-478 s, turned by 180 degrees; the steel cable is an own drawing, wire by wire","url":"https://images.nasa.gov/details/jsc2022m000172_Earth_in_4K_Expedition_65_Edition","cmd":"tools/nasa.py cut jsc2022m000172_Earth_in_4K_Expedition_65_Edition 474 4 src/e65a.mp4; gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp -o rope.so rope.c -lm; python opener.py 2.0"},
"src/sat.jpg":{"licence":"public domain (NASA)","from":"41d-32-0067: Syncom IV communications satellite over the coast of Angola, 31 August 1984","url":"https://images.nasa.gov/details/41d-32-0067","cmd":"original, rows 120-4100, columns 60-4040, 2880 pixels; tools/depth.py"},
"view.mp4":{"licence":"public domain (NOAA)","from":"GOES-16 full disc, 2 September 2019, 13:00-18:50 UTC, true colour from bands 1, 2, 3","url":"https://registry.opendata.aws/noaa-goes","cmd":"goes.py 2019 245 13 18 1 (reads s3 noaa-goes16/ABI-L2-MCMIPF); disc.py; goesfilm.py view 1.917"},
"dive.mp4":{"licence":"public domain (NOAA)","from":"GOES-16 full disc, 2 September 2019, 17:00 UTC, the camera goes down along the white cable (own drawing) to the point below the satellite","url":"https://registry.opendata.aws/noaa-goes","cmd":"goesfilm.py dive 2.667"},
"down.mp4":{"licence":"own","from":"own drawing true to scale (Earth and distance) on the real GOES-16 picture (NOAA, public domain)","cmd":"space.py down 2.833"},
"wire.mp4":{"licence":"own","from":"own drawing, true heights: 65 km of steel wire and Mount Everest","cmd":"space.py wire 3.292"},
"grow.mp4":{"licence":"own","from":"own drawing true to scale: width of the steel cable against the Earth, 4,500 to 5,700 km up, on the real GOES-16 picture (NOAA, public domain)","cmd":"space.py grow 2.167"},
"solar.mp4":{"licence":"own","from":"own drawing true to scale: width of the steel cable against the orbits of the planets, 18,800 to 36,000 km up (size of the planets not to scale)","cmd":"space.py solar 2.917"},
"src/concept.jpg":{"licence":"public domain (NASA)","from":"0302060: NASA concept art of a space elevator, 2000, artist Pat Rawlings; detail, the painted Earth replaced by the real GOES-16 picture (NOAA, public domain)","url":"https://images.nasa.gov/details/0302060","cmd":"concept.py (from work/L01-elevator/a30.jpg, an invented brand name and the NASA emblem on two tanks painted out there); tools/depth.py"},
"src/coil.jpg":px(35551118,"steel wire rope on a reel",ph(35551118,'coil',2880),'photo'),
"free.mp4":px(6160043,"only the sky of this clip, 3.7-5.2 s, the crane hook is outside the frame; the bare steel cable in front of it is an own drawing, wire by wire","tools/pexels.py cut 6160043 3.5 4 src/hook.mp4; python taper.py free 1.5"),
"src/coils.jpg":px(36397791,"coils of steel wire in a storage yard, left part of the photo",ph(36397791,'coils',2600),'photo'),
"taper.mp4":{"licence":"public domain (NASA)","from":"jsc2023m000111_Earth_in_4K_Space_Station_Expedition_67_68_Edition, 304-308 s, turned by 180 degrees; the steel cable that gets thicker upwards is an own drawing, not to scale","url":"https://images.nasa.gov/details/jsc2023m000111_Earth_in_4K_Space_Station_Expedition_67_68_Edition","cmd":"tools/nasa.py cut jsc2023m000111_Earth_in_4K_Space_Station_Expedition_67_68_Edition 304 4 src/e67b.mp4; python taper.py taper 1.667"},
"src/lead.jpg":px(56902,"tip of a blue pencil, turned by 90 degrees, the plain grey background continued to the right and downwards","curl -o src/p56902.jpg https://images.pexels.com/photos/56902/pexels-photo-56902.jpeg; cv2.rotate 90 degrees clockwise, 900 pixels more on the right, 1300 below (last rows blurred, with grain), 75 %",'photo'),
"src/thick.jpg":px(35551117,"thick twisted steel wire ropes",ph(35551117,'thick',2400),'photo'),
"src/micro.mp4":px(4114797,"microscope, blue gloves, 1-5 s","tools/pexels.py cut 4114797 1 4 src/micro.mp4"),
"src/sem.jpg":{"licence":"CC BY 3.0","credit":"CSIRO ScienceImage 1074, \"Carbon nanotubes being spun to form a yarn\", CC BY 3.0","from":"Wikimedia Commons, CSIRO ScienceImage 1074: carbon nanotubes being spun to form a yarn, electron microscope, 2005; three black scan lines removed","url":"https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_1074_Carbon_nanotubes_being_spun_to_form_a_yarn.jpg","cmd":"copy of work/L01-elevator/cnt.jpg; tools/depth.py"},
"man.mp4":px(10994883,"man with outstretched arms at sunset, from behind; the camera moves in, the grass moves, own line of 65 cm along the arm",ph(10994883,'man',3199)+"; man.py 3.125 .55",'photo')}
json.dump(S,open('sources.json','w'),indent=1,ensure_ascii=False);print(len(d),'characters;',len(S),'sources')

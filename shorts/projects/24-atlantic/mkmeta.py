"""meta.json (facts of the first version from meta_v1.json, changed where the film changed) and sources.json."""
import json
m=json.load(open('meta_v1.json'));mus=json.load(open('../../music.json'))['tracks']['14']['credit']
KN='"Bridge between two continents" and "Bridge over the Atlantic Rim" by josef knecht, CC BY 3.0, via Wikimedia Commons';MI='"Bridge Between Continents Iceland Travel Photography" by Giuseppe Milo, CC BY 3.0, via Wikimedia Commons';SA='"Iceland - Thingvellir 15 - plate boundary fault line" by McKay Savage, CC BY 2.0, via Wikimedia Commons'
m['description']=f"""You can't build a bridge across the Atlantic: there is nothing to stand it on, and no calm water to float it on. The longest free span ever built is 2,023 metres (1915 Çanakkale Bridge, Turkey). From Canada to Ireland it is about 3,000 kilometres.

Standing: the Atlantic is 3,646 metres deep on average. Four Burj Khalifas (828 m each) stacked on the sea floor would still end 334 metres under water, so an average tower would have to be more than four times as tall as the tallest building on Earth. On the direct way some would be shorter and some even taller, because the sea there is up to about 4,400 metres deep.

Floating: bridges on pontoons do work, in lakes and fjords. But on 13 February 1979 a storm with waves of 3 to 4.6 metres sank the western half of the Hood Canal Bridge near Seattle. Nobody was hurt, and it was rebuilt. In the open Atlantic, west of Scotland, a research ship measured a single wave of 29.1 metres on 8 February 2000.

To be fair: no law of physics forbids a road on a chain of floating platforms. But the deepest one so far is moored in 2,900 metres of water, and you would need almost 1,500 of them in one line. The way over Greenland and Iceland is shallower, but it still has gaps of 280 to 430 kilometres.

Meanwhile the ocean grows by about two centimetres a year, along a rift that comes ashore on the Reykjanes peninsula in Iceland. The Bridge Between Continents there is a symbol: the plate boundary is a zone several kilometres wide, and the 15-metre footbridge crosses one of its cracks.

What is real: all bridges, ships, waves and places are real footage and real photos, but not all of them show the event in the sentence. The bridge at the beginning is an old railway bridge in the Florida Keys, the red tower belongs to the Golden Gate Bridge. The two highways on the lake are the floating bridges of Interstate 90 in Seattle. The road on the water seen from above is the Hood Canal Bridge itself, rebuilt (photo of 1998). The storm footage shows another storm at another walkway, both times. The satellite picture of Hood Canal (Landsat 8) is from 29 May 2021: the thick line on the rebuilt bridge, its western half going down and the bright blue of the fjord are drawn by us, and the rebuilt western half is taken out of the picture for it. The old photo shows a ship in the Bay of Biscay about 1940, not the wave of 29.1 metres. The crack in the ground was photographed at Thingvellir, the footbridge stands farther south on the same rift. The glowing rift is a NASA animation, much faster than the real thing.

Our own drawings: the line from Canada to Ireland; the bridge with towers down to the sea floor (to scale: depth, span and the four Burj Khalifas); the sinking half of the Hood Canal Bridge; the two waves at the harbour lighthouse of Port Tudy on the island of Groix, Brittany (its tower is 10 metres tall, both heights are to scale); the 15-metre line. The sky above some photos is continued, above the last one with clouds filmed on the coast of Iceland; the sea in front of the lighthouse comes from another clip.

Sources: NOAA, Eakins and Sharman, 2010 (ocean depths); HistoryLink.org and Washington State DOT (Hood Canal Bridge, 1979); N. P. Holliday et al., Geophysical Research Letters, 2006 (the 29.1 m wave); The Lighthouse Directory, ibiblio.org (tower of Port Tudy); USGS, This Dynamic Earth (the drift); Reykjanes UNESCO Global Geopark, Visit Iceland and Iceland Review (the rift and the footbridge).

Pictures: Pexels; NASA; U.S. Navy; NOAA Photo Library; Landsat 8 (USGS/NASA); {KN}; {MI}; {SA} (all cropped and enlarged, some continued at the edges).

Music: {mus}

What next: landing on Jupiter or stopping a hurricane with a bomb?

#shorts #science #engineering #bridge"""
m['ai']=False;F=[]
for f in m['facts']:
    c=f['claim']
    if c.startswith('Text hook: Washington'):continue                                      # not in the film any more
    if c.startswith("You'd need towers four"):f['source']+='. Drawing (depth.py), all to scale: 3,646 m of water, four times 828 m = 3,312 m, so the stack ends 334 m under the surface; bridge with the longest span of today, 2,023 m, towers 318 m above the water (height of the main cable, 334 m with the ornament on top): en.wikipedia.org/wiki/1915_%C3%87anakkale_Bridge, kgm.gov.tr'
    if c.startswith('The longest free span'):f['claim']='Text hook: LONGEST BRIDGE SPAN 2 km (2,023 m), ATLANTIC: 3,000 km (Canada to Ireland). Line on the globe: Cape Spear to Slea Head, 3,023 km along the great circle'
    if c.startswith('Out in the Atlantic'):f['source']+='. Drawing (waves.py): the tower of the lighthouse on the east breakwater of Port Tudy, Groix, is 10 m tall (33 feet; white, one narrow red band near the base, lantern and gallery red; light 11 m above the sea: ibiblio.org/lighthouse/frmbh.htm), 495 pixels in the photo at 1500 pixels width, so 49.5 pixels are one metre; 4.6 m, 5 m and 29.1 m are drawn with that'
    if c.startswith('The two sides'):f['claim']='The two sides keep moving apart (label: ABOUT 2 cm A YEAR)'
    F.append(f)
F+=[{'claim':'Label THESE HIGHWAYS FLOAT: Interstate 90 crosses Lake Washington in Seattle on two floating bridges','source':'practical.engineering/blog/2025/7/15/the-hidden-engineering-of-floating-bridges; historylink.org/file/2002 (Lacey V. Murrow Bridge)'},
 {'claim':'Label THE ATLANTIC, ABOUT 1940: merchant ship in front of a huge wave, Bay of Biscay','source':'NOAA Photo Library, wea00800, "1940 ca.", Atlantic Ocean, Bay of Biscay: photolib.noaa.gov/Collections/National-Weather-Service/Meteorological-Monsters/Surfs-Up/emodule/634/eitem/3318'},
 {'claim':'Label HOOD CANAL BRIDGE: the bridge in the picture is the real one, photo of 12 March 1998 (the submarine USS Ohio passes, it lies outside our crop)','source':'U.S. Navy photo: commons.wikimedia.org/wiki/File:USS_Ohio_(SSBN-726)_at_Hood_Canal_Bridge.jpg'},
 {'claim':'Labels AMERICA and EUROPE: the sign in the middle of the footbridge says "Welcome to N. America" on the left and "Welcome to Europe" on the right','source':'the photo itself (josef knecht, 23 November 2011)'}]
F.append({'claim':'Label WEST HALF SANK, 1979, and the drawing on the satellite picture','source':'historylink.org/file/5501: at about 7 a.m. on 13 February 1979 the western half of the bridge sank. The line lies on the real (rebuilt) bridge: sink.py finds it in the Landsat picture, mean deviation 3 m; middle of the bridge at 47.86 north, 122.62 west'})
F.append({'claim':'Label ATLANTIC, AVERAGE DEPTH 3,646 m','source':'Eakins and Sharman, Volumes of the World\'s Oceans from ETOPO1, NOAA 2010: Atlantic Ocean, average depth 3,646 m'})
m['facts']=F;m['tags']=['bridge','Atlantic Ocean','engineering','floating bridge','Hood Canal Bridge','megastructure','rogue wave','Iceland','plate tectonics','science explained'];json.dump(m,open('meta.json','w'),indent=1,ensure_ascii=False)
px=lambda i,t,k='video':{'licence':'Pexels','from':t,'url':f'https://www.pexels.com/{k}/{i}/'}
CM='https://commons.wikimedia.org/wiki/File:';NG='https://images.nasa.gov/details/'
PO='own drawing of two waves, true to scale, on a real photo of the lighthouse of Port Tudy, Groix, Brittany; sky continued, the sea in front from the clip Pexels 856204, foam of the drawn waves from the storm clip Pexels 1582317 (waves.py)'
S={'opener.mp4':px(9431639,'old railway bridge in the Florida Keys, 8.95-12.1 s, almost three times as fast, brighter (small.py)'),
'globe.mp4':{'licence':'public domain (NASA)','from':'one frame of the animation "Greenland hotspot track", own line on it (globe.py)','url':NG+'GSFC_20180801_Greenland_m13025_Hotspot','credit':'NASA Goddard Space Flight Center'},
'ggate.mp4':px(14623513,'tower of the Golden Gate Bridge from the air, 8.5-11.6 s'),'burjup.mp4':px(7168745,'the camera tilts up along the Burj Khalifa, 1.2-10.3 s, five times as fast'),
'depth.mp4':px(24862683,'own drawing true to scale: section through the Atlantic (depth.py); the Burj Khalifa is cut out of this photo (burjcut.py), sky and top of the sea from the clip Pexels 856204','photo'),
'src/float_full.jpg':px(28374671,'the two floating bridges of Interstate 90, Seattle; plain sky continued upwards (plates.py)','photo'),
'src/hood.jpg':{'licence':'public domain (U.S. Navy)','from':'Hood Canal Bridge, 12 March 1998 (lower right corner of the photo of USS Ohio, darker below its edge); enlarged with Real-ESRGAN (plates.py)','url':CM+'USS_Ohio_(SSBN-726)_at_Hood_Canal_Bridge.jpg'},
'storm1.mp4':px(1582317,'the biggest wave breaks over a walkway, another storm, 4.75-6.65 s, a little slower, enlarged with Real-ESRGAN, more contrast (storm.py)'),'storm2.mp4':px(1582317,'a wave swallows the walkway, another storm, 42.3-43.3 s, same treatment (storm.py)'),
'sink.mp4':{'licence':'public domain (USGS/NASA, Landsat 8)','from':'Hood Canal and its bridge from space, Landsat 8, scene LC08_L1TP_047027_20210529_20210608_01_T1, 29 May 2021, colours and sharpness from bands 2 3 4 5 8 (sat.py), close-up enlarged with Real-ESRGAN; bridge line, sinking half and bright fjord drawn by us, the rebuilt west half taken out (sink.py)','url':'https://storage.googleapis.com/gcp-public-data-landsat/LC08/01/047/027/LC08_L1TP_047027_20210529_20210608_01_T1/','credit':'USGS/NASA Landsat 8'},
'low.mp4':px(20207103,PO,'photo'),'high.mp4':px(20207103,PO,'photo'),
'src/wave.jpg':{'licence':'public domain (NOAA)','from':'merchant ship and a huge wave, Bay of Biscay, about 1940, NOAA Photo Library; enlarged with Real-ESRGAN, tone of an old print (small.py)','url':CM+'Wea00800,1.jpg'},
'dive.mp4':px(856204,'own drawing true to scale: the same section through the Atlantic, the camera goes down along one tower (depth.py dive); sky and top of the sea from this clip'),
'plates.mp4':{'licence':'public domain (NASA)','from':'animation "Greenland hotspot track": the plate boundary through Iceland, 7-9.1 s','url':NG+'GSFC_20180801_Greenland_m13025_Hotspot','credit':'NASA Goddard Space Flight Center'},
'icecoast.mp4':px(11980439,'coast of Iceland from the air, 11-12.7 s'),
'src/thingvellir.jpg':{'licence':'CC BY 2.0','from':'crack in the ground at Thingvellir, Iceland','url':CM+'Iceland_-_Thingvellir_15_-_plate_boundary_fault_line_(6571210667).jpg','credit':SA},
'src/walk_up.jpg':{'licence':'CC BY 3.0','from':'walkway of the Bridge Between Continents at sunset; enlarged with Real-ESRGAN','url':CM+'Bridge_Between_Continents_Iceland_Travel_Photography_(132467725).jpeg','credit':MI},
'src/sign_full.jpg':{'licence':'CC BY 3.0','from':'sign in the middle of the Bridge Between Continents; enlarged with Real-ESRGAN, boards continued downwards (plates.py)','url':CM+'Bridge_over_the_Atlantic_Rim_-_panoramio.jpg','credit':KN},
'bridge.mp4':{'licence':'CC BY 3.0','from':'the whole Bridge Between Continents; enlarged with Real-ESRGAN, the camera draws back, own line of 15 m, sky continued with clouds of the clip Pexels 11980439, rock continued at the bottom (plates.py)','url':CM+'Bridge_between_two_continents_-_panoramio.jpg','credit':KN}}
json.dump(S,open('sources.json','w'),indent=1,ensure_ascii=False);print(len(m['description']),len(m['facts']),len(S),len(','.join(m['tags'])))

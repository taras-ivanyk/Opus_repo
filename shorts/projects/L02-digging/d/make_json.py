"""drawings.json for the editor, out of pieces.py"""
import json,re,inspect,sys;sys.argv=['x'];import pieces
PX='Pexels licence (free, also commercial, no credit needed)'
S={'chalk':('Chalk cliffs of Etretat (the same chalk as in Sussex)','https://www.pexels.com/photo/spectacular-cliffs-of-etretat-in-normandy-29032545/',PX),
'rock':('Rock surface','https://www.pexels.com/photo/a-close-up-shot-of-a-rock-surface-11624970/',PX),'basalt':('Dark rock surface','https://www.pexels.com/photo/a-close-up-shot-of-a-rock-surface-11624977/',PX),
'granite':('Granite','https://www.pexels.com/photo/rough-surface-of-a-granite-stone-12106844/',PX),'green':('Green stone with veins','https://www.pexels.com/photo/dark-blue-green-gray-surface-with-cracks-7794473/',PX),
'salt':('Wall of the salt mine Salina Turda','https://www.pexels.com/photo/salty-walls-and-lamps-in-cave-of-mine-5207320/',PX),'lava':('Lava surface','https://www.pexels.com/photo/close-up-of-red-lava-magma-surface-14918662/',PX),
'web':('Lava from above','https://www.pexels.com/photo/close-up-of-lava-17732702/',PX),'ice':('Ice crystals','https://www.pexels.com/photo/full-frame-shot-of-snowflakes-326240/',PX),'frost':('Snow crystals','https://www.pexels.com/photo/crystals-of-snow-on-the-ground-during-winter-season-6608608/',PX),
'water':('Under water','https://www.pexels.com/photo/underwater-photography-of-deep-sea-932638/',PX),'sky':('Evening sky','https://www.pexels.com/photo/green-grass-field-with-dark-sky-1136454/',PX),'pipes':('Steel pipes','https://www.pexels.com/photo/wall-with-various-thick-shabby-pipes-6163727/',PX),
'ripple':('Dark water surface','https://www.pexels.com/photo/ripples-on-dark-water-surface-8891606/',PX),'worker':('Worker with helmet from behind','https://www.pexels.com/photo/back-view-of-a-worker-wearing-a-helmet-walking-by-a-machinery-16368437/',PX),
'empire':('Empire State Building','https://www.pexels.com/photo/empire-state-building-15106545/',PX),'lamp':('Old lantern','https://www.pexels.com/photo/black-and-brown-lantern-on-table-6145852/',PX),'rig':('Rig at sea','https://www.pexels.com/photo/steel-tower-rig-in-the-middle-of-the-ocean-5912225/',PX),
'ship':('Drill ship, darkened to an outline','https://www.pexels.com/photo/29190138/',PX),'earth':('Earth: NASA Blue Marble','https://www.npmjs.com/package/three-globe (earth-blue-marble.jpg)','NASA, public domain'),'clouds':('Clouds over the Earth','https://www.npmjs.com/package/three-globe (clouds.png)','MIT licence of the package')}
E_=['green','basalt','rock','lava','web','frost','earth','clouds'];A=['rock','sky'];SEA=['green','basalt','rock','water','sky','pipes','ship']
U={2:E_,31:E_,46:E_,48:E_+['worker','pipes'],49:E_+['worker','pipes'],53:E_,56:E_+['worker','pipes'],57:E_,59:E_,7:['chalk','sky','rock'],8:['chalk','sky','rock'],9:['chalk','sky','rock','empire'],11:['chalk','water','lamp'],13:['rock','salt','sky','rig'],15:['rock','salt','sky','water','pipes'],
19:A+['ice','pipes'],20:A,61:A,65:A+['ice'],67:A+['ice','worker'],27:['rock'],28:['granite','rock','pipes'],29:['rock','pipes'],30:['rock','pipes'],33:['rock','pipes'],34:['rock','pipes'],36:E_,58:['rock','web','basalt'],38:['green','basalt','rock','water','sky'],41:SEA,42:SEA,
52:['green','basalt','lava','web'],54:['green','basalt','lava','web'],16:['rock','water','ripple'],37:['rock'],68:['rock','water','ripple','ice']}
O=[]
for n,P in sorted(pieces.PC.items(),key=lambda x:(x[1]['line'],x[0])):
    O.append(dict(line=P['line'],part=P['part'],file=f'd/{n}.mp4',seconds=P['T'],starts=P['start'],shows=P['shows'],label=P['labels'],hit=P['hit'],to_scale=P['scale'],sources=U[P['line']]))
lst='[\n'+',\n'.join('  '+json.dumps(o,ensure_ascii=False) for o in O)+'\n]\n'
open(pieces.D+'/../drawings.json','w').write(lst)
json.dump({k:dict(what=a,address=b,licence=c) for k,(a,b,c) in S.items()},open(pieces.D+'/../drawings_sources.json','w'),indent=1,ensure_ascii=False);print(len(O))

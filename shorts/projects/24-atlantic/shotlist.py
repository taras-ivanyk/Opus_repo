"""shots.json (what a stranger sees in every shot, in a few words) and hooks.json (which hook the film uses)."""
import json
E=json.load(open('edit.json'));Q=json.load(open('sources.json'))
L=[("You can't build a bridge",'old bridge runs out to sea'),('across the Atlantic.','line from Canada to Ireland'),("You'd need towers four times as tall",'huge red bridge tower in water'),('as the tallest building on Earth.','camera climbs endless skyscraper'),
('Just to reach the surface.','bridge legs, four skyscrapers deep'),('So let it float.','two highways lie on lake'),('Near Seattle, they did.','road on pontoons over water'),('Then, in nineteen seventy-nine, one storm','huge wave breaks over walkway'),
('sank half of it. And that was in a fjord,','half the bridge breaks, sinks'),('with waves under five metres.','low wave reaches harbour wall'),('Out in the Atlantic,','wall of water beside ship'),("we've measured twenty-nine.",'wave towers over whole lighthouse'),('Too deep to stand.','camera dives down bridge leg'),
('Too rough to float.','water swallows the walkway'),('And the two sides keep moving apart.','glowing crack parts the ocean'),('But in Iceland,','black cliffs, white surf, Iceland'),('the rift between them comes ashore.','long dark crack through land'),('And there, you can walk across','steel walkway leads across gap'),
('the Bridge Between Continents.','sign between America and Europe'),("It's fifteen metres long.",'tiny bridge over rocky crack')]
S=E['shots'];assert len(L)==len(S);json.dump([{'from':round(s['from'],2),'to':round(s['to'],2),'words':w,'see':v,'src':s['src'],'origin':Q[s['src']]['url'],'kind':'own drawing' if s['src'] in('depth.mp4','dive.mp4') else 'satellite picture with own drawing' if s['src']=='sink.mp4' else 'NASA animation' if s['src'] in('globe.mp4','plates.mp4') else 'real photo with own lines' if s['src'] in('low.mp4','high.mp4') else 'real'} for s,(w,v) in zip(S,L)],open('shots.json','w'),indent=1,ensure_ascii=False)
H=json.load(open('hooks.json'))
for h in H:
    h['used']=h['kind']=='number'
    if h['used']:h['l1'],h['l2']='LONGEST BRIDGE SPAN: 2 km','ATLANTIC: 3,000 km'
json.dump(H,open('hooks.json','w'),indent=1,ensure_ascii=False);k={}
for s in json.load(open('shots.json')):k[s['kind']]=round(k.get(s['kind'],0)+s['to']-s['from'],2)
print(k,sum(k.values()))

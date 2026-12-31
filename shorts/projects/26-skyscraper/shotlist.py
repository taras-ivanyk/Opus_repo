"""shots.json and hooks.json brought up to date: what the finished film shows, from edit.json, seg.json and sources.json."""
import json
E=json.load(open('edit.json'));G=json.load(open('seg.json'));S=json.load(open('sources.json'));W=json.load(open('words.json'))
see=['tallest tower above the fog, camera rises','drawn 5 km tower over Dubai, line lands on 5 km','whole 5 km tower beside the 828 m one','men at the end of a concrete pipe, high above the city','line climbs on to 9 km','finger presses elevator button','glass elevator rises, seen from outside','very tall skyscraper from below','steel ropes, close up','winch with thick steel ropes','out of one elevator, next one ahead','elevator doors slide open','hand presses the call button with the arrow up','golden glass elevator','skyscraper tip in dark clouds','drawing: tower leans, ropes beat the wall, elevator stops, red lamp','a hand grips the rail in a steel elevator','New York under storm clouds','legs run up stairs','man looks down an endless stairwell','climbers on a snowy slope','gloves, oxygen bottle and tube, close up','floors of a concrete shell','two glass elevators in a hall','drawing: elevators fill the floor while a straight tower grows','drawing: one man left between elevators']
assert len(see)==len(E['shots']);R=[]
for s,t in zip(E['shots'],see):
    w=' '.join(x[2] for x in W if s['from']-.05<=x[0]+.1<s['to']-.05);src=S[s['src']];R.append({'from':round(s['from'],2),'to':round(s['to'],2),'words':w,'see':t,'src':s['src'],'origin':src.get('url') or 'own drawing'})
json.dump(R,open('shots.json','w'),indent=1,ensure_ascii=False)
H=json.load(open('../../projects/26-skyscraper/hooks.json'))
for h in H:h['used']=h['l1']==E['hud'][0]['l1']
json.dump(H,open('hooks.json','w'),indent=1,ensure_ascii=False)
own=sum(r['to']-r['from'] for r in R if r['see'].startswith('drawing'));mixd=sum(r['to']-r['from'] for r in R if r['src'] in('rise.mp4','nine.mp4'));T=E['shots'][-1]['to'];print(f"own drawings {own:.1f} s = {100*own/T:.0f} %, tower drawn into the real photo {mixd:.1f} s = {100*mixd/T:.0f} %, footage and photos only {T-own-mixd:.1f} s = {100*(T-own-mixd)/T:.0f} %");print([ (r['from'],r['words']) for r in R][:6],[h['used'] for h in H])

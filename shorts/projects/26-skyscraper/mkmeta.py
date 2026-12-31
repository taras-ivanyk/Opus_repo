"""meta.json and sources.json of the repaired version: meta_v1.json (facts of the first version) with the changed claims, new description, origin of every file."""
# Out of date since the third repair (31 December 2026): meta.json and sources.json were corrected directly after it, do not run this file again.
import json
m=json.load(open('meta_v1.json'));mus=json.load(open('../../music.json'))['tracks']['16']['credit']
m['description']=f"""You can't build a 5 km skyscraper, and strength is not the reason. The higher the tower, the more elevators it needs, until the ground floor of an office tower is all elevators and there is no room left for the building.

Bill Baker, the structural engineer of the Burj Khalifa (828 m, the tallest building in the world), says that ultra-high-performance concrete might make 9 km possible. What gives up is the elevator. The longest elevator ride in a building is 597 metres: two elevators in Tianjin, China, in a tower that is due to be finished at the end of 2027 (Guinness World Record, November 2026; before that it was 578 metres in the Shanghai Tower). At 600 metres a steel rope alone weighs about 14 tonnes, far more than the people it lifts. (Mine elevators go deeper, with far heavier machines.) The best carbon fibre rope is made for up to 1 km, which still means changing elevators four times. Wind makes a tall tower sway, the ropes swing with it ("rope sway"), and the elevators slow down or stop: in 2019 that trapped a resident of a New York tower for 1 hour and 25 minutes. The stairs would have about 28,000 steps, and at 5,000 metres every breath holds about half the oxygen it holds at sea level.

The ground floor is our own estimate, for a straight office tower, as wide at 5 km as it is on the ground: even with double-deck elevators for 80 people and transfer floors every 500 metres, the morning rush would need elevator shafts on 99 % of the ground floor. That is for 5 km of completely full office floors, but the shafts also take space from the offices, and counted that way it is roughly two thirds to three quarters of the ground floor. A tower that gets narrower, like the one at the beginning, needs less, about 55 %, and with flats instead of offices it is about a fifth. The concrete comes on top. The engineers say the same without a number: "Above 80 stories, the area you need to devote to vertical lift, like elevators, versus rentable space, just is not viable" (Ron Klemencic, structural engineer).

Where the record stands: Jeddah Tower in Saudi Arabia passed 500 metres in December 2026 and is planned to go beyond 1 km in 2028.

What is real: all buildings, elevators, ropes and climbers are real footage and real photos, but they show other places than the ones in the story; the New York tower is not marked. The fog and clouds, the rising glass elevator and the turning staircase are photos set in motion. Our own drawings: the 5 km tower (true to scale beside the Burj Khalifa, on a real photo of Dubai, with a blue sky instead of the evening sky of the photo and with fog from another photo), the section through the swaying tower (the swing is drawn much larger than it is) and the floor plan with 100 fields and the straight tower beside it.

Sources: Arabian Gulf Business Insight 2024 and SOM (9 km); CIBSE Journal 2016, Institution of Mechanical Engineers, Engineering News-Record and KONE (ropes); Otis 2026 and Mitsubishi Electric 2016 (Guinness records for the longest ride); The New York Times 2021 and Dezeen (New York); International Building Code (height of a step); NASA Earth Observatory (air at 5,000 m); Popular Science 2003, engineer Ron Klemencic, and The Atlantic Cities 2012, architect Adrian Smith (elevators and floor space).

Footage: Pexels.

Music: {mus}

What next: a bridge across the Atlantic or a landing on Jupiter?

#shorts #science #engineering #skyscraper"""
m['ai']=False
for f in m['facts']:
    c=f['claim']
    if c.startswith('The tallest building on Earth'):f['claim']="The tallest building on Earth is the Burj Khalifa, 828 m (label TALLEST TODAY 828 m); 5 km is six times as high, drawn true to scale beside it: in the photo 1,155 pixels = 828 m, the drawn tower is 6.04 times as high"
    if c.startswith('It would not have to fall'):f['claim']+=' (label: NEW CONCRETE: MAYBE 9 km)'
    if c.startswith('Past five hundred metres'):
        f['claim']='Past five hundred metres a steel rope mostly lifts itself (the longest ride in a building, 597 m in Tianjin, China, is only in the description, not in the video)'
        f['source']="Longest ride: Guinness World Records title 'Tallest elevator in a building' for two Otis SkyRise elevators in Tianjin 117, China, 597.2 m between the lowest and the highest landing, announced in November 2026: https://www.stocktitan.net/news/OTIS/otis-receives-guinness-world-records-tm-title-for-tallest-elevator-5t5r2798quby.html and https://www.newsweek.com/worlds-tallest-empty-skyscraper-marks-milestone-new-record-12742491 (the tower itself is to be finished at the end of 2027); it replaced the Shanghai Tower, 578.5 m according to Guinness, 578.55 m between basement level 3 and floor 121 according to Mitsubishi Electric 2016: https://us.mitsubishielectric.com/en/news-events/releases/global/2016/1209-b/index.page , https://www.designdevelopmenttoday.com/news/news/22978088/otis-sets-guinness-world-record-for-worlds-tallest-elevator (all four read as search results on 31 December 2026, the pages were not opened). Rope: CIBSE Journal 2016, 'Engineers cut loose as ropeless lifts enter space race': 600 m is the most a lift with a steel rope can travel, there the cable alone weighs 14 tonnes: https://www.cibsejournal.com/technical/engineers-cut-lose-as-ropeless-lifts-enter-space-race/ ; Institution of Mechanical Engineers, 'Reach for the sky', an engineer of ThyssenKrupp: 600 to 650 m: https://www.imeche.org/news/news-article/reach-for-the-sky ; Engineering News-Record: conventional elevators cannot travel farther than 500 m because of girth, weight and sway of the ropes, longest run in a building at that time Shanghai Tower 578.5 m: https://www.enr.com/articles/41095-world-record-elevators-and-escalators ; KONE: more than about 500 m is not feasible with steel, because more ropes are needed to carry the ropes themselves: https://www.compositesworld.com/articles/in-super-tall-buildings-carbon-fiber-elevator-rope-rides-to-the-rescue . Mostly itself: 14 t of rope against a cabin and people of a few tonnes; J. de Jong, KONE, in ENR: ropes 65-70 % of the total moving mass, payload under 10 %: https://www.enr.com/articles/512-ultrarope-lightweight-elevator-system-can-double-the-maximum-run-to-1-kilometer-says-kone (only this one source for the percentage, searched again on 31 December 2026, therefore not on the screen). A mine cage at Mponeng drops 2,283 m, so the description says: in a building"
    if c.startswith('Wind makes the ropes swing'):f['source']+=" ; the ropes hit walls and devices of the shaft (drawing; the swing is drawn larger than it is, said so in the description): US patents 9,327,942 (elevator rope sway detection) and 9,038,783 (rope sway mitigation): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9327942"
    if c.startswith('It happened in New York'):f['claim']='It happened in New York: a resident was trapped for 1 hour and 25 minutes on 31 October 2019 (label: A NEW YORK TOWER, 2019, STUCK FOR 85 MIN)';f['source']=f['source'].replace('The video does not name the building','The video neither names nor marks the building')
    if c.startswith('Twenty-eight'):f['claim']='Twenty-eight thousand stairs (label: STEPS TO THE TOP 28,000)'
    if c.startswith('In the end the ground floor'):f['claim']="In the end the ground floor is nothing but elevators, there's no room left for a building (labels: 5 km OF FULL OFFICE FLOORS, ELEVATORS 99 %, OUR ESTIMATE, LEFT FOR THE BUILDING 1 %; the tower at the side is straight like the one in the estimate and grows in step with the share, because in the estimate people and shafts grow in proportion to the height; the tower of the opening narrows, its floors are on average 56 % as large as its ground floor, the same formula gives about 55 % for it, said so in the description)"
json.dump(m,open('meta.json','w'),indent=1,ensure_ascii=False)
px=lambda i,t,k='video':{'licence':'Pexels','from':t,'url':f'https://www.pexels.com/{k}/{i}/'}
W='own drawing true to scale (1,155 pixels = 828 m) on a real photo of Dubai, signs on two buildings painted out; clouds from the photo itself and from Pexels 9011099, nearer houses from the clip Pexels 20242130, in drawn evening haze (rise.py)'
S={'opener.mp4':px(6868159,'photo of the Burj Khalifa above the fog; fog drifts, the camera rises, sky continued upwards, two signs painted out (clean.py, opener.py)','photo'),
'rise.mp4':px(17865557,W,'photo'),'nine.mp4':px(17865557,W,'photo'),
'src/p20591230c.jpg':px(20591230,'concrete on the top floor of a high-rise, Mumbai; one face softened (clean.py)','photo'),
'press.mp4':px(7701962,'finger presses a floor button, 0.6-4 s'),
'lift2.mp4':px(6249432,'two glass elevators, the left one cut out and moved up along its rails (lift.py)','photo'),
'burj2.mp4':px(7169069,'the Burj Khalifa from below, 0-2.4 s, a sign on a building softened (burj.py)'),'src/p41115659.jpg':px(41115659,'coiled steel wire rope','photo'),'src/p40624647.jpg':px(40624647,'winch with thick steel ropes','photo'),
'src/p28951257.jpg':px(28951257,'out of one elevator, straight ahead the next one','photo'),'src/p31161354.jpg':px(31161354,'closed elevator doors in a red wall','photo'),
'button.mp4':px(4354915,'elevator button lights up, 0.2-2.2 s'),'gold2.mp4':px(855191,'glass elevators in a hotel, 27.1-28 s, enlarged with Real-ESRGAN'),
'wind.mp4':px(4161394,'clouds race over skyscrapers in Shanghai, 1-4 s'),
'sway.mp4':{'licence':'own','from':'own drawing: section through the top of a tower in the wind (sway.py)','url':''},
'ny2.mp4':px(15327232,'Midtown Manhattan under low clouds, the clouds drift (small2.py)','photo'),
'feet.mp4':px(7876927,'legs run up a long staircase, 3.5-7.5 s'),'stairs2.mp4':px(1581727,'stairwell of more than ten floors from above, turned and enlarged (small2.py)','photo'),
'climb.mp4':px(20271232,'climbers on snow, from behind, 5-8 s'),'src/p9409990o.jpg':px(9409990,'gloves, oxygen bottle and tube of a mountaineer near La Paz, Bolivia; detail without the face, enlarged with Real-ESRGAN (oxy.py)','photo'),
'inlift.mp4':px(8453071,'a hand on the rail of an elevator, 10-12.5 s; the frame leaves the face out'),
'floors.mp4':px(14134287,'drone at a concrete tower, 8-12 s'),'src/p18533100.jpg':px(18533100,'two glass elevators in a round tower','photo'),
'plan1.mp4':{'licence':'Pexels','from':'own drawing of a ground floor, 100 fields, and of the tower (plan.py), on a photo of city blocks from above','url':'https://www.pexels.com/photo/20416555/'},
'plan2.mp4':{'licence':'own','from':'own drawing (plan.py)','url':''}}
json.dump(S,open('sources.json','w'),indent=1,ensure_ascii=False);print(len(m['description']),len(m['facts']),len(S))

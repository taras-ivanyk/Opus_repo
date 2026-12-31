"""tools/hear.py takes too long on the whole film: cuts it into parts at the changes of music -> OUT/1 ... each a small project.   hearparts.py OUT, then hear.py OUT/N"""
import json,os,sys,subprocess
O=sys.argv[1];W=os.path.dirname(os.path.abspath(__file__));E=json.load(open(W+'/edit.json'));S=json.load(open(W+'/seg.json'));M=E['music'];end=E['shots'][-1]['to']
C=[M[0]['at'],M[1]['at'],M[2]['at'],M[5]['at'],end]            # the lift tune (M[3]) and the piece after it stay in one part, so that the change between them is heard
for n,(a,b) in enumerate(zip(C,C[1:]),1):
    d=f'{O}/{n}';os.makedirs(d,exist_ok=True)
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-t',str(b-a),'-i',W+'/final.mp4','-map','0:v','-map','0:a','-vf','scale=320:-2','-c:v','libx264','-preset','ultrafast','-c:a','aac','-b:a','256k',d+'/final.mp4'],check=True);subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-t',str(b-a),'-i',W+'/voice.wav',d+'/voice.wav'],check=True)
    json.dump(dict(shots=[dict(s,**{'from':max(0,s['from']-a),'to':min(b,s['to'])-a}) for s in E['shots'] if s['to']>a and s['from']<b],music=[dict(m,at=m['at']-a,file=W+'/'+m['file']) for m in M if a<=m['at']<b],sfx=[]),open(d+'/edit.json','w'))
    json.dump([dict(s,start=s['start']-a,end=s['end']-a,words=[]) for s in S if a<=s['start']<b],open(d+'/seg.json','w'))

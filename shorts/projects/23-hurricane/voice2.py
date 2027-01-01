"""Two lines spoken again (same voice, same speed) and put into the first recording (s/voice1.wav, s/seg_raw1.json) at its silences."""
import os,json,wave,shutil,numpy as np
from kokoro_onnx import Kokoro
C='/home/user/Opus_repo/shorts/.cache/models/';k=Kokoro(C+'kokoro.onnx',C+'voices.bin')
if not os.path.exists('s/voice1.wav'):shutil.copy('voice.wav','s/voice1.wav');shutil.copy('seg_raw.json','s/seg_raw1.json')
w=wave.open('s/voice1.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),'i2').astype('f4')/32768
def say(t):
    a,_=k.create(t,voice='am_michael',speed=1.08,lang='en-us');a=np.asarray(a,'f4').squeeze();l=np.where(abs(a)>.01)[0];return a[max(0,l[0]-400):l[-1]+1200]
NEW={'And the hurricane? It gives off that much heat every twenty minutes.':'And the hurricane? It gives off the heat of your bomb every twenty minutes.',
"After eighteen hours, that's more than all nuclear tests in history.":"After one day, that's more than all nuclear tests in history."}
S=json.load(open('s/seg_raw1.json'));out=[];pos=0;d=0.;seg=[]
for q in S:
    if q['text'] in NEW:
        a,b=int(q['start']*sr),int(q['end']*sr);old=say(q['text']);rms=lambda v:np.sqrt((v**2).mean());g=rms(x[a:b])/rms(old);n=say(NEW[q['text']])*g
        print('gain',round(g,3),'peak',round(float(abs(n).max()),2),'old',round((b-a)/sr,3),'again',round(len(old)/sr,3),'new',round(len(n)/sr,3),'edge',abs(x[a-40:a]).max(),abs(x[b:b+40]).max())
        f=np.linspace(0,1,120);n[:120]*=f;n[-120:]*=f[::-1];out+=[x[pos:a],n];pos=b;s=q['start']+d;d+=len(n)/sr-(b-a)/sr;seg.append(dict(text=NEW[q['text']],start=round(s,3),end=round(s+len(n)/sr,3)))
    else:seg.append(dict(text=q['text'],start=round(q['start']+d,3),end=round(q['end']+d,3)))
out.append(x[pos:]);y=np.concatenate(out);w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y.clip(-1,1)*32767).astype('i2').tobytes());w.close()
json.dump(seg,open('seg_raw.json','w'),indent=1)
for q in seg[4:8]+seg[-2:]:print(q)
# quiet places inside the two new lines
for i in (4,6):
    a,b=int(seg[i]['start']*sr),int(seg[i]['end']*sr);e=np.array([abs(y[j:j+240]).max() for j in range(a,b,240)]);r=0
    for j,v in enumerate(e):
        if v<.02:r+=1
        else:
            if r>=6:print(seg[i]['text'][:22],'silent',round(seg[i]['start']+(j-r)*.01,2),round(seg[i]['start']+j*.01,2))
            r=0

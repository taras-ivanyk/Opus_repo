"""Repair 4: only the changed sentences are spoken anew (same voice am_michael, speed 1.00 and gain .997 as the whole film, found by comparing samples), all others are taken sample for sample from the old recording.
../../.cache/venv/bin/python newvoice.py OLD_voice.wav OLD_seg.json   (in the film folder; reads script.txt, writes voice.wav and seg.json)"""
import sys,json,wave,numpy as np
from kokoro_onnx import Kokoro
w=wave.open(sys.argv[1]);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),'i2').astype('f4')/32767;O={s['text']:s for s in json.load(open(sys.argv[2]))}
k=Kokoro('../../.cache/models/kokoro.onnx','../../.cache/models/voices.bin');t=int(sr*.12);out=[np.zeros(t,'f4')];seg=[];new=[]
for l in open('script.txt'):
    l=l.strip()
    if not l or l[0]=='#':continue
    text,_,gap=l.partition('|');gap=int(sr*float(gap or .16))
    if text in O:s=O[text];a=x[int(round(s['start']*sr)):int(round(s['end']*sr))]
    else:
        a,r=k.create(text,voice='am_michael',speed=1.,lang='en-us');assert r==sr;a=np.asarray(a,'f4').squeeze();q=np.where(abs(a)>.01)[0];a=a[max(0,q[0]-400):q[-1]+1200]*.997;new.append(len(seg)+1)
    seg.append(dict(text=text,start=round(t/sr,3),end=round((t+len(a))/sr,3)));out+=[a,np.zeros(gap,'f4')];t+=len(a)+gap
y=np.concatenate(out);print('peak',abs(y).max(),'new lines',new,[seg[i-1] for i in new]);w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(y,-1,1)*32767).astype('i2').tobytes());w.close();json.dump(seg,open('seg.json','w'),indent=1)

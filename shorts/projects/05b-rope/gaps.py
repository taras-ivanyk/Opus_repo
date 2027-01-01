"""pauses inside the sentences of voice.wav, for captions and cuts"""
import wave,json,numpy as np
w=wave.open('voice.wav');x=np.frombuffer(w.readframes(w.getnframes()),'i2').astype('f4')/32768;sr=w.getframerate();n=int(.01*sr);e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same'))[::n]
for s in json.load(open('seg.json')):
    a,b=int(s['start']*100),int(s['end']*100);q=e[a:b]<.012;o=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]:j+=1
        if j-i>=5 and i>3 and j<len(q)-6:o.append(f'{(a+i)/100:.2f}-{(a+j)/100:.2f}')
        i=max(j,i+1)
    print(f"{s['start']:.2f}-{s['end']:.2f}",s['text'],'| pauses',o)

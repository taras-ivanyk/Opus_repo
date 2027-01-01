"""The music of the film, laid by the clock -> mus/N/ID.wav (then in plan.py).  Every piece ends on the track's own last note or at one of its own rests; slow swells are halved, so that no chapter jumps.
.cache/venv/bin/python music.py (in the film folder)      film = where the piece begins and ends in the film (s), at = second of the track that falls on film second "on" """
import subprocess,numpy as np,os,json
SR=48000
dec=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
SH,S2=2.137,1.969                                                        # repair 4: the new opening moved everything after chapter 1 by SH, the shorter sentence in chapter 7 the rest by S2
END=466.01
P=[dict(n=1,id='12',a=0,b=112.45+SH,at=239.5,on=107.6+SH,up=.8,hold=239.0,out=(111.0+SH,113.9+SH),ring=1.3),           # Immersed: its own last chord as chapter 2 closes; it rings into the next piece, so that the sound never drops to nothing
dict(n=2,id='11',a=112.45+SH,b=258.9+SH,at=249.4,on=256.0+SH,up=.9,hold=249.0,out=None,ring=1.6),        # Ossuary 7: comes to rest on "mistakes are certain"
dict(n=3,id="20",a=258.9+SH,b=309.75+SH,at=140.9,on=309.6+SH,up=.9,hold=999,out=(308.6+SH,309.7+SH)), # Eternal Hope: stops at its own rest before the joke
dict(n=4,id='01',a=309.75+SH,b=313.05+SH,at=187.5,on=313.1+SH,up=.03,hold=999,out=None,ring=.95),  # the lift tune: its own last bars and last note; it ends over the first tone of the next piece, so that no hole opens
dict(n=5,id='15',a=313.05+SH,b=408.04+SH,at=258.9,on=406.3+SH,up=.25,hold=258.5,out=None,ring=.9),        # Space 1990: its own last note as chapter 6 closes
dict(n=6,id='20',a=408.04+SH,b=END,at=272.2,on=457.75+S2,up=1.2,hold=271.5,out=(461.2+S2,END))]   # Eternal Hope: the last chord comes right after the last word and rings
if __name__=='__main__':
    for p in P:
        x=dec(f"../../.cache/music/{p['id']}.mp3");s=p['at']-(p['on']-p['a']);n=int(round((p['b']+p.get('ring',0)-p['a'])*SR));i=int(s*SR);assert i>=-SR//10,(p,s);i=max(0,i);y=x[i:i+n].copy();y=np.vstack([y,np.zeros((n-len(y),2))]);T=np.arange(n)/SR
        if n>20*SR:                                                          # slow levelling: half of the deviation of the loudness over 6 s
            w=6*SR;e=np.concatenate([np.zeros((1,)),np.cumsum((y**2).mean(1))]);I=np.arange(0,n,2400);lo,hi=np.maximum(0,I-w//2),np.minimum(n,I+w//2);r=np.sqrt((e[hi]-e[lo])/(hi-lo)+1e-12);h=int((p['hold']-s)*20);h=min(h,len(r))-1;r[h:]=r[h] if h<len(r)-1 else r[h:];g=(np.median(r)/r)**.5;g=np.clip(g,.5,2);y*=np.interp(np.arange(n),I,g)[:,None]
        y*=np.clip(T/p['up'],0,1)[:,None]**1.5
        if p['out']:u=np.clip((T-(p['out'][0]-p['a']))/(p['out'][1]-p['out'][0]),0,1);y*=(np.cos(u*np.pi/2)**2)[:,None]
        d=f"mus/{p['n']}";os.makedirs(d,exist_ok=True);y=np.vstack([y*.8/np.abs(y).max(),np.zeros((SR//4,2))]);subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-',f"{d}/{p['id']}.wav"],input=y.astype('f4').tobytes(),check=True)
        m=np.sqrt((y**2).mean(1).reshape(-1)[:n//SR*SR].reshape(-1,SR).mean(1)+1e-9);db=20*np.log10(m);print(p['n'],p['id'],'track',round(s,1),'last s',' '.join(f'{v:.0f}' for v in db[-10:]),'| range over 5 s',[round(float(v)) for v in np.percentile(db,(5,50,95))])

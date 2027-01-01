"""Full-disc true colour pictures from NOAA GOES-16, 36,000 km above 75.2 W: bands 1, 2, 3 (2 km) read by range requests, no whole files.  goes.py YEAR DAY H0 H1 STEP OUTDIR   (05b-rope: goes.py 2019 245 13 18 1 goes; about 55 s and 80 MB for each picture)"""
import sys,os,re,io,time,urllib.request
sys.path.insert(0,'pylib')                                      # h5py: python -m pip install --target pylib h5py
import numpy as np,h5py,cv2
from concurrent.futures import ThreadPoolExecutor
B='https://noaa-goes16.s3.amazonaws.com/'
class R(io.RawIOBase):
    """a file on the web, read in blocks of 1 MB, several blocks at once when a long piece is asked for"""
    BL=1<<20
    def __init__(s,u,n):s.u,s.n,s.p,s.c=u,n,0,{}
    def readable(s):return True
    def seekable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def blk(s,a,b):
        for k in range(5):
            try:return urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={a}-{b}'}),timeout=60).read()
            except Exception as e:err=e;time.sleep(1+k)
        raise err
    def readinto(s,buf):
        n=min(len(buf),s.n-s.p)
        if n<=0:return 0
        i0,i1=s.p//s.BL,(s.p+n-1)//s.BL;need=[i for i in range(i0,i1+1) if i not in s.c]
        if need:
            for i,d in zip(need,ex.map(lambda i:s.blk(i*s.BL,min(s.n,(i+1)*s.BL)-1),need)):s.c[i]=d
        d=b''.join(s.c[i] for i in range(i0,i1+1));o=s.p-i0*s.BL;buf[:n]=d[o:o+n];s.p+=n;return n
ex=ThreadPoolExecutor(16)
def keys(y,d,h):
    x=urllib.request.urlopen(f'{B}?list-type=2&prefix=ABI-L2-MCMIPF/{y}/{d:03d}/{h:02d}/',timeout=30).read().decode()
    return [(k,int(s)) for k,s in re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',x)]
def band(f,n):
    v=f[f'CMI_C{n:02d}'];a=v[:].astype('f4');fill=v.attrs['_FillValue'];bad=a==(fill[0] if hasattr(fill,'__len__') else fill);a=a*float(np.ravel(v.attrs['scale_factor'])[0])+float(np.ravel(v.attrs['add_offset'])[0]);a[bad]=0;return np.clip(a,0,1.4)
def one(job):
    k,n,o=job
    if os.path.exists(o):return o+' old'
    t=time.time();f=h5py.File(io.BufferedReader(R(B+k,n),1<<20),'r');b,r,v=(band(f,i) for i in (1,2,3))
    a=np.stack([b,r,v],-1);np.save(o,(np.clip(a,0,1.3)*50000).astype('u2'));return f'{o} {time.time()-t:.0f} s'
if __name__=='__main__':
    y,d,h0,h1,st=map(int,sys.argv[1:6]);out=sys.argv[6];os.makedirs(out,exist_ok=True);J=[x for h in range(h0,h1+1) for x in keys(y,d,h)][::st]
    print(len(J),'pictures',flush=True)
    for k,n in J:
        try:print(one((k,n,f"{out}/{re.search(r'_s(\d{11})',k).group(1)}.npy")),flush=True)
        except Exception as e:print(k,'ERR',e,flush=True)

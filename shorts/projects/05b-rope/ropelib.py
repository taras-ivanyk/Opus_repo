"""A steel rope built from its wires: 6 strands around a core strand, every strand = 1 + 6 (+ 12) wires, all of them true helices.  Geometry here, drawing in rope.c"""
import numpy as np,ctypes,os
_l=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rope.so'));_f=np.ctypeslib.ndpointer('f4',flags='C');_l.render.argtypes=[_f,ctypes.c_int,ctypes.c_int,ctypes.c_int,_f,_f]
def draw(seg,W,H,light):
    o=np.empty((H,W,4),'f4');s=np.ascontiguousarray(seg,'f4');_l.render(s,len(s),W,H,np.array(light,'f4'),o);return o
def small(o,q):                                                   # supersampled -> picture, colours multiplied with the cover
    h,w=o.shape[:2];return o.reshape(h//q,q,w//q,q,4).mean((1,3))
def segs(x,y,z,r,ao,ids,v=None):                                  # arrays tube x point -> segments
    n,m=x.shape;k=(slice(None),slice(None,-1));j=(slice(None),slice(1,None));b=lambda a:np.broadcast_to(a,(n,m));r,ao=b(r),b(ao);v=b(np.zeros(1) if v is None else v)
    return np.stack([x[k],y[k],z[k],r[k],x[j],y[j],z[j],r[j],ao[k],ao[j],np.broadcast_to(np.asarray(ids,float)[:,None],(n,m-1)),v[k]],-1).reshape(-1,12).astype('f4')
def wires(ring=6,second=0):
    """wires of one strand: (radius of their circle, angle, turns, radius of the wire) in units of the strand's radius"""
    k=3 if not second else 5;L=[(0.,0.,0.,1/k)]+[(2/k,a*2*np.pi/ring,1.,1/k*.985) for a in range(ring)]
    if second:L+=[(4/k,a*2*np.pi/second,1.,1/k*.985) for a in range(second)]
    return np.array(L)

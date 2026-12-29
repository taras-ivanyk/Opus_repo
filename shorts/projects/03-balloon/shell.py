"""a thin hollow ball under the pressure of the air: a net of 10,242 points, stiff along its edges, soft to bend, pushed inwards by p on every triangle.  Writes shell.npz with the positions over time."""
import numpy as np,sys,time
def ico(n):
    t=(1+5**.5)/2;V=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)];F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    V=np.array(V,'f8');V/=np.linalg.norm(V,axis=1)[:,None];F=np.array(F)
    for _ in range(n):
        E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);U,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel();M=V[U].mean(1);M/=np.linalg.norm(M,axis=1)[:,None];k=len(V);V=np.concatenate([V,M]);m=len(F);a,b,c=inv[:m]+k,inv[m:2*m]+k,inv[2*m:]+k;F=np.concatenate([np.c_[F[:,0],a,c],np.c_[F[:,1],b,a],np.c_[F[:,2],c,b],np.c_[a,b,c]])
    return V,F
def edges(F):
    H=np.concatenate([F[:,[0,1,2]],F[:,[1,2,0]],F[:,[2,0,1]]]);k=np.sort(H[:,:2],1);o=np.lexsort((k[:,1],k[:,0]));k,H=k[o],H[o];return k[0::2],np.c_[H[0::2,2],H[1::2,2]]
if __name__=='__main__':
    mode=sys.argv[2] if len(sys.argv)>2 else 'crush';seed=int(sys.argv[1]) if len(sys.argv)>1 else 3;V,F=ico(5);N=len(V);E,B=edges(F);rn=np.random.default_rng(seed)
    def low(k,a):                                             # smooth random unevenness of the wall
        d=rn.normal(0,1,(14,3));d/=np.linalg.norm(d,axis=1)[:,None];return a*sum(np.cos(k*(V@q)+rn.uniform(0,6.28)) for q in d)/3.7
    X=V*(1+low(2.6,.016)+low(6,.006))[:,None];L=np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1);LB=np.linalg.norm(V[B[:,0]]-V[B[:,1]],axis=1);vel=np.zeros_like(X);ks,kb=900.,(60. if mode=='dent' else 170.);dt=.012;out=[];Vol0=None;fl=lambda i,w:np.stack([np.bincount(i,w[:,j],N) for j in range(3)],1)
    if mode=='dent':                                          # three weak places that the viewer sees
        for q,a,w in(((-.42,.28,.86),.030,.10),((.55,-.18,.81),.022,.08),((.10,.80,.59),.020,.07)):q=np.array(q)/np.linalg.norm(q);X=X*(1-a*np.exp(-(1-V@q)/w)[:,None])
    T=time.time();ST=2600
    for n in range(ST):
        d=X[E[:,1]]-X[E[:,0]];l=np.linalg.norm(d,axis=1);f=(ks*(l-L)/l)[:,None]*d;G=fl(E[:,0],f)-fl(E[:,1],f)
        d=X[B[:,1]]-X[B[:,0]];l=np.linalg.norm(d,axis=1);f=(kb*(l-LB)/l)[:,None]*d;G+=fl(B[:,0],f)-fl(B[:,1],f)
        a,b,c=X[F[:,0]],X[F[:,1]],X[F[:,2]];nf=np.cross(b-a,c-a);vo=float((a*nf).sum()/6);Vol0=Vol0 or vo;q=max(.02,vo/Vol0);p=min(1.,n/1500)*2300.*max(0.,1-(.36/q)**4) if mode=='crush' else float(np.clip(5.5e4*(q-(1-.30*(n/ST)**1.15)),0,1500));w=-p*nf/6/3*.5
        G+=fl(F[:,0],w)+fl(F[:,1],w)+fl(F[:,2],w);vel=(vel+dt*G*.35)*(1-.010);X=X+dt*vel
        if n%20==0:
            out.append(X.astype('f4').copy())
            if n%400==0:print(n,'volume %.2f'%q,'p %.0f'%p,'min r %.2f'%np.linalg.norm(X,axis=1).min(),'%.0f s'%(time.time()-T),flush=True)
        if not np.isfinite(X).all():print('unstable at',n);break
    np.savez_compressed('shell_'+mode+'.npz',X=np.array(out,'f2'),F=F.astype('i4'))

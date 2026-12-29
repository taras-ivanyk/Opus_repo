"""an overbalanced wheel: arms with a heavy ball hang on hinges at the rim, a stop lets each arm open only to the radial position.
Angles are measured clockwise from the top. phi = place of the hinge, al = direction of the arm, both in radians.  run() returns theta[n], al[n,i]"""
import numpy as np
def torque(th,N,fold=-84.,L=.42):                          # push of the weights when the wheel, turned clockwise, stands at th. An arm stays folded until it has passed the vertical, then it falls out
    phi=np.mod(th+2*np.pi*np.arange(N)/N,2*np.pi);f=-np.deg2rad(fold);al=np.where(phi<f,phi-f,np.where(phi<=np.pi,phi,np.where(phi<np.pi+f,np.pi,phi-f)));x=np.sin(phi)+L*np.sin(al);free=(phi>np.pi)&(phi<np.pi+f);t=np.where(free,np.sin(phi),x);return t,x,al
def run(sec,N=8,w0=1.0,th0=0.,fold=-84.,fric=0.,drive=0.,I=60.,g=9.,L=.42,fps=24,sub=80,al0=None,stop_at=None,coul=0.):
    dt=1/(fps*sub);f=np.deg2rad(fold);base=2*np.pi*np.arange(N)/N;th=th0;w=w0;phi=th+base;_,_,al=torque(th,N,fold,L);al=al+2*np.pi*np.floor(phi/(2*np.pi)) if al0 is None else al0.copy();v=np.full(N,w);T,A=[],[]
    for n in range(int(sec*fps)+1):
        T.append(th);A.append(al.copy())
        for _ in range(sub):
            phi=th+base;a=g/L*np.sin(al)-1.2*(v-w);v=v+a*dt;al=al+v*dt
            hi,lo=al>=phi,al<=phi+f;al=np.where(hi,phi,np.where(lo,phi+f,al));v=np.where(hi&(v>w),w-.12*(v-w),np.where(lo&(v<w),w-.12*(v-w),v));rest=(hi|lo)
            tq=np.sum(np.sin(phi)+rest*L*np.sin(al))*g/I;w=w+(tq+drive-fric*w)*dt;c=coul*dt;w=0. if(abs(w)<c and abs(tq)<coul) else w-np.sign(w)*min(c,abs(w));th=th+w*dt
    return np.array(T),np.array(A)
if __name__=='__main__':
    for N in(8,10,12):
        ths=np.linspace(0,2*np.pi/N,721);S=np.array([torque(t,N)[0].sum() for t in ths]);z=np.where((S[:-1]>0)&(S[1:]<=0))[0];print(N,'mean torque %.4f'%S.mean(),'min %.2f max %.2f'%(S.min(),S.max()),'stable at',[round(np.rad2deg(ths[i]),1) for i in z])
        for i in z:
            t,x,al=torque(ths[i],N);print('   right',int((x>.05).sum()),'left',int((x<-.05).sum()),'sums %.2f %.2f'%(t[t>0].sum(),t[t<0].sum()),np.round(x,2))
    for kw in(dict(w0=1.2),dict(w0=.9,fric=.12,coul=.10),dict(w0=1.2,I=25,fric=.1,coul=.1)):
        T,A=run(6,**kw);print(kw,[round(float(np.rad2deg(T[i])),1) for i in range(0,145,12)])

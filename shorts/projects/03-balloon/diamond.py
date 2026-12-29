"""the hollow diamond ball: whole at first (its cracks are painted out), then the cracks shoot through it and it falls in.  diamond.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(12);im=load('g8.png').astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);k=2.2857;X=lambda x:x*k-8.6;Y=lambda y:y*k
CX,CY,R=X(240.5),Y(412),190*k;r=np.hypot(gx-CX,gy-CY);disc=np.clip((R+5-r)/3,0,1);KX,KY=X(245),Y(445);T1,T2=1.22,1.48
g=im.max(2);el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n));th=g-cv2.morphologyEx(g,cv2.MORPH_OPEN,el(27));ln=((th>20)&(r<R-16)).astype('u1');ln=cv2.morphologyEx(ln,cv2.MORPH_CLOSE,el(5));n_,l_,s_,_=cv2.connectedComponentsWithStats(ln);ln=np.isin(l_,[i for i in range(1,n_) if max(s_[i,2],s_[i,3])>34]).astype('u1');ln=cv2.dilate(ln,el(9))
h=cv2.resize(im.clip(0,255).astype('u1'),(W//2,H//2),interpolation=cv2.INTER_AREA);whole=cv2.resize(cv2.inpaint(h,cv2.resize(ln,(W//2,H//2),interpolation=cv2.INTER_NEAREST)*255,6,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC).astype('f4');q=sm(ln,3)[...,None];whole=im*(1-q)+whole*q
bg=im.copy();row=np.concatenate([im[:, :int(X(40))],im[:,int(X(442)):]],1).mean(1);rowm=cv2.GaussianBlur(row[:,None],(0,0),sigmaX=.1,sigmaY=14);bg=np.repeat(rowm,W,1).reshape(H,W,3)+rn.normal(0,1.2,(H,W,1));m_=np.clip(1.25*sm((r<R+46)|((gy>Y(575))&(gy<Y(735))&(np.abs(gx-CX)<R*1.05)),14),0,1)[...,None];bg=im*(1-m_)+bg*m_
# pieces
N=110;a=rn.uniform(0,2*np.pi,N);d=R*np.sqrt(rn.uniform(0,1,N))*rn.uniform(.55,1.02,N);S=np.c_[KX+d*np.cos(a),KY-24+d*np.sin(a)];S=S[np.hypot(S[:,0]-CX,S[:,1]-CY)<R];x0,x1,y0,y1=int(CX-R)-8,int(CX+R)+8,int(CY-R)-8,int(CY+R)+8;yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4');wob=6*np.sin(xx/17+yy/29)+5*np.sin(yy/13-xx/31);L=np.argmin([(xx+wob-p[0])**2+(yy-wob*.7-p[1])**2 for p in S],0);PC=[]
for i in range(len(S)):
    mk=(L==i)&(r[y0:y1,x0:x1]<R)
    if mk.sum()<120:continue
    ys,xs=np.where(mk);b=(max(0,ys.min()-3),ys.max()+4,max(0,xs.min()-3),xs.max()+4);mm=sm(mk[b[0]:b[1],b[2]:b[3]],.8);c=im[y0+b[0]:y0+b[1],x0+b[2]:x0+b[3]];ed=np.clip(mm-sm(mk[b[0]:b[1],b[2]:b[3]],3.2),0,1)*2.2;c=c*1.05+ed[...,None]*np.float32([190,205,215])*rn.uniform(.35,1.);cx,cy=x0+xs.mean(),y0+ys.mean();to=np.array([KX-cx,KY-cy]);dist=np.hypot(*to)+1
    PC.append(dict(L=np.dstack([c*mm[...,None],mm]).astype('f4'),o=(cx-x0-b[2],cy-y0-b[0]),c=(cx,cy),v=to/dist*rn.uniform(120,330)*(.35+dist/R)+rn.normal(0,55,2)+np.array([0,-40]),w=rn.normal(0,3.2),tw=rn.uniform(2,6.5),ph=0.,t0=T2+.10*(1-dist/R)*rn.uniform(.4,1)+rn.uniform(0,.05),land=Y(rn.uniform(592,668)),gl=rn.uniform(0,6.28)))
PC.sort(key=lambda p:p['land'])
def star(o,x,y,s,k):
    if k<=.02 or not(-60<x<W+60 and -60<y<H+60):return o
    n=int(70*s)+4;a0,a1,b0,b1=max(0,int(y)-n),min(H,int(y)+n),max(0,int(x)-n),min(W,int(x)+n)
    if a1-a0<2 or b1-b0<2:return o
    dx,dy=gx[a0:a1,b0:b1]-x,gy[a0:a1,b0:b1]-y;f=np.exp(-(dx*dx+dy*dy)/(7*s)**2)+.55*np.exp(-np.abs(dx)/(16*s))*np.exp(-(dy/(1.7*s))**2)+.55*np.exp(-np.abs(dy)/(16*s))*np.exp(-(dx/(1.7*s))**2);o[a0:a1,b0:b1]+=f[...,None]*np.float32([225,238,250])*k;return o
GL=[(X(120),Y(385),1.1,1.3),(X(330),Y(372),1.3,2.1),(X(185),Y(300),.9,2.9),(X(300),Y(520),1.0,1.7),(X(390),Y(430),.8,2.5),(X(240),Y(250),.8,3.3)]
DU=[(rn.normal(0,330),rn.normal(-60,230),rn.uniform(0,1),rn.uniform(0,6.28)) for _ in range(90)]
UM=(np.clip((gy-Y(556))/24,0,1)*np.clip((r-R-3)/4,0,1))[...,None];CA=(im-bg)*UM
def frame(t):
    if t<T2+.02:
        f=np.clip((t-T1)/.11,0,1);rv=np.clip((f*R*2.1-np.hypot(gx-KX,gy-KY))/26,0,1)[...,None]*(f>0);o=whole*(1-rv)+(im+np.maximum(im-whole,0)*1.5*np.exp(-max(0,t-T1)/.10))*rv;j=np.exp(-(t-T1)/.09) if t>T1 else 0
        for x,y,s,w in GL:o=star(o,x,y,s*1.2,.55*max(0,np.sin(t*w+x))**5)
    else:
        o=bg+CA*np.exp(-(t-T2)/.16);j=.5*np.exp(-(t-T2)/.12)
        fl_=np.clip((t-T2)/.5,0,1);o=o+(np.exp(-((gx-KX)/430)**2-((gy-Y(640))/74)**2)*np.clip((gy-Y(588))/26,0,1)*fl_)[...,None]*np.float32([44,38,33])               # a little light on the table, so that the pieces lie on something
        for p in PC:
            v=t-p['t0'];cx,cy=p['c'];sy=1.;an=0.;fl=.0
            if v>0:
                px,py=cx+p['v'][0]*v*np.exp(-v*.9),cy+p['v'][1]*v+.5*2700*v*v;an=p['w']*v;sy=np.cos(p['tw']*v);fl=max(0,np.sin(p['tw']*v*2+p['gl']))**14
                if py>p['land']:tl=(-p['v'][1]+np.sqrt(max(0,p['v'][1]**2+2*2700*(p['land']-cy))))/2700;px=cx+p['v'][0]*tl*np.exp(-tl*.9)+30*np.sign(p['v'][0])*(1-np.exp(-(v-tl)/.1));py=p['land'];an=p['w']*tl;sy=.30;fl=.35*max(0,np.sin(t*3+p['gl']))**8
            else:px,py=cx,cy
            sy=np.sign(sy or 1)*max(.12,abs(sy));c,s=np.cos(an),np.sin(an);A=np.float32([[c,-s],[s*sy,c*sy]]);w,h_=p['L'].shape[1],p['L'].shape[0];M=np.float32([[A[0,0],A[0,1],px-A[0,0]*p['o'][0]-A[0,1]*p['o'][1]],[A[1,0],A[1,1],py-A[1,0]*p['o'][0]-A[1,1]*p['o'][1]]]);q_=np.float32([[0,0,1],[w,0,1],[w,h_,1],[0,h_,1]])@M.T;a0,b0=np.floor(q_.min(0)).astype(int)-1;a1,b1=np.ceil(q_.max(0)).astype(int)+1;a0,b0,a1,b1=max(0,a0),max(0,b0),min(W,a1),min(H,b1)
            if a1-a0<2 or b1-b0<2:continue
            M[:,2]-=(a0,b0);l=cv2.warpAffine(p['L'],M,(a1-a0,b1-b0),flags=cv2.INTER_LINEAR);o[b0:b1,a0:a1]=o[b0:b1,a0:a1]*(1-l[...,3:]*.92)+l[...,:3]*(1+.8*fl)
            if fl>.4:o=star(o,px,py,.8,.7*fl)
        lt=np.maximum(o-bg,0);ym=Y(655);rf=cv2.remap(lt,gx+5*np.sin(gy/9.),(2*ym-gy).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);rf=cv2.GaussianBlur(rf,(0,0),sigmaX=5,sigmaY=12)*(np.clip((gy-ym)/20,0,1)*np.exp(-np.clip(gy-ym,0,None)/210.)*.34*np.clip((t-T2-.06)/.45,0,1))[...,None];o=o+rf*(1-np.clip(lt.max(2,keepdims=True)/40,0,1))         # the black table mirrors the pieces
        for i,(du,dv,dl,dg) in enumerate(DU):
            v=t-T2-.05*dl
            if v>0:x,y=KX+du*v*np.exp(-v*1.2),KY+dv*v+.5*520*v*v;o=star(o,x,y,.22+.16*dl,.75*np.exp(-v/.75)*(.35+.65*max(0,np.sin(t*13+dg))))
    o=np.clip(o,0,255);o=255*(o/255)**.86;z=1.0+.03*t;return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,CX*(1-z)+15*j*np.sin(t*91)],[0,z,CY*(1-z)+13*j*np.sin(t*77)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','diamond.mp4'],stdin=subprocess.PIPE)
    for n in range(68):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

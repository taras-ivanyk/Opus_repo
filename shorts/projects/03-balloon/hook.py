"""the glass balloon rises over the meadow: everything that differs from the plain sky is one layer, the sky behind it is a smooth fill.  hook.py [seconds ... preview]"""
import os,sys;A_=sys.argv[1:];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from layers import *
gy,gx=np.mgrid[0:H,0:W].astype('f4');rn=np.random.default_rng(5);im=load('g1.png').astype('f4');sm=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s);k=1.9048;X=lambda x:x*k-8.6;Y=lambda y:y*k
CX,CY,R=X(290.5),Y(360),Y(167.5);m=(np.hypot(gx-CX,gy-CY)<R+14).astype('u1');cv2.fillPoly(m,[np.int32([(X(262),Y(515)),(X(322),Y(515)),(X(312),Y(560)),(X(346),Y(640)),(X(352),Y(690)),(X(342),Y(759)),(X(244),Y(759)),(X(236),Y(690)),(X(238),Y(640)),(X(276),Y(560))])],1);HZ=Y(733)
def fill(a,m):                                                # membrane: the smoothest surface that joins the edge all round
    h,w=m.shape
    if h>40:
        sa=cv2.resize(a*(1-m[...,None]),(w//2,h//2),interpolation=cv2.INTER_AREA);sk=cv2.resize(1-m,(w//2,h//2),interpolation=cv2.INTER_AREA);sa=sa/np.maximum(sk,1e-3)[...,None];u=cv2.resize(fill(sa,(sk<.02).astype('f4')),(w,h),interpolation=cv2.INTER_LINEAR)
    else:u=np.repeat(np.repeat(((a*(1-m[...,None])).sum((0,1))/(1-m).sum())[None,None],h,0),w,1).astype('f4')
    o=a*(1-m[...,None])+u*m[...,None]
    for _ in range(60):o=a*(1-m[...,None])+cv2.blur(o,(3,3))*m[...,None]
    return o
S=im.copy();out_=np.r_[0:int(X(225)),int(X(362)):W];S[int(HZ)-6:]=im[int(HZ)-14:int(HZ)-6][:,out_].mean((0,1));F=fill(cv2.GaussianBlur(S,(0,0),2),m.astype('f4'));P=im.copy();q=sm(m,3)[...,None];P=P*(1-q)+(sm(F,5)+rn.normal(0,1.5,(H,W,1)))*q
a_,b_=int(X(232)),int(X(354));w_=b_-a_
for y in range(int(HZ)-6,int(Y(772))):t_=np.linspace(0,1,w_)[:,None];t_=t_*t_*(3-2*t_);v_=float(np.clip((Y(771)-y)/(Y(771)-Y(760)),0,1));e_=np.clip(np.minimum(np.arange(w_),w_-1-np.arange(w_))/12.,0,1)[:,None];P[y,a_:b_]=(im[y,a_-1-np.arange(w_)]*(1-t_)+im[y,b_+np.arange(w_)[::-1]]*t_)*v_*e_+im[y,a_:b_]*(1-v_*e_)          # trees go on behind the basket
D=(im-P)*(sm(cv2.erode(m,np.ones((5,5),'u1')),1.6)*np.clip((Y(690)-gy)/6,0,1))[...,None]
bk=np.zeros((H,W),'u1');cv2.fillPoly(bk,[np.int32([(X(247),Y(684)),(X(292),Y(682.5)),(X(338),Y(684)),(X(334),Y(712)),(X(327.5),Y(750)),(X(292),Y(754)),(X(259),Y(751)),(X(251),Y(712))])],255,cv2.LINE_AA);bk=np.clip((sm(bk/255.,1.4)-.35)/.4,0,1);in_=cv2.erode((bk>.5).astype('u1'),np.ones((17,17),'u1'));gr=np.clip((im[...,2]-im[...,1]+2)/9.,0,1);bk=np.where(in_>0,bk,bk*sm(gr,.8));B=np.dstack([im*bk[...,None],bk]).astype('f4');D=D*(1-bk[...,None])              # the basket is solid, everything above it is light on the sky
# on the word "nothing" the empty balloon is crushed: a simulated thin shell, coloured like clear film (what the photographed balloon adds to the sky, brighter where the film is seen from the side)
from metal import Shell
rr=np.hypot(gx-CX,gy-CY);ball=np.clip((R+16-rr)/6,0,1)*np.clip((CY+R*.985-gy)/8,0,1);DB,DR_=D*ball[...,None],D*(1-ball[...,None]);q_=np.clip(rr/R,0,1);MAT=(np.clip(sm(D,1.2),0,None)*1.25+(26+205*q_**5+38*np.exp(-((gx-CX+.35*R)**2+(gy-CY+.45*R)**2)/(.2*R)**2))[...,None]*np.float32([1.,.985,.95])).astype('f4');SH=Shell('shell_crush.npz',MAT,(CX,CY),R);TC=.85;GR=900.;FALL=112.                                        # moment of the crush, gravity in pixels (the balloon is some six metres wide), height of the basket above the meadow
NG=cv2.GaussianBlur(rn.normal(0,1,(1,W)).astype('f4'),(0,0),1.6)[0];NG=NG/NG.std()+.8*np.sin(np.arange(W)/7.)+.5*np.sin(np.arange(W)/2.7)
def frame(t):
    s=.86+.006*min(t,TC);v=t-TC;up=-62+30*min(t,TC+.05)+5*np.sin(t*2.1)*(1 if v<0 else np.exp(-v*4));sw=8*np.sin(t*1.25+.4);an=np.deg2rad(1.3*np.sin(t*1.25-.5));v1=.05+np.sqrt(2*FALL/GR);free=.5*GR*max(0.,v-.05)**2 if v>0 else 0.;up-=min(free,FALL);w1=v-v1
    if w1>0:up+=13*np.exp(-w1/.09)*abs(np.sin(w1*21))
    c,n=np.cos(an)*s,np.sin(an)*s;px,py=CX,CY+120;M=np.float32([[c,-n,px-c*px+n*py+sw],[n,c,py-n*px-c*py-up]]);Mb=M
    if w1>0:                                                    # the basket stands on the grass and tips over a little
        q=M@np.array([X(292),Y(752),1.]);a=np.deg2rad(11*(1-np.exp(-w1/.13)));T_=np.array([[np.cos(a),-np.sin(a),q[0]-np.cos(a)*q[0]+np.sin(a)*q[1]],[np.sin(a),np.cos(a),q[1]-np.sin(a)*q[0]-np.cos(a)*q[1]],[0,0,1]]);Mb=(T_@np.vstack([M,[0,0,1]]))[:2].astype('f4')
    wx,wy=wind(W,H,t,1);g=np.clip((gy-Y(770))/330,0,1)*9;o=cv2.remap(P,(gx-wx*g).astype('f4'),(gy-wy*g*.35).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);wp=lambda a,M_:cv2.warpAffine(a,np.float32(M_),(W,H),flags=cv2.INTER_LINEAR);b_l=wp(B,Mb)
    if w1>-.12:                                                 # the shadow comes up from below and meets the basket
        fx,fy=M@np.array([X(292),Y(752),1.]);fy=max(fy,0)+(max(0.,-w1)*GR*.5);k_=np.clip(1+w1/.12,0,1);o=o*(1-(.55*k_*np.exp(-((gx-fx-18)/(82))**2-((gy-fy+3)/(10))**2)+.22*k_*np.exp(-((gx-fx-55)/(145))**2-((gy-fy-1)/(15))**2))[...,None])
    bare=o.copy() if w1>0 else None
    if v<=0:o=o+wp(D,M);o=o*(1-b_l[...,3:])+b_l[...,:3];gl=np.exp(-((gx-(c*X(209)-n*Y(293)+M[0,2]))**2+(gy-(n*X(209)+c*Y(293)+M[1,2]))**2)/(60+22*np.sin(t*5))**2)[...,None];o=o+gl*np.float32([46,52,56])*(.7+.3*np.sin(t*6.3))
    else:
        fm=max(0.,free-FALL)*.86;w=M@np.array([CX,CY,1.]);b=M@np.array([CX,CY+R,1.]);r0=np.hypot(*(b-w));d=(b-w)/r0;gnd=(M@np.array([X(292),Y(752),1.]))[1]+14;mx_=gnd-b[1];more=min(fm,mx_);q_s=np.clip((fm-mx_)/110.,0,1);b=b+np.array([16*np.sin(min(w1,.6)*3) if w1>0 else 0,more])
        if w1<=0:o=o+wp(DR_,Mb)
        else:                                                   # slack ropes bend outwards while the film comes down
            rim=(Mb@np.array([X(292),Y(684),1.]))[1];neck=(M@np.array([CX,CY+R,1.]))[1];fr=(rim-b[1])/(rim-neck);fo=float(np.clip(w1/.17,0,1));o=o+wp(DR_,Mb@np.array([[1,0,0],[0,max(.2,fr),Y(684)*(1-max(.2,fr))],[0,0,1.]]))*(1-fo);top_=b-d*10;sl=np.clip(more/300.,0,1);m_=np.zeros((H,W),'u1');u_=np.linspace(0,1,24)[:,None]
            for xr,sd in((250,-1.),(276,-.45),(307,.45),(335,1.)):
                p0=Mb@np.array([X(xr),Y(685),1.]);C_=p0*(1-u_)+top_*u_+np.c_[sd*sl*62*np.sin(np.pi*u_[:,0]),sl*34*np.sin(np.pi*u_[:,0])];cv2.polylines(m_,[np.int32(np.round(C_*16))],False,255,4,cv2.LINE_AA,4)
            cv2.ellipse(m_,(int(top_[0]),int(top_[1]+16)),(9,17),0,0,360,255,-1,cv2.LINE_AA);m_=m_[...,None]/255.*fo;o=o*(1-m_)+np.float32([118,164,196])*(.86+.14*np.sin(gy*.9+gx*.6))[...,None]*m_
        o=o*(1-b_l[...,3:])+b_l[...,:3]
        k=4+np.clip(v/.17,0,1)**.8*74+np.clip((v-.17)/.3,0,1)*45;S_=900;L=SH.draw(k,S_,1);u=np.clip(v/.15,0,1);f=s*(1-.13*u);sy=1-.24*q_s;cc=b-d*r0*(1-.29*u)*sy;h_=np.deg2rad(16*max(0,min(w1,.6)));A=np.float32([[f*(1+.10*q_s)*np.cos(h_),-f*np.sin(h_),0],[f*sy*np.sin(h_),f*sy*np.cos(h_),0]]);A[:,2]=cc-A[:,:2]@np.array([S_/2,S_/2]);l=cv2.warpAffine(L,A,(W,H),flags=cv2.INTER_AREA);o=o*(1-.12*l[...,3:])+l[...,:3]*.66
    if w1>0:                                                    # blades of the meadow stand in front of what lies in it
        ex=np.clip((150-np.abs(gx[0]-fx))/40,0,1);tp=fy-(1.5+1.1*NG)*ex;gm=np.clip((gy-tp[None])/2.2,0,1)*np.clip(w1/.05,0,1)*(np.abs(gx-fx)<190);gm=(gm*(gy<fy+70))[...,None];o=o*(1-gm)+bare*gm
    j_=(np.exp(-v/.10) if v>0 else 0)+(.45*np.exp(-w1/.07) if w1>0 else 0);z=1.0+.018*t;return np.clip(cv2.warpAffine(o.astype('f4'),np.float32([[z,0,.5*W*(1-z)+15*j_*np.sin(t*91)],[0,z,.62*H*(1-z)+13*j_*np.sin(t*83)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101),0,255).astype('u1')
if A_:cv2.imwrite('t1.jpg',np.hstack([cv2.resize(frame(float(t)),(405,720),interpolation=cv2.INTER_AREA) for t in A_]),[1,90])
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','hook.mp4'],stdin=subprocess.PIPE)
    for n in range(61):p.stdin.write(frame(n/24).tobytes())
    p.stdin.close();p.wait()

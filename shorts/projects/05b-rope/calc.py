"""The numbers of this film, the same way of counting as in the long film: steel 5 GPa, 7,900 kg/m3, every piece loaded to its limit, no safety margin, rotation of the Earth included"""
import numpy as np
GM,RE,OM,S,D=3.986004e14,6.378137e6,7.292115e-5,5e9,7900.;RG=(GM/OM**2)**(1/3)
pot=lambda r:-GM/r-.5*(OM*r)**2
def widen(h):return np.exp(D*(pot(RE+h)-pot(RE))/S/2)        # width at height h (m) divided by the width at the ground
if __name__=='__main__':
    print('stationary orbit',(RG-RE)/1e3,'km;  steel hanging near the ground snaps at',S/D/9.81/1e3,'km, with fading gravity',RE/(RE*D*9.81/S-1)/1e3 if 0 else (lambda L:L)(1/(D*9.81/S-1/RE))/1e3,'km')
    w0=.002;top=w0*widen(RG-RE);AU=1.495979e11;nep=2*30.07*AU;print('lead 2 mm: top',top,'m =',top/AU,'AU =',top/nep,'x the orbit of Neptune;  lead 0.5 mm:',top/4/AU,'AU =',top/4/nep,'x')
    for h in (100,500,800,930,1000,1500,2000,2500,2800,2900,3000,3100,3500,4000,5000,5300,5600,5800,6000,8000,10000,16000,18000,19000,20000,25000,30000,35786):print(h,'km',f'{w0*widen(h*1e3):.4g} m')
    f=lambda W:np.interp(np.log(W/w0),np.log(widen(np.linspace(0,RG-RE,200001))),np.linspace(0,RG-RE,200001))/1e3
    for n,W in (('1.75 m man',1.75),('Golden Gate cable .92',.92),('Eiffel 330',330),('Everest 8849',8849),('Earth',1.2742e7),('Sun',1.3927e9),('Mercury orbit',2*.387*AU),('Neptune orbit',nep),('heliosphere 240 AU',240*AU)):print(n,'at',round(f(W)),'km')
    # a uniform cable of this steel let down from the satellite itself: how much hangs out when it snaps
    r=np.linspace(RE,RG,400001);d=pot(RG)-pot(r);print('let down from the satellite it snaps when',(RG-r[np.argmin(abs(d-S/D))])/1e3,'km are out')

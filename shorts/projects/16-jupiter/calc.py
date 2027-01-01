#!/usr/bin/env python3
"""Own numbers of Short 16 (Jupiter): the way down, the balloons, the weight.   pip install numpy CoolProp; python calc.py

Assumptions: mixture measured by the Galileo probe (helium to hydrogen 0.157), dry adiabat from 166.1 K at 1 bar, gravity 23.1 m/s2 at 6.5 degrees north,
ideal gas (good to about 1,000 bar, a few percent off below). Check: the probe measured 22 bar and 428 K at 132 to 133 km below the 1 bar level.
"""
import numpy as np, CoolProp.CoolProp as CP
R = 8.314462; h = 1 / (1 + .157 + .00237 + .0007); X = dict(H2=h, He=.157 * h, CH4=.00237 * h, NH3=.0007 * h)
M = (X['H2'] * 2.01588 + X['He'] * 4.0026 + X['CH4'] * 16.04 + X['NH3'] * 17.03) / 1e3; g = 23.1
def cp_h2(T):
    if T < 298: return CP.PropsSI('CP0MOLAR', 'T', T, 'P', 1e5, 'Hydrogen')
    t = T / 1e3; a = (33.066178, -11.363417, 11.432816, -2.772874, -.158558) if T < 1000 else (18.563083, 12.257357, -2.859786, .268238, 1.97799)   # NIST Shomate
    return a[0] + a[1] * t + a[2] * t * t + a[3] * t ** 3 + a[4] / t ** 2
cp = lambda T: X['H2'] * cp_h2(T) + X['He'] * 2.5 * R + X['CH4'] * (36 + .06 * (T - 298)) + X['NH3'] * (35 + .03 * (T - 298))
T, p, z, o = 166.1, 1e5, 0., []
while T < 2000: o.append((z / 1e3, p / 1e5, T)); d = p * M / R / T; T += g * M / cp(T) * 50; p += d * g * 50; z += 50
o = np.array(o); TOP = 16                                             # cloud tops (0.5 bar) lie 16 km above the 1 bar level (0.7 bar: 9 km, 0.4 bar: 21 km)
print(f'molar mass of the sky {M * 1e3:.2f} g/mol, hydrogen {X["H2"] * 100:.0f} %, helium {4.0026e-3 / M:.2f} times as heavy, lift of pure hydrogen {(1 - 2.01588e-3 / M) * 100:.0f} %')
for n, c in (('living room 20 C', 20), ('end of the probe 153 C', 153), ('polyester film 255 C', 255), ('gold 1064 C', 1064), ('steel 1400 C', 1400), ('steel 1450 C', 1450), ('titanium 1668 C', 1668)):
    i = np.argmax(o[:, 2] >= c + 273.15); print(f'{n:24s} {o[i, 0] + TOP:5.0f} km below the cloud tops, {o[i, 1]:7.1f} bar')
rho = 6.2e5 * M / R / 293.15
for dT in (50, 100): L = rho * (1 - 293.15 / (293.15 + dT)); D = (6 / np.pi * 8000 / L) ** (1 / 3); print(f'hot sky, {dT} degrees warmer: {L:.3f} kg/m3, for 8 tonnes {D:.0f} m wide, {np.pi * D * D * dT * 10 / 1e6:.0f} to {np.pi * D * D * dT * 20 / 1e6:.0f} MW (10 to 20 W/m2K)')
L = rho * (1 - 2.01588e-3 / M); print(f'pure cold hydrogen: {8000 / L * 6.2e5 * 2.01588e-3 / R / 293.15 / 1e3:.0f} tonnes of hydrogen to carry 8 tonnes')
for P, t in ((1e5, 166.1), (6.2e5, 293.15)): r = P * M / R / t; m = (P * 4.0026e-3 / R / t - r) * 4 / 3 * np.pi * .14 ** 3 + .003; print(f'party balloon, 28 cm, 3 g of rubber, at {P / 1e5:.1f} bar: falls with {np.sqrt(2 * m * g / (r * .47 * np.pi * .14 ** 2)) * 3.6:.0f} km/h')
print(f'London to Paris {344 / 47.4:.1f} s; 80 kg at 228 g = {80 * .228:.1f} t; shield lost {82 / 152 * 100:.0f} %; 6.2 bar = {(6.2 - 1.013) * 1e5 / 1025 / 9.81:.0f} m of sea water; 170 m/s = {170 * 3.6:.0f} km/h')

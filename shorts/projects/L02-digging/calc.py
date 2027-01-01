#!/usr/bin/env python3
"""Own numbers of L02: weight by depth, the air in an open shaft, the fall, the rubble.   pip install numpy CoolProp; python calc.py

Assumptions
- Earth: density by depth from the standard model PREM (Dziewonski and Anderson 1981), the ocean layer replaced by crust.
- Air: open at the top, at rest, real equation of state (Lemmon 2000, made for up to 2 GPa, used here up to 3 GPa).
  Case A: walls that never bend and are kept at 20 C. Case B: walls as hot as the rock (continental geotherm).
- Air turns solid: nitrogen 2.3 to 2.5 GPa at 20 C (measured), air 3.0 GPa (formula of Lemmon 2000, extrapolated from 265 K).
- The jumper: 80 kg, 200 km/h in normal air, density 1,060 kg/m3 without air in the lungs, squeezed like water. Rotation of the Earth ignored.
"""
import math, numpy as np, CoolProp
from CoolProp import AbstractState
R, G = 6371e3, 6.6743e-11
def rho(r):
    x, k = r / R, r / 1e3
    for top, c in ((1221.5, (13.0885, 0, -8.8381, 0)), (3480, (12.5815, -1.2638, -3.6426, -5.5281)), (5701, (7.9565, -6.4761, 5.5283, -3.0807)), (5771, (5.3197, -1.4836, 0, 0)),
                   (5971, (11.2494, -8.0298, 0, 0)), (6151, (7.1089, -3.8045, 0, 0)), (6346.6, (2.6910, .6924, 0, 0)), (6356, (2.9, 0, 0, 0)), (6372, (2.6, 0, 0, 0))):
        if k <= top: return 1e3 * (c[0] + c[1] * x + c[2] * x * x + c[3] * x ** 3)
r = np.arange(0, R + 1, 100.); d = np.array([rho(a) for a in r]); mid = (r[1:] + r[:-1]) / 2
m = np.concatenate([[0], np.cumsum(4 * np.pi * mid ** 2 * (d[1:] + d[:-1]) / 2 * 100)]); g = np.zeros_like(r); g[1:] = G * m[1:] / r[1:] ** 2
gz = lambda z: np.interp(R - z, r, g); g0 = g[-1]
def geotherm(z): return 273.15 + np.interp(z / 1e3, [0, 10, 20, 35, 50, 75, 100, 150, 200, 300, 410, 520, 660], [15, 220, 390, 560, 720, 950, 1150, 1330, 1410, 1470, 1550, 1600, 1640])
A = AbstractState('HEOS', 'Air'); A.specify_phase(CoolProp.iphase_supercritical)
def dens(T, p, x):
    for _ in range(80):
        A.update(CoolProp.DmassT_INPUTS, x, T); n = min(max(x - (A.p() - p) / A.first_partial_deriv(CoolProp.iP, CoolProp.iDmass, CoolProp.iT), x / 2), x * 1.5)
        if abs(n - x) < 1e-8 * x: return n
        x = n
    return x
def column(T, pmax, zmax=7e5, dz=50.):
    z, p, x, out = 0., 101325., 1.2, []
    while z <= zmax and p < pmax:
        x = dens(T(z), p, x); out.append((z, p, x)); y = dens(T(z + dz / 2), p + x * gz(z) * dz / 2, x); p += y * gz(z + dz / 2) * dz; z += dz
    return np.array(out)
if __name__ == '__main__':
    print('WEIGHT of 80 kg'); [print(f'  {z:7.1f} km  {80 * gz(z * 1e3) / g0:5.1f} kg') for z in (.392, 4, 12.262, 40, 660, 2000, 2891, 3265, 4981, 6371)]
    v = math.pi / 4 * R; print(f'RUBBLE of a shaft 1 m wide to the centre: {v / 1e6:.2f} million m3 = {v / 2.6e6:.1f} Great Pyramids'); print(f'KOLA PACE: {6371 / 12.262 * 19:.0f} years to the centre')
    for name, f in (('empty', (25740, 43.36)), ('filled', (42900, 72.29))): print(f'GRANITE LIMIT, hole {name}:', ', '.join(f'{(f[0] - f[1] * 10) / (1 + f[1] * k) / 1e3:.1f} km at {k * 1e3:.0f} C/km' for k in (.025, .015)))
    for name, T, pm in (('A walls at 20 C', lambda z: 293.15, 3.03e9), ('B walls as hot as the rock', geotherm, 2.6e9)):
        c = column(T, pm); at = lambda col, val: c[np.argmax(c[:, col] >= val), 0] / 1e3 if c[-1, col] >= val else float('nan')
        print('AIR', name, f'| pressure 2 atm at {at(1, 2 * 101325):.1f} km | as heavy as water at {at(2, 1000):.0f} km | 2.34 GPa at {at(1, 2.34e9):.0f} km, 2.54 GPa at {at(1, 2.54e9):.0f} km, 3.02 GPa at {at(1, 3.02e9):.0f} km')
        for ice in (1., 1.06):                                  # 1.06: the water in the body has turned to ice above 1 GPa
            b = 1060 * (1 + 7 * c[:, 1] / 2.2e9) ** (1 / 7) * np.where(c[:, 1] > 1e9, ice, 1); q = np.clip(1 - c[:, 2] / b, 0, 1)
            s = 55.6 * np.sqrt(1.2 / c[:, 2] * q * gz(c[:, 0]) / g0) * (b / 1060) ** (1 / 3); t = np.cumsum(50 / np.maximum(s, 1e-3)) / 3600
            print(f'  fall, body factor {ice}:', ' | '.join(f'{z} km {s[int(z * 20)] * 3.6:.1f} km/h after {t[int(z * 20)]:.1f} h' for z in (0, 12, 20, 40, 60, 113, 200, 250, 275, 300) if z * 20 < len(s)))

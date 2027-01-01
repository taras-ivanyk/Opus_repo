#!/usr/bin/env python3
"""Own numbers of Short 23 (hurricane and bomb).   python calc.py"""
import math
MT = 4.184e15                                                         # joules in a megaton
print(f'ten megatons every 20 minutes = {10 * MT / 1200:.1e} W; the range of NOAA, 5 to 20 e13 W, is one every {10 * MT / 5e13 / 60:.0f} to {10 * MT / 2e14 / 60:.0f} minutes')
print(f'72 a day = 720 megatons; 530 megatons (all tests) after {530 / 30:.1f} hours; after 18 hours {18 * 30}')
A = math.pi * 20e3 ** 2; print(f'eye of 20 km radius: 1 hPa = {A * 100 / 9.81 / 1e9:.1f} million tonnes, half a billion tonnes = {5e11 * 9.81 / A / 100:.0f} hPa, a deficit of 90 hPa = {A * 9000 / 9.81 / 1e12:.2f} billion tonnes')
Q = 2.1e13 * 1025 * 3990 * 2; print(f'21,000 km3 by 2 degrees = {Q:.1e} J = {Q / 1.057e20:.1f} times the primary energy of the USA in 2019; ice for it {Q / (334e3 + 3990 * 27) / 917 / 1e9:.0f} km3; share of the Great Lakes {21000 / 22684 * 100:.0f} %')
print(f'fireball 6.2 km in an eye of 40 km: one {40 / 6.2:.1f}th; Debbie {98 * 1.852:.0f} to {68 * 1.852:.0f} km/h = {(1 - 68 / 98) * 100:.0f} %; 260 km/h minus 15 % = {260 * .85:.0f}; strong breeze {10.8 * 3.6:.0f} to {13.8 * 3.6:.0f} km/h')

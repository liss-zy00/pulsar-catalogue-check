"""Which of the two catalogue periods of PSR J2215+4524 is right? Test on the public pulse times of I-LOFAR.
Data: J2215+45.tar from https://zenodo.org/records/4438541 (23 MB).  Usage: python code/period_J2215.py J2215+45.tar      (needs numpy, astropy)"""
import re, sys, tarfile
import numpy as np, astropy.units as u
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation

F1, EPOCH, DM, TURN = -7.044e-16, 59534, 18.5917, 1 / 86164.0905      # Hz/s, MJD, pc/cm3, one turn per sidereal day in Hz
LOFAR = .367223663748 * (1 + 1.550519768e-8)                           # McKenna et al. 2024, from TCB to TDB
CHIME = .36723529308 + F1 * (EPOCH - 59241) * 86400                    # Dong et al. 2023, moved to the same epoch
sessions = {}
with tarfile.open(sys.argv[1]) as t:
    for m in t:
        if not m.name.endswith('.tim') or 'merged' in m.name: continue
        toa = [(l.split()[1], l.split()[2]) for l in t.extractfile(m).read().decode('latin1').splitlines() if len(l.split()) >= 5 and re.fullmatch(r'\d{5}\.\d+', l.split()[2])]
        k = m.name.replace('_corrected', '')
        if '_corrected' in m.name or k not in sessions: sessions[k] = toa
rows = [(k, float(f), int(d.split('.')[0]), float('0.' + d.split('.')[1])) for k, v in sessions.items() for f, d in v]
ses, freq = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
T = Time(np.array([r[2] for r in rows]), np.array([r[3] for r in rows]), format='mjd', scale='utc', location=EarthLocation.from_geodetic(-7.9219 * u.deg, 53.0949 * u.deg, 75 * u.m))
b = T.tdb + T.light_travel_time(SkyCoord('22h15m46.847s', '+45d24m43.35s'))
s = ((b.jd1 - 2400000.5 - EPOCH) + b.jd2) * 86400 - 4148.808 * DM / freq ** 2
print(f'{len(s)} pulses in {len(set(ses))} sessions. The two periods differ by {(CHIME - LOFAR) / TURN:.5f} turns per sidereal day')
print('turns_per_sidereal_day,spread_ms')
for n in range(-3, 4):                                                 # 0 is LOFAR, +1 is CHIME
    ph = (LOFAR + n * TURN) * s + .5 * F1 * s ** 2; r = (ph - np.angle(np.exp(2j * np.pi * ph).mean()) / 2 / np.pi + .5) % 1 - .5
    X = np.c_[np.ones_like(s), s / 1e7, (s / 1e7) ** 2]
    for _ in range(4): r = (r - X @ np.linalg.lstsq(X, r, rcond=None)[0] + .5) % 1 - .5
    print(f'{n},{1e3 * r.std() / LOFAR:.1f}')
num = den = 0; noise = []
for q in set(ses):                                                     # inside each session only: no counting of turns from day to day
    k = ses == q
    if k.sum() < 3 or np.ptp(s[k]) < 600: continue
    ph = LOFAR * s[k] + .5 * F1 * s[k] ** 2; r = (ph - np.angle(np.exp(2j * np.pi * ph).mean()) / 2 / np.pi + .5) % 1 - .5; x = s[k] - s[k].mean()
    num += (x * r).sum(); den += (x * x).sum(); noise += list(r - r.mean())
print(f'inside the sessions alone: true minus LOFAR = {-num / den / TURN:.3f} +- {np.std(noise) / den ** .5 / TURN:.3f} turns per sidereal day (CHIME would be 1)')

"""Pairs of entries of the ATNF catalogue that look like the same pulsar listed twice.
Usage: python code/duplicates.py psrcat.db      (needs numpy; about 1 minute)
Rule: periods equal within 0.1 %, dispersion measures within 3 or 5 %, less than 1.5 degrees apart. Pulsars of the same globular cluster are left out.
Chance: the periods are exchanged 300 times between pulsars of similar dispersion measure."""
import re, sys
import numpy as np

rows = []
for block in re.split(r'^@-+.*$', open(sys.argv[1], encoding='latin1').read(), flags=re.M):
    g = {}
    for line in block.splitlines():
        if line and line[0] != '#': g.setdefault(line.split()[0], line.split()[1:])
    name = g.get('PSRJ', g.get('PSRB'))
    if not name or 'DM' not in g or not ('F0' in g or 'P0' in g): continue
    period = float(g['P0'][0]) if 'P0' in g else 1 / float(g['F0'][0])
    angle = lambda s, k: (-1 if s[0] == '-' else 1) * sum(abs(float(x)) / 60 ** i for i, x in enumerate(s.lstrip('+-').split(':'))) * k
    if 'RAJ' in g and 'DECJ' in g:
        ra, dec = np.radians(angle(g['RAJ'][0], 15)), np.radians(angle(g['DECJ'][0], 1))
    elif 'ELONG' in g:
        lon, lat, tilt = np.radians(float(g['ELONG'][0])), np.radians(float(g['ELAT'][0])), np.radians(23.4392911)
        x, y, z = np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)
        ra, dec = np.arctan2(y * np.cos(tilt) - z * np.sin(tilt), x), np.arcsin(y * np.sin(tilt) + z * np.cos(tilt))
    else: continue
    cluster = bool(re.search(r'\d[A-Z]{1,2}$', name[0])) or 'GC:' in ' '.join(g.get('ASSOC', ['']))
    rows.append((name[0], period, float(g['DM'][0]), ra, dec, cluster))

name = np.array([r[0] for r in rows]); P, DM, ra, dec = (np.array([r[k] for r in rows], float) for k in (1, 2, 3, 4)); cluster = np.array([r[5] for r in rows])
v = np.c_[np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)]
i, j = np.nonzero(np.triu(v @ v.T > np.cos(np.radians(1.5)), 1))
keep = (np.abs(DM[i] - DM[j]) < np.maximum(3, .05 * np.maximum(DM[i], DM[j]))) & ~(cluster[i] & cluster[j]); i, j = i[keep], j[keep]
same = lambda q: np.abs(q[i] / q[j] - 1) < 1e-3
for a, b in zip(i[same(P)], j[same(P)]): print(name[a], name[b], P[a], P[b], DM[a], DM[b], round(float(np.degrees(np.arccos(min(1, v[a] @ v[b])))), 4), sep=',')
order, draw, chance = np.argsort(DM), np.random.default_rng(7), []
for _ in range(300):
    q = P.copy()
    for s in range(0, len(order), 60): k = order[s:s + 60]; q[k] = P[draw.permutation(k)]
    chance.append(int(same(q).sum()))
print(f'{same(P).sum()} pairs found; by chance {np.mean(chance):.2f} on average, {max(chance)} at most', file=sys.stderr)

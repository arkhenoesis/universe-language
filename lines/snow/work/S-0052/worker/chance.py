"""Step 6: how many groups of that size, duration and spread come by chance, in the shower of the group, in that year's list?
Each entry's clock is moved by a random amount within a window of 30 minutes (+-15), 1,000 times. usage: chance.py DATAFOLDER [window in s]
Counted: separate sets of at least n entries with duration, speed spread and direction spread not above those of the group.
Shower: SonotaCo's own label; groups outside showers: all entries with the labels of the group's members ('spo').
CAMS has no label: all CAMS entries outside the zones of the big showers."""
import sys, time, numpy as np
from itertools import combinations
from groups import *
from lib import *
from judge import ROWS
D = sys.argv[1]; W = float(sys.argv[2]) if len(sys.argv) > 2 else 1800.; N = 1000; rng = np.random.default_rng(6)
R = dict(ROWS); R[7] = list(range(12509, 12513)); R[8] = list(range(13591, 13595))
print(f'window {W:.0f} s, {N} times. group shower year | entries in the shower, highest number in one hour | duration | mean number of chance groups | share of runs with at least one | groups as good in the list itself')
for k in G:
    n, dt, dv, _, th, _, sh, y = G[k]; T0 = time.time(); s = np.load(f'{D}/{"C" if k in (7, 8) else "S"}{y}.npz'); r = R[k]
    if k in (7, 8):
        m = np.ones(len(s['ra']), bool)
        for z in ('GEM', 'ORI'): m &= ~zone(s['ra'], s['dec'], s['vg'], z)
        m &= ~((angle(unit(s['ra'], s['dec']), unit(48., 58.)) < 12) & (abs(s['vg']-59) < 8)); lab = 'CAMS outside GEM ORI PER'
    else:
        l = set(s['q_shower'][r].tolist()); m = np.isin(s['q_shower'], list(l)); lab = '+'.join(sorted(l))
    t0 = s['step'][m].astype(float)*STEP; v, u = s['vg'][m], unit(s['ra'][m], s['dec'][m])
    st = np.ptp(s['step'][r])*STEP; dvs = np.ptp(s['vg'][r]); ths = max(float(angle(unit(s['ra'][a], s['dec'][a]), unit(s['ra'][b], s['dec'][b]))) for a, b in combinations(r, 2))
    hr = np.bincount((t0//3600).astype(int)).max()
    for d in ([st] if k not in (4, 10, 12) else [st, 8.64]):
        c = []
        o = np.argsort(t0, kind='stable'); real = events(list(sets(t0[o], v[o], u[o], n, d, dvs, ths)))
        for _ in range(N):
            t = np.round((t0+rng.uniform(-W/2, W/2, len(t0)))/STEP)*STEP; o = np.argsort(t, kind='stable')
            c.append(events(list(sets(t[o], v[o], u[o], n, d, dvs, ths))))
        c = np.array(c); print(f'{k:3d} {lab} {y} | {m.sum()} {hr}/h | {d:.3f} s n={n} | {c.mean():.3f} +- {c.std()/N**.5:.3f} | {(c>0).mean():.3f} | {real}   ({time.time()-T0:.0f} s)', flush=True)

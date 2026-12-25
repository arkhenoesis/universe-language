"""Test on invented lists only: plant a group with the printed numbers of each row, look for it.
Rates are guesses made before any list was opened."""
import sys, time, numpy as np
from itertools import combinations
from groups import *
from lib import *
rng = np.random.default_rng(52)
PEAK = {'ORI':294,'GEM':347.6,'COM':352,'LYR':111,'SPE':252}
NUM = {'ORI':(1500,3.),'GEM':(4000,.7),'COM':(250,5.),'LYR':(300,1.),'SPE':(200,4.)}   # number a year, width in days
def invented(nspo=18000, mult=1.):
    day = rng.integers(0, 365, int(nspo*mult)); t = [day+rng.uniform(.4, .8, len(day))]
    ra = [rng.uniform(0, 360, len(day))]; dec = [np.degrees(np.arcsin(rng.uniform(-.4, 1, len(day))))]
    v = [rng.uniform(12, 72, len(day))]
    for s, (N, w) in NUM.items():
        N = int(N*mult); d = np.floor(rng.normal(PEAK[s], w, N))+rng.uniform(.4, .8, N); r, de, sp = SHOWER[s]
        t.append(d); ra.append(r+rng.normal(0, 1.3, N)/np.cos(np.radians(de))); dec.append(de+rng.normal(0, 1.1, N)); v.append(sp+rng.normal(0, 1.2, N))
    return [np.concatenate(x) for x in (t, ra, dec, v)]
def plant(g):
    """draw a group with the spreads of the row"""
    n, dt, dv, _, th, _, sh, _ = g
    r, d, s = SHOWER.get(sh, (rng.uniform(20, 340), rng.uniform(0, 75), rng.uniform(25, 65)))
    w = lambda x: (x-x.min())/(x.max()-x.min())
    vs = s+dv*(w(rng.random(n))-.5)
    p = rng.normal(size=(n, 2))
    for _ in range(60):
        ra, dec = r+p[:, 0]/np.cos(np.radians(d)), d+p[:, 1]; u = unit(ra, dec)
        p *= th/max(angle(u[a], u[b]) for a, b in combinations(range(n), 2))
    k = round(dt/STEP); st = np.sort(rng.integers(0, k+1, n)); st[0], st[-1] = 0, k
    c = {'ORI':294,'GEM':347,'COM':352,'LYR':111,'SPE':252}.get(sh, rng.integers(0, 365))
    return c+rng.uniform(.45, .75)+st*1e-5, ra, dec, vs
if __name__ == '__main__':
    T0 = time.time(); reps = int(sys.argv[1])
    for mult in (1., 2.):
        res = {k: [0, 0, 0, 0] for k in G}
        for rep in range(reps):
            base = invented(mult=mult)
            for k, g in G.items():
                pl = plant(g); a = [np.concatenate([x, y]) for x, y in zip(base, pl)]
                N0 = len(base[0]); a[0] = np.round(a[0], 5)
                o = np.argsort(a[0], kind='stable'); t, ra, dec, v = [x[o] for x in a]; t = t*86400
                true = tuple(int(x) for x in np.nonzero(o >= N0)[0])
                f = direct(t, ra, dec, v, g); ok = true in [tuple(sorted(s)) for s in f]
                res[k][0] += ok; res[k][1] += ok and len(f) == 1; res[k][2] += len(f)-ok
                cl = dbscan(scale(t, ra, dec, v), EPS[g[7]]); res[k][3] += true in [tuple(c) for c in cl]
        print(f'# invented lists, rates x{mult}, {reps} lists; per group: right one found, right and the only one, wrong sets per list, DBSCAN gives exactly the planted set')
        for k in G: a = res[k]; print(f'{k:3d} {G[k][6]} n={G[k][0]} {a[0]/reps:5.2f} {a[1]/reps:5.2f} {a[2]/reps:7.2f} {a[3]/reps:5.2f}')
    print('seconds', round(time.time()-T0))

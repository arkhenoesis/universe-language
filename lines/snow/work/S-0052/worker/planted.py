"""The matching program on the REAL lists with shuffled clocks (+-15 min): plant a group with the printed numbers, look for it.
Also: wrong sets per row when nothing is planted, in the year of the row and in all 16 years. usage: planted.py DATAFOLDER times"""
import sys, numpy as np
from groups import *
from lib import *
import test_invented as ti
from find import year
D, N = sys.argv[1], int(sys.argv[2]); rng = np.random.default_rng(11); Y = {y: year(y) for y in range(2007, 2023)}
def shuf(a):
    t = np.round(a['step']+rng.uniform(-900, 900, len(a['step']))/STEP); o = np.argsort(t, kind='stable'); return t[o]*STEP, a['ra'][o], a['dec'][o], a['vg'][o]
print(f'{N} times. row | right one found | right and the only one | wrong sets a list (its year) | wrong sets in all years, one shuffle each of {min(N,10)}')
W = {k: 0 for k in G}
for _ in range(min(N, 10)):
    for y, a in Y.items():
        b = shuf(a)
        for k, g in G.items(): W[k] += len(direct(*b, g))
for k, g in G.items():
    a = Y[g[7]]; z = zone(a['ra'], a['dec'], a['vg'], g[6]) if g[6] != 'spo' else np.ones(len(a['ra']), bool)
    pool = a['step'][z]; r = [0, 0, 0]
    for _ in range(N):
        t, ra, dec, v = shuf(a); p = ti.plant(g); st = np.round(p[0]*1e5); st = (st-st.min()+rng.choice(pool))*STEP
        t, ra, dec, v = [np.concatenate(x) for x in zip((t, ra, dec, v), (st, *p[1:]))]; M = len(t)-g[0]
        o = np.argsort(t, kind='stable'); t, ra, dec, v = t[o], ra[o], dec[o], v[o]; true = tuple(int(x) for x in np.nonzero(o >= M)[0])
        f = [tuple(sorted(s)) for s in direct(t, ra, dec, v, g)]; ok = true in f; r[0] += ok; r[1] += ok and len(f) == 1; r[2] += len(f)-ok
    print(f'{k:3d} {g[6]} {g[7]} | {r[0]/N:.2f} | {r[1]/N:.2f} | {r[2]/N:.2f} | {W[k]/min(N,10):.2f}', flush=True)

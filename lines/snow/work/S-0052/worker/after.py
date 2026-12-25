"""AFTERWARDS (not in the plan). usage: after.py DATAFOLDER
A. sets of four or more SonotaCo entries with duration zero in the Data Center clock (speed spread <= 3 km/s, direction <= 5 deg), judged.
B. chance numbers with double entries merged first: groups of the TRUE number of meteors.
C. chance numbers when double entries keep together: groups of the PRINTED number of entries out of two or more meteors.
D. CAMS without places: pairs within 2 s with begin and end heights within 1 km, speed within 1 km/s, direction within 5 deg."""
import sys, numpy as np
from itertools import combinations
from groups import *
from lib import *
from doubles import tab, pairs, comp
from judge import ROWS, groups_of
D = sys.argv[1]; rng = np.random.default_rng(7); N = 1000
def lab(n, i, j):
    p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in zip(i.tolist(), j.tolist()): p[max(f(a), f(b))] = min(f(a), f(b))
    return np.array([f(x) for x in range(n)])
C = {}
def year(y):
    if y not in C:
        T, u, X, o = tab(y); i, j = pairs(T['t'], 2.); c = comp(T, i, j); m = c['d'] < 5; C[y] = (T, u, X, lab(len(o), i[m], j[m]), o)
    return C[y]
print('A. duration zero: year, day, n entries, mean RA Dec speed, true meteors (sets joined by pairs under 5 km and 2 s)')
tot = [0, 0]
for y in range(2007, 2023):
    s = np.load(f'{D}/S{y}.npz'); T, u, X, L, o = year(y); st = s['step'][o]; q = np.argsort(st, kind='stable'); inv = q
    ss = list(sets(st[q]*STEP, X['vg'][q], u[q], 4, 0., 3., 5.)); par = {}
    for a in ss:
        k = [x for x in par if set(par[x]) & set(a)]; new = set(a).union(*[par.pop(x) for x in k]); par[min(new)] = new
    for g in par.values():
        g = [int(q[x]) for x in g]; r = [int(x) for x in o[g]]; n = len(set(L[g].tolist())); tot[0] += 1; tot[1] += n < 4
        name = [k for k in ROWS if set(ROWS[k]) & set(r)]
        print(f'  {y} day {st[g[0]]/1e5:.5f} n={len(g)} RA {s["ra"][r].mean():.0f} Dec {s["dec"][r].mean():.0f} v {s["vg"][r].mean():.0f} {s["q_shower"][r][0]} true {n} {"row "+str(name[0]) if name else ""}')
print(f'  sum {tot[0]}, below four true meteors {tot[1]}')
print('B/C. row | true n, duration (own clock) | B: chance groups of true n in that duration, merged list | C: chance groups of the printed n entries (two or more meteors), double entries kept together')
for k, r in ROWS.items():
    n, dt, dv, _, th, _, sh, y = G[k]; T, u, X, L, o = year(y); pos = {int(a): b for b, a in enumerate(o)}; g = np.array([pos[x] for x in r]); lb = set(X['q_shower'][g].tolist())
    m = np.isin(X['q_shower'], list(lb)); t, v, uu, l = T['t'][m], X['vg'][m], u[m], L[m]; own = np.unique(L[g]); nt = len(own)
    if nt < 2: print(f'{k:3d} | one meteor | - | -'); continue
    first = np.unique(l, return_index=True)[1]; dur = np.ptp(T['t'][own]); step = np.ptp(np.load(f'{D}/S{y}.npz')['step'][r])*STEP
    dvs = max(X['vg'][g].max()-X['vg'][g].min(), 0); ths = max(float(angle(u[a], u[b])) for a, b in combinations(g, 2)); b = []; c = []
    _, li = np.unique(l, return_inverse=True)
    for _ in range(N):
        off = rng.uniform(-900, 900, li.max()+1); tt = t+off[li]
        w = tt[first]; q = np.argsort(w); b.append(events(list(sets(w[q], v[first][q], uu[first][q], nt, dur, dvs, ths))) if nt > 2 else int(((w[q][1:]-w[q][:-1]) <= dur).sum()))
        w = np.round(tt/STEP)*STEP; q = np.argsort(w, kind='stable'); z = l[q]; c.append(events([x for x in sets(w[q], v[q], uu[q], n, step, dvs, ths) if len(set(z[list(x)].tolist())) > 1]))
    print(f'{k:3d} | {nt} in {dur:.2f} s | {np.mean(b):.2f} | {np.mean(c):.3f}', flush=True)
print('D. CAMS: year network entries | pairs, per 10,000 | expected by chance (half the count at +1 min, +2 min)')
for y in range(2010, 2017):
    s = np.load(f'{D}/C{y}.npz')
    for net in ('CAMS California', 'other'):
        m = (s['src'] == 'CAMS California') == (net != 'other')
        if m.sum() < 500: continue
        o = np.argsort(s['step'][m], kind='stable'); f = lambda k: s[k][m][o]; t = f('step')*STEP; U = unit(f('ra'), f('dec')); hb, he, v = f('hb'), f('he'), f('vg'); out = []
        for q in (0, 60, 120):
            i, j = pairs(t, 2., q); out.append(int(((abs(hb[i]-hb[j]) < 1)&(abs(he[i]-he[j]) < 1)&(abs(v[i]-v[j]) < 1)&(angle(U[i], U[j]) < 5)).sum()))
        print(f'  {y} {net} {m.sum()} | {out[0]} = {1e4*out[0]/m.sum():.0f} | {out[1]/2}, {out[2]/2}')

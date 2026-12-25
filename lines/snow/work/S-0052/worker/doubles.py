"""Step 5: pairs of entries within 2 s and 5 km at the same height, per year, and the same with clocks shifted by one minute.
usage: doubles.py DATAFOLDER. SonotaCo only: CAMS places could not be had. Clock: the list's own day number (0.01 s)."""
import sys, numpy as np
from datetime import date
from geo import compare
from lib import unit, angle
D = sys.argv[1]; F = ('lon1','lat1','h1','lon2','lat2','h2','dur')
def tab(y):
    s = np.load(f'{D}/S{y}.npz'); w = date(y,1,1).toordinal()-date(1858,11,17).toordinal()-1
    T = {q: s['q_'+q] for q in F}; T['t'] = (s['q_mjd']-w)*86400; o = np.argsort(T['t'], kind='stable')
    T = {k: v[o] for k, v in T.items()}; return T, unit(s['ra'][o], s['dec'][o]), {k: s[k][o] for k in ('vg','mag','q_shower','q_ncam','q_er')}, o
def pairs(t, lim, shift=0.):
    """A shifted count sees a pair from both sides of the window, a real count sees it once: so halve the shifted count.
    index pairs (i, j), j's clock shifted, |t_j+shift-t_i| < lim; without shift each pair once"""
    lo, hi = np.searchsorted(t+shift, t-lim, 'right'), np.searchsorted(t+shift, t+lim, 'left'); n = hi-lo
    i = np.repeat(np.arange(len(t)), n); j = np.concatenate([np.arange(a, b) for a, b in zip(lo, hi)]) if n.sum() else np.array([], int)
    return (i[i < j], j[i < j]) if shift == 0 else (i, j)
def comp(T, i, j):
    return compare({k: v[i] for k, v in T.items()}, {k: v[j] for k, v in T.items()})
def nclus(n, i, j):
    p = np.arange(n)
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in zip(i, j): p[f(a)] = f(b)
    return sum(f(x) == x for x in range(n))
if __name__ == '__main__':
    print('year entries | pairs within 2 s and 5 km, per 10,000 entries | expected by chance: half the count with clocks shifted by +1 min, +2 min | surplus entries (entries minus meteors) % | pairs 5-20 km real, by chance | 20-100 km real, by chance | direction difference of the pairs: median, 90 %, share above 5 deg | share of pairs in sets of 3 or more')
    H = []; HS = []; tot = np.zeros(8); far = []
    for y in range(2007, 2023):
        T, u, X, _ = tab(y); n = len(T['t']); i, j = pairs(T['t'], 2.); c = comp(T, i, j); m = c['d'] < 5; th = angle(u[i], u[j])
        s = [comp(T, *pairs(T['t'], 2., q))['d'] for q in (60., 120.)]; k = nclus(n, i[m], j[m]); a = th[m]
        b = lambda x, l, h: int(((x >= l)&(x < h)).sum()); deg = np.bincount(np.r_[i[m], j[m]], minlength=n)
        r = [n, m.sum(), b(s[0],0,5)/2, b(s[1],0,5)/2, n-k, b(c['d'],5,20), (b(s[0],5,20)+b(s[1],5,20))/4, 0]; tot += r
        print(f'{y} {n} | {int(m.sum())} = {1e4*m.sum()/n:.0f} | {r[2]}, {r[3]} | {n-k} = {100*(n-k)/n:.1f} % | {r[5]}, {r[6]:.1f} | {b(c["d"],20,100)}, {(b(s[0],20,100)+b(s[1],20,100))/4:.1f} | {np.median(a):.2f} {np.percentile(a,90):.2f} {100*(a>5).mean():.1f} % | {100*np.mean((deg[i[m]]>1)|(deg[j[m]]>1)):.0f} %')
        H.append(np.c_[c['d'], abs(c['dt']), th, abs(X['mag'][i]-X['mag'][j]), abs(X['vg'][i]-X['vg'][j])]); HS.append(np.concatenate(s))
        i, j = pairs(T['t'], 10.); c = comp(T, i, j); q = c['d'] < 5; far.append(abs(c['dt'][q]))
    print(f'all {int(tot[0])} | {int(tot[1])} = {1e4*tot[1]/tot[0]:.0f} | {tot[2]}, {tot[3]} | {int(tot[4])} = {100*tot[4]/tot[0]:.1f} % | {int(tot[5])}, {tot[6]:.1f}')
    H = np.concatenate(H); HS = np.concatenate(HS); e = [0,.5,1,2,3,5,10,20,50,100,200,500,2000]
    print('distance at the same height, pairs within 2 s, all years: edges km', e); print(' real   ', np.histogram(H[:,0], e)[0].tolist()); print(' expected by chance', (np.histogram(HS, e)[0]/4).tolist())
    m = H[:,0] < 5; print('pairs below 5 km: difference in brightness (mag) median', np.median(H[m,3]).round(2), '; pairs above 100 km:', np.median(H[H[:,0]>100,3]).round(2))
    f = np.concatenate(far); print('AFTERWARDS pairs below 5 km by clock difference, edges 0 .25 .5 1 1.5 2 3 4 6 8 10 s:', np.histogram(f, [0,.25,.5,1,1.5,2,3,4,6,8,10])[0].tolist())

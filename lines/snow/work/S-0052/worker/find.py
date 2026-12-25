"""Step 2. usage: find.py DATAFOLDER. Direct search and DBSCAN in the Data Center lists."""
import sys, json, time, numpy as np
from groups import *
from lib import *
D = sys.argv[1]
def year(y):
    P = [('S', np.load(f'{D}/S{y}.npz'))]+([('C', np.load(f'{D}/C{y}.npz'))] if 2010 <= y <= 2016 else [])
    K = ('step','ra','dec','vg','era','edec','evg','hb','he')
    a = {k: np.concatenate([p[k] for _, p in P]) for k in K}
    a['net'] = np.concatenate([np.full(len(p['ra']), n) for n, p in P]); a['row'] = np.concatenate([np.arange(len(p['ra'])) for _, p in P])
    o = np.argsort(a['step'], kind='stable'); return {k: v[o] for k, v in a.items()}
def show(a, s):
    s = list(s); u = unit(a['ra'], a['dec']); t = a['step']*STEP; dt, dv, th = spreads(t, a['vg'], u, s)
    lo, hi = min(s, key=lambda i: a['vg'][i]), max(s, key=lambda i: a['vg'][i])
    return dict(n=len(s), dt=round(float(dt), 3), dv=round(float(dv), 3), th=round(th, 3), edv=round(float(np.hypot(a['evg'][lo], a['evg'][hi])), 3),
        day=round(float(a['step'][s[0]]/1e5), 5), ra=round(float(a['ra'][s].mean()), 1), dec=round(float(a['dec'][s].mean()), 1), v=round(float(a['vg'][s].mean()), 1),
        net=''.join(a['net'][s]), rows=[int(a['row'][i]) for i in s])
def fits(r, g, tol=.02, tolt=STEP+.01):
    return r['n'] == g[0] and abs(r['dt']-g[1]) <= tolt and abs(r['dv']-g[2]) <= tol and abs(r['th']-g[4]) <= tol
if __name__ == '__main__':
    T = time.time(); Y = {y: year(y) for y in range(2007, 2023)}; out = {}
    print('## DBSCAN with the printed epsilon, smallest group 4 (point itself counted)')
    for y, a in Y.items():
        cl = dbscan(scale(a['step']*STEP, a['ra'], a['dec'], a['vg']), EPS[y])
        print(f'{y} eps {EPS[y]} meteors {len(a["ra"])}: {len(cl)} groups, paper {NCL[y]}')
        for s in cl:
            r = show(a, s); m = [k for k, g in G.items() if fits(r, g)]; print('   ', 'ROW '+str(m) if m else '-', r)
    print('## direct search in the year of the critic, then in all years')
    for k, g in G.items():
        for y, a in Y.items():
            f = direct(a['step']*STEP, a['ra'], a['dec'], a['vg'], g)
            if y == g[7] or f: print(f'group {k} {g[6]} printed dt {g[1]} dv {g[2]}+-{g[3]} th {g[4]}+-{g[5]} | {y}{"*" if y == g[7] else ""}: {len(f)} sets')
            for s in f[:12]: print('     ', show(a, s))
            out.setdefault(k, {})[y] = [show(a, s) for s in f]
    json.dump(out, open(f'{D}/direct.json', 'w')); print('seconds', round(time.time()-T))

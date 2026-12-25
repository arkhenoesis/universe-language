"""Search for groups. Numbers are fixed before any list was opened."""
import numpy as np
from itertools import combinations
from groups import STEP, SHOWER, ZONE_DEG, ZONE_V

def unit(ra, dec):
    r, d = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(d)*np.cos(r), np.cos(d)*np.sin(r), np.sin(d)], -1)

def angle(u, w):
    """angle in degrees, exact also for small angles"""
    return np.degrees(2*np.arcsin(np.clip(np.linalg.norm(u-w, axis=-1)/2, 0, 1)))

def spreads(t, v, u, idx):
    idx = list(idx)
    th = max(float(angle(u[a], u[b])) for a, b in combinations(idx, 2))
    return t[idx].max()-t[idx].min(), v[idx].max()-v[idx].min(), th

def zone(ra, dec, v, sh):
    if sh == 'spo':
        return np.ones(len(ra), bool)
    r, d, s = SHOWER[sh]
    return (angle(unit(ra, dec), unit(r, d)) < ZONE_DEG) & (abs(v-s) < ZONE_V)

def sets(t, v, u, n, dtmax, dvmax, thmax):
    """all sets of n meteors with duration, speed spread and direction spread up to the limits.
    t must be sorted. Yields tuples of indices."""
    N = len(t); cnt = np.zeros(N, int); nb = {}
    k = 1; e = 1e-6
    while k < N:
        near = t[k:]-t[:-k] <= dtmax+e
        if not near.any(): break
        i = np.nonzero(near)[0]
        i = i[abs(v[i+k]-v[i]) <= dvmax+e]
        i = i[angle(u[i], u[i+k]) <= thmax+e]
        cnt[i] += 1
        for a in i: nb.setdefault(int(a), []).append(int(a)+k)
        k += 1
    for a in np.nonzero(cnt >= n-1)[0]:
        a = int(a); ns = {b: set(nb.get(b, ())) for b in nb[a]}
        def grow(cur, cand):
            if len(cur) == n: yield tuple(cur); return
            for q, b in enumerate(cand):
                if len(cur)+len(cand)-q < n: return
                yield from grow(cur+[b], [c for c in cand[q+1:] if c in ns[b]])
        yield from grow([a], nb[a])

def direct(t, ra, dec, v, g, tol=0.02, tolt=STEP+0.01):
    """sets that match the printed row g: duration within one step, spreads within tol. t sorted, s."""
    n, dt, dv, _, th, _, sh, _ = g
    m = np.nonzero(zone(ra, dec, v, sh))[0]
    tt, vv, uu = t[m], v[m], unit(ra[m], dec[m])
    out = []
    for s in sets(tt, vv, uu, n, dt+tolt, dv+tol, th+tol):
        a, b, c = spreads(tt, vv, uu, s)
        if abs(a-dt) <= tolt and abs(b-dv) <= tol and abs(c-th) <= tol:
            out.append(tuple(int(m[j]) for j in s))
    return out

def scale(t, ra, dec, v, span=None):
    """the paper's scaling: each number to [-1,1] by its smallest and largest value in the year, time to [-1e5,1e5]"""
    f = lambda x: 2*(x-x.min())/(x.max()-x.min())-1
    ts = 1e5*f(t) if span is None else 2e5*(t-t.min())/span
    return np.stack([ts, f(v), f(ra), f(dec)], -1)

def dbscan(X, eps, minpts=4):
    """DBSCAN as in scikit-learn (the point itself counts). X sorted by its first column."""
    N = len(X); nb = [[] for _ in range(N)]; k = 1
    while k < N:
        i = np.nonzero(X[k:, 0]-X[:-k, 0] <= eps)[0]
        if not len(i): break
        i = i[((X[i+k]-X[i])**2).sum(1) <= eps*eps]
        for a in i: nb[a].append(int(a)+k); nb[a+k].append(int(a))
        k += 1
    core = [len(x)+1 >= minpts for x in nb]; lab = [-1]*N; c = 0
    for a in range(N):
        if not core[a] or lab[a] >= 0: continue
        lab[a] = c; st = [a]
        while st:
            p = st.pop()
            if not core[p]: continue
            for q in nb[p]:
                if lab[q] < 0: lab[q] = c; st.append(q)
        c += 1
    out = [[] for _ in range(c)]
    for a, l in enumerate(lab):
        if l >= 0: out[l].append(a)
    return out

def events(ss):
    """sets that share a meteor count as one event"""
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for s in ss:
        for b in s[1:]: par[f(b)] = f(s[0])
    return len({f(x) for x in list(par)})

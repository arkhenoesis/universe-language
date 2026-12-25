"""Exact search: is there ANY rule on n kinds and whole sizes with worst grouping failure <= d, for all triples of total <= M?
Star distance. Conditions: 0 neutral, equal kinds add, |x+y| <= |x|+|y|, and either
 opp: every value of size <= M/(K+1) (M/2 without K) has an opposite on the right and on the left inside the table (size of both together <= M), or
 K:   adding y moves x by at most K|y|, on both sides."""
import sys, time
from fractions import Fraction as F
from itertools import product
from pysat.solvers import Cadical153
def dist(a, b): return abs(a[1]-b[1]) if a[0] == b[0] or 0 in (a[1], b[1]) else a[1]+b[1]
def solve(n, M, d, K=None, opp=False, comm=False, strict=False):
    Z = (0, 0); vals = [Z]+[(k, s) for k in range(n) for s in range(1, M+1)]; var = {}; S = Cadical153(); cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    def plus(x, y):
        """dict result -> literal (None = certain)"""
        if x == Z: return {y: None}
        if y == Z: return {x: None}
        if x[0] == y[0]: return {(x[0], x[1]+y[1]): None}
        if comm and y < x: x, y = y, x
        if (x, y) not in var:
            dom = [z for z in vals if z[1] <= x[1]+y[1] and (K is None or (dist(z, x) <= K*y[1] and dist(z, y) <= K*x[1]))]
            var[x, y] = {z: new() for z in dom}; S.add_clause(list(var[x, y].values()))
            v = list(var[x, y].values())
            for i in range(len(v)):
                for j in range(i): S.add_clause([-v[i], -v[j]])
        return var[x, y]
    nz = vals[1:]
    for x, y, z in product(nz, repeat=3):
        t = x[1]+y[1]+z[1]
        if t > M: continue
        side = []
        for first, second in ((plus(x, y), lambda p: plus(p, z)), (plus(y, z), lambda p: plus(x, p))):
            U = {}
            for p, a in first.items():
                for u, b in second(p).items():
                    if u not in U: U[u] = new()
                    S.add_clause([-c for c in (a, b) if c]+[U[u]])
            side.append(U)
        for u, a in side[0].items():
            for v, b in side[1].items():
                if dist(u, v) > d*t or (strict and dist(u, v) == d*t): S.add_clause([-a, -b])
    if opp:
        for x in nz:
            if x[1]*((K or 1)+1) <= M:                     # with K an opposite is at most K times as large, so it lies inside the table
                for left in (0, 1):
                    S.add_clause([c for y in nz if y[0] != x[0] and y[1]+x[1] <= M for c in [plus(*((y, x) if left else (x, y))).get(Z)] if c])
    ok = S.solve(); rule = None
    if ok: m = set(l for l in S.get_model() if l > 0); rule = {k: next(z for z, l in v.items() if l in m) for k, v in var.items()}
    S.delete(); return rule
def least(n, M, **kw):
    c = sorted({F(a, t) for t in range(3, M+1) for a in range(2*t+1)}); lo, hi = 0, len(c)-1
    while lo < hi:
        m = (lo+hi)//2
        if solve(n, M, c[m], **kw): hi = m
        else: lo = m+1
    return c[lo], solve(n, M, c[lo], **kw)
if __name__ == '__main__':
    plec = lambda x, y: (0, 0) if x[1] == y[1] else ((x[0], x[1]-y[1]) if x[1] > y[1] else (y[0], y[1]-x[1]))
    for name, kw in (('K=1', dict(K=1)), ('K=2', dict(K=2)), ('K=3', dict(K=3)), ('opposites only', dict(opp=True))):
        for n in (2, 3, 4):
            for M in range(3, 9 if n < 4 else 7):
                t = time.time(); d, r = least(n, M, **kw); same = all(z == plec(*k) for k, z in r.items())
                print(f'{name:15s} n={n} M={M} least worst defect {d} = {float(d):.3f}  pleccative rule found: {same}  ({time.time()-t:.1f}s)', flush=True)
                if time.time()-t > 25: break

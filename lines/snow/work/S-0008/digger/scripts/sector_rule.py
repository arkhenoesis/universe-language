"""Three sectors of the plane on the triangular lattice. Points are (x,y); directions v1=(1,0), v2=(0,1), v3=(-1,-1).
Kind a: r*v1+k*(v2-v1), 0<=k<r ; b and c by turning. Kind = sector, size = r. The place k is forgotten. Sum = all (kind,size) hit by adding points."""
from itertools import product
v = [(1, 0), (0, 1), (-1, -1)]
def pts(c):
    i, r = c
    if r == 0: return [(0, 0)]
    p, q = v[i], v[(i+1) % 3]; return [((r-k)*p[0]+k*q[0], (r-k)*p[1]+k*q[1]) for k in range(r)]
R = 24; cls = {}
for i in range(3):
    for r in range(0, R+1):
        for p in pts((i, r)): cls[p] = (3, 0) if r == 0 else (i, r)
from functools import lru_cache
@lru_cache(None)
def add(x, y): return frozenset(cls[(p[0]+q[0], p[1]+q[1])] for p in pts(x) for q in pts(y))
ok = all(add((i, r), (i, s)) == {(i, r+s)} for i in range(3) for r in range(1, 9) for s in range(1, 9)); print('equal kinds add to one value:', ok)
can = {(r, s) for i in range(3) for r in range(1, 9) for s in range(1, 17) if (3, 0) in add((i, r), ((i+1) % 3, s))}
print('ratios s/r at which a_r and b_s can cancel: from %.3f to %.3f' % (min(s/r for r, s in can), max(s/r for r, s in can)))
N = 6; V = [(i, r) for i in range(3) for r in range(1, N+1)]; tot = bad = dis = 0; ex = None
for x, y, z in product(V, repeat=3):
    L = set().union(*(add(u, z) for u in add(x, y))); Q = set().union(*(add(x, u) for u in add(y, z))); tot += 1
    if L != Q: bad += 1; ex = ex or (x, y, z, sorted(L ^ Q)[:4])
    if not L & Q: dis += 1
print('triples', tot, '| the two groupings differ', bad, '| have nothing in common', dis, '| first', ex)

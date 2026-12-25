"""Two small extensions: (1) known total, states that need not be neutral; (2) a detector max(0, w_i - h S) with any level h."""
from fractions import Fraction as F
from itertools import product
def Q(v):
    S = sum(v); m = max(v)
    return (v.index(m), 2*m - S) if 2*m > S else None
def states(n, S):
    if n == 1: yield (S,); return
    for a in range(S+1):
        for r in states(n-1, S-a): yield (a,) + r
for n, S in ((2, 16), (3, 16), (4, 12)):
    ok = []
    for B in range(0, S+3, 2):
        t = {}
        for v in states(n, S):
            k = tuple(Q(tuple(a+(u if i == j else 0) for j, a in enumerate(v))) for i in range(n) for u in range(B+1))
            t.setdefault(k, []).append(v)
        if all(len(g) == 1 for g in t.values()): ok.append(B)
    print('known total, all states: n', n, 'S', S, 'identified for budgets', ok)
FINE = 1 - F(1, 4096)   # a coarse step (15/16) loses responses just above the level: a fault of a finite test, not of the claim
for n, S in ((2, 12), (3, 12), (4, 4)):
    for h in (F(1, 3), F(1, 2), F(2, 3), F(3, 4)):
        if h < F(1, n): continue
        crit = (n*h - 1)/(n - 1)
        for a in sorted({crit/2, crit, (crit + h)/2, (3*crit + h)/4}):
            res = {}
            for S1 in (S, 2*S):
                for v in states(n, S1):
                    if max(v) > h*S1: continue
                    r = tuple(max(F(0), v[i] + sum(f*v[j] for f, j in zip(g, [j for j in range(n) if j != i])) - h*S1)
                              for i in range(n) for g in product((F(0), a*FINE, a), repeat=n-1))
                    assert (not any(r)) == (max(v) <= (h-a)/(1-a)*S1)
                    res.setdefault(r, []).append(v)
            assert all(len(g) == 1 for r, g in res.items() if any(r))
            assert (len(res.get(tuple([F(0)]*n*3**(n-1)), [])) == 0) == (a > crit)
print('detector level h: blind iff max v <= (h-a)/(1-a) S; all states found iff a > (n h - 1)/(n - 1): ok')

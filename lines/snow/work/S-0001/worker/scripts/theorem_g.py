"""Theorem G for all states, neutral or not, 0 < alpha < 1/2: silent iff max v <= cS, every other state identified."""
from fractions import Fraction as F
def states(n, S):
    if n == 1: yield (S,); return
    for a in range(S+1):
        for r in states(n-1, S-a): yield (a,) + r
def Q(w):
    S = sum(w); m = max(w)
    return (w.index(m), 2*m - S) if 2*m > S else None
for n in (2, 3, 4):
    for a in (F(1, 20), F(1, 5), F(3, 10), F(2, 5)):
        res = {}
        for S in (6, 12):
            for v in states(n, S):
                t = []
                for i in range(n):
                    for k in range(n):
                        w = [x*(1-a) for x in v]; w[i] = v[i] + a*(S - v[i])
                        if k != i: e = a/4096*v[k]; w[k] += e; w[i] -= e
                        t.append(Q(w))
                assert (not any(t)) == (max(v) <= (1-2*a)/(2*(1-a))*S)
                if any(t): res.setdefault(tuple(t), []).append(v)
        assert all(len(g) == 1 for g in res.values())
print('Theorem G ok for all states, neutral or not')

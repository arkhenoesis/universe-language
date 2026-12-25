"""Exact worst defect of the half rule and of the pleccative rule, for any number of kinds.
In each cell (choice of every 'which is larger') both results are linear in the three sizes, so the largest defect sits at a corner
of a cell. All corners are found with exact fractions. Kinds: P0, P1, P2 pull one way, N pulls against them (n kinds: every triple looks like one of these)."""
from fractions import Fraction as F
from itertools import product, combinations
def L(*c): return tuple(map(F, c))
sub = lambda u, v, c=1: tuple(a-c*b for a, b in zip(u, v)); addv = lambda u, v: tuple(a+b for a, b in zip(u, v))
def half(x, y):
    """list of (conditions >= 0, result); value = (kind, linear form)"""
    (k, r), (l, s) = x, y
    if k == l: return [([], (k, addv(r, s)))]
    if k == 'N': x, y = y, x; (k, r), (l, s) = x, y
    if l == 'N':
        d = tuple(2*a-b for a, b in zip(r, s)); return [([d], (k, tuple(a/2 for a in d))), ([tuple(-a for a in d)], ('N', tuple(-a for a in d)))]
    d = sub(r, s); return [([d], (k, sub(r, s, F(1, 2)))), ([tuple(-a for a in d)], (l, sub(s, r, F(1, 2))))]
def plec(x, y):
    (k, r), (l, s) = x, y
    if k == l: return [([], (k, addv(r, s)))]
    d = sub(r, s); return [([d], (k, d)), ([tuple(-a for a in d)], (l, tuple(-a for a in d)))]
def corners(cons):
    """corners of {size >= 0, sum = 1, cons >= 0}"""
    cons = [c for c in set(cons) if any(c)]+[L(1,0,0), L(0,1,0), L(0,0,1)]; out = set()
    for u, v in combinations(cons, 2):
        p = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]); s = sum(p)
        if s:
            p = tuple(a/s for a in p)
            if all(sum(a*b for a, b in zip(c, p)) >= 0 for c in cons): out.add(p)
    return out
def worst(rule, kinds):
    best = (F(-1),)
    for K in product(kinds, repeat=3):
        X = [(k, L(*[int(i == j) for j in range(3)])) for i, k in enumerate(K)]
        left = [(c+d, u) for c, p in rule(X[0], X[1]) for d, u in rule(p, X[2])]; right = [(c+d, v) for c, p in rule(X[1], X[2]) for d, v in rule(X[0], p)]
        for (c, u), (d, v) in product(left, right):
            for p in corners(c+d):
                a, b = (sum(m*n for m, n in zip(w[1], p)) for w in (u, v)); assert a >= 0 and b >= 0
                best = max(best, (abs(a-b) if u[0] == v[0] else a+b, K, p), key=lambda t: t[0])
    return best
for name, rule in (('half rule', half), ('pleccative rule', plec)):
    for kinds in (['P0', 'N'], ['P0', 'P1', 'N'], ['P0', 'P1', 'P2', 'N']):
        w = worst(rule, kinds); print(name, 'kinds', kinds, 'exact worst defect', w[0], 'at', w[1], [str(a) for a in w[2]])

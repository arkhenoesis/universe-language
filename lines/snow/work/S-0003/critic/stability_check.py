"""Critic 1, S-0003 stability: exact worst defects by cutting the triangle of sizes into polygons (own method, exact fractions),
the swallow rule, smoothed swallow rules, a stack with sums that are sets. Run: timeout 60 python3 stability_check.py"""
from fractions import Fraction as F
from itertools import product
import random
random.seed(3)
TRI = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))]
ev = lambda c, p: sum(a*b for a, b in zip(c, p))
def cut(poly, c):
    """part of the polygon where the linear form c is >= 0"""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i+1) % len(poly)]; a, b = ev(c, p), ev(c, q)
        if a >= 0: out.append(p)
        if (a > 0 > b) or (a < 0 < b): t = a/(a-b); out.append(tuple(x+t*(y-x) for x, y in zip(p, q)))
    out = [p for i, p in enumerate(out) if p != out[i-1]]
    return out if len(out) > 2 else None                  # pieces without area are limits of others
lin = lambda u, v, a, b: tuple(a*x+b*y for x, y in zip(u, v))
def add(rule, x, y, poly):
    """[(polygon, value)], value = (kind, linear form)"""
    if x[0] == y[0]: return [(poly, (x[0], lin(x[1], y[1], 1, 1)))]
    res = []
    for cond, kind, a, b in rule(x[0], y[0]):              # condition form (a1 r + b1 s >= 0), result kind, a r + b s
        P = cut(poly, lin(x[1], y[1], *cond))
        if P: res.append((P, (kind, lin(x[1], y[1], a, b))))
    return res
def worst(rule, kinds):
    best = (F(0), None, None)
    for K in product(kinds, repeat=3):
        X = [(k, tuple(F(int(i == j)) for j in range(3))) for i, k in enumerate(K)]
        for P, p in add(rule, X[0], X[1], TRI):
            for Q, u in add(rule, p, X[2], P):
                for R, q in add(rule, X[1], X[2], Q):
                    for S, v in add(rule, X[0], q, R):
                        f = lin(u[1], v[1], 1, -1 if u[0] == v[0] else 1)
                        for pt in S: best = max(best, (abs(ev(f, pt)), K, tuple(map(str, pt))), key=lambda t: t[0])
    return best
h = F(1, 2)
def signs(a): return lambda k, l: [((a, -1), k, 1, -F(1)/a), ((-a, 1), l, -a, 1)]      # one unit of k balances a units of l
def pair(k, l, table):
    if (k, l) in table: return table[k, l]
    return [((c[1], c[0]), z, b, a) for c, z, a, b in table[l, k]]
def half(k, l):
    if l == 'N': return signs(F(2))(k, l)
    if k == 'N': return [((c[1], c[0]), z, b, a) for c, z, a, b in signs(F(2))(l, k)]
    return [((1, -1), k, 1, -h), ((-1, 1), l, -h, 1)]
plec = signs(F(1))
swallow = lambda k, l: [((1, 0), k, 1, 0)] if k > l else [((0, 1), l, 0, 1)]
for name, rule, ks in (("half rule", half, ['P1', 'P2', 'P3', 'N']), ("pleccative rule", plec, ['a', 'b', 'c', 'd']), ("swallow rule", swallow, [1, 2, 3])):
    w = worst(rule, ks); print("1.", name, "worst defect", w[0], "at", w[1:])
def top(M, lose, late):
    """ordinary signs +,- ; c wins as soon as M r >= R. lose: before the switch c takes M r away; late: after it c has r - R/M"""
    def rule(k, l):
        if 'c' not in (k, l): return signs(F(1))(k, l)
        t = [((1, -M), k, 1, -M if lose else 0), ((-1, M), 'c', -F(1)/M if late else 0, 1)]
        return t if l == 'c' else [((c[1], c[0]), z if z == 'c' else l, b, a) for c, z, a, b in top(M, lose, late)(l, k)]
    return rule
print("2. c on top of + and -, no (C), exact limit rule:", worst(lambda k, l: signs(F(1))(k, l) if 'c' not in (k, l) else ([((1, 0), 'c', 1, 0)] if k == 'c' else [((0, 1), 'c', 0, 1)]), ['+', '-', 'c'])[0])
for lose, late in product((0, 1), repeat=2):
    print("   smoothed, c wins from r = R/M, lose=%d late=%d:" % (lose, late), {M: str(worst(top(F(M), lose, late), ['+', '-', 'c'])[0]) for M in (1, 2, 4, 10, 100, 1000)})

# 3. average instead of worst, three kinds, random kinds and sizes
def ap(rule, x, y):
    if x is None or y is None: return y or x
    if x[0] == y[0]: return (x[0], x[1]+y[1])
    for c, z, a, b in rule(x[0], y[0]):
        if c[0]*x[1]+c[1]*y[1] >= 0: v = a*x[1]+b*y[1]; return (z, v) if v > 1e-12 else None
def dist(u, v):
    if u is None or v is None: return (u or v or (0, 0))[1]
    return abs(u[1]-v[1]) if u[0] == v[0] else u[1]+v[1]
fl = lambda rule: (lambda k, l: [(tuple(map(float, c)), z, float(a), float(b)) for c, z, a, b in rule(k, l)])
for name, rule, ks in (("half", half, ['P1', 'P2', 'N']), ("pleccative", plec, ['a', 'b', 'c'])):
    tab = {(k, l): fl(rule)(k, l) for k in ks for l in ks if k != l}; g = lambda k, l: tab[k, l]; s = 0; m = 60000
    for _ in range(m):
        e = [random.expovariate(1) for _ in "abc"]; t = sum(e); x, y, z = [(random.choice(ks), v/t) for v in e]
        s += dist(ap(g, ap(g, x, y), z), ap(g, x, ap(g, y, z)))
    print("3. average defect, three kinds:", name, round(s/m, 4))

# 4. sums that are sets: two stacked copies of the signed whole numbers = four kinds. A set = (finite part, "all of piece <= j")
def splus(x, y):                                          # x = (piece, whole number), 0 = (0, 0)
    if x[1] == 0: return ({y}, 0)
    if y[1] == 0: return ({x}, 0)
    if x[0] != y[0]: return ({max(x, y, key=lambda t: t[0])}, 0)
    return ({(x[0], x[1]+y[1])}, 0) if x[1]+y[1] else ({(0, 0)}, x[0]-1)
def norm(S):
    f, j = S; return (frozenset(v for v in f if v[0] > j or (v[1] == 0 and j == 0)), j)
def setplus(S, y, left):
    f, j = S; out, J = set(), 0
    fs = list(f)+([(0, 0)]+[(p, v) for p in range(1, j+1) for v in range(-60, 61) if v] if j else [])
    for v in fs:
        a, b = splus(v, y) if left else splus(y, v); out |= a; J = max(J, b)
    if j and 0 < y[0] <= j: J = max(J, j)                 # all of a piece, shifted, is all of it again
    if j and y[1] == 0: J = max(J, j)
    return norm((out, J))
vals = [(0, 0)]+[(p, v) for p in (1, 2, 3) for v in range(-3, 4) if v]
bad = sum(setplus(splus(x, y), z, True) != setplus(splus(y, z), x, False) for x in vals for y in vals for z in vals)
print("4. stack of three signed pieces (six kinds), grouping failures:", bad, "of", len(vals)**3)

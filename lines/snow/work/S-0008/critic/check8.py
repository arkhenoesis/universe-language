"""Critic 1, S-0008: small exact checks. Run: python3 check8.py (seconds)"""
from fractions import Fraction as F
from itertools import product
# 1. a table of chances with THREE kinds in which one pair cancels: AB = (1+A+B)/3, and C swallows A and B. Grouping checked exactly.
def norm(d): return {k: v for k, v in d.items() if v}
def ab(i, j, memo={}):
    if i == 0: return {('B', j) if j else 0: F(1)}
    if j == 0: return {('A', i): F(1)}
    if (i, j) not in memo:                                  # A^i B^j = A^(i-1)B^(j-1)(1+A+B)/3
        out = {}
        for a, b in ((0, 0), (1, 0), (0, 1)):
            for k, v in ab(i-1+a, j-1+b).items(): out[k] = out.get(k, 0)+v/3
        memo[i, j] = norm(out)
    return memo[i, j]
def mul(x, y):
    if x == 0: return {y: F(1)}
    if y == 0: return {x: F(1)}
    if x[0] == y[0]: return {(x[0], x[1]+y[1]): F(1)}
    if 'C' in (x[0], y[0]): return {x if x[0] == 'C' else y: F(1)}
    return ab(x[1], y[1]) if x[0] == 'A' else ab(y[1], x[1])
def ext(d, y, left):
    out = {}
    for k, v in d.items():
        for m, w in (mul(k, y) if left else mul(y, k)).items(): out[m] = out.get(m, 0)+v*w
    return norm(out)
V = [0]+[(k, n) for k in 'ABC' for n in range(1, 5)]
bad = sum(ext(mul(x, y), z, True) != ext(mul(y, z), x, False) for x, y, z in product(V, V, V))
low = min(v for x in V for y in V for v in mul(x, y).values()); one = all(sum(mul(x, y).values()) == 1 for x in V for y in V)
print("1. AB=(1+A+B)/3, C swallows: triples", len(V)**3, "grouping fails", bad, "| least weight", low, "| rows add to 1:", one, "| 0 in A1+B1:", mul(('A', 1), ('B', 1))[0])
# 2. three simple poles x<m<y: the three weights of 0 obey (y-x) g_xy = (m-x) g_xm + (y-m) g_my, and all >= 0 with the sign rules forces l_m = 0
import random; random.seed(8); e = 0
for _ in range(1000):
    x, m, y = sorted(random.sample(range(-50, 50), 3)); lx, lm, ly = (F(random.randint(-60, 60), 7) for _ in 'abc'); g = lambda a, b, la, lb: (lb-la)/(b-a)-1
    e += (y-x)*g(x, y, lx, ly) != (m-x)*g(x, m, lx, lm)+(y-m)*g(m, y, lm, ly)
print("2. identity of the three weights of 0: wrong in", e, "of 1000")

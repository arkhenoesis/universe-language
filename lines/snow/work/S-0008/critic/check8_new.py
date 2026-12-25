"""Critic 1, S-0008, checks for critique_new.md. Exact fractions. Run: python3 check8_new.py (seconds)"""
from fractions import Fraction as F
from itertools import product
from math import gcd
# 1. two kinds, AB = 9/10 AA + 1/20 BB + 1/20: every pair can cancel, yet BOTH kinds carry a plus charge (9 and 8)
wa, wb, w0 = F(9, 10), F(1, 20), F(1, 20); S = 10; red = {(0, 0): {0: F(1)}}
for n in range(1, 2*S+1):
    red[n, 0] = {('A', n): F(1)}; red[0, n] = {('B', n): F(1)}
    # x_i = A^i B^(n-i): x_i = wa x_(i+1) + wb x_(i-1) + w0 A^(i-1)B^(n-i-1); unknown i = 1..n-1, solved by elimination
    c = {}; rhs = {}
    def comb(*t):
        o = {}
        for f, d in t:
            for k, v in d.items(): o[k] = o.get(k, 0)+f*v
        return {k: v for k, v in o.items() if v}
    pc, pr = F(0), red[0, n]                               # x_(i-1) = pc x_i + pr
    for i in range(1, n):
        q = 1-wb*pc; pc, pr = wa/q, comb((wb/q, pr), (w0/q, red[i-1, n-i-1])); c[i], rhs[i] = pc, pr
    nxt = red[n, 0]
    for i in range(n-1, 0, -1): red[i, n-i] = comb((c[i], nxt), (F(1), rhs[i])); nxt = red[i, n-i]
def mul(x, y):
    a = (x[1] if x and x[0] == 'A' else 0)+(y[1] if y and y[0] == 'A' else 0); b = (x[1] if x and x[0] == 'B' else 0)+(y[1] if y and y[0] == 'B' else 0); return red[a, b]
def ext(d, y): return comb(*[(v, mul(k, y)) for k, v in d.items()])
V = [0]+[(k, n) for k in 'AB' for n in range(1, 7)]; h = lambda z: 0 if z == 0 else {'A': 9, 'B': 8}[z[0]]*z[1]
bad = sum(ext(mul(x, y), z) != ext(mul(y, z), x) for x, y, z in product(V, V, V))
D = [mul(x, y) for x in V for y in V]
print("1. AB = 9/10 AA + 1/20 BB + 1/20: grouping fails", bad, "of", len(V)**3, "| least weight > 0:", min(min(d.values()) for d in D) > 0, "| rows add to 1:", all(sum(d.values()) == 1 for d in D),
      "| charge 9, 8 kept on average:", all(sum(v*h(z) for z, v in mul(x, y).items()) == h(x)+h(y) for x in V for y in V), "| 0 in A^n B^n, n = 1..6:", all(mul(('A', n), ('B', n)).get(0, 0) > 0 for n in range(1, 7)))
# 2. points of a grid, kind = direction, size = greatest common divisor: whole sizes, endlessly many kinds, one answer each
kind = lambda p: (p[0]//gcd(*p), p[1]//gcd(*p)); G = [(a, b) for a in range(-4, 5) for b in range(-4, 5) if (a, b) != (0, 0)]
ok = all(kind((p[0]+q[0], p[1]+q[1])) == kind(p) and gcd(p[0]+q[0], p[1]+q[1]) == gcd(*p)+gcd(*q) for p in G for q in G if kind(p) == kind(q))
print("2. grid points: equal kinds add their whole sizes:", ok, "| kinds seen:", len({kind(p) for p in G}), "| one answer each, so openness 0")
# 3. N4: A n + B1 holds 0 and A(n-1). Total M = n+1 gives (M-2)/M, the tables say (M-1)/M
print("3. N4 against the tables:", [(M, str(F(M-2, M)), str(F(M-1, M))) for M in range(3, 9)])

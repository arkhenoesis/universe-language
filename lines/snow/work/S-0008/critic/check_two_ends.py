"""Critic 1, S-0008: worlds with three kinds, free grouping and order, opposites, large things keep their kind, and openness as small as we like.
Only 'equal kinds add' is missing. Exact. Run: python3 check_two_ends.py
Levels: a higher level wins. Inside level n the values are the members other than 0 of a finite commutative group; x + (its opposite) = 0 and everything in lower levels."""
from fractions import Fraction as F
from itertools import product
def world(levels):
    """levels: list of (values, add) ; value = (kind, size); add(x,y) = value or None when they cancel"""
    lev = {v: i for i, (vals, _) in enumerate(levels) for v in vals}; low = [frozenset([0]+[v for v in lev if lev[v] < i]) for i in range(len(levels))]
    def plus(x, y):
        if x == 0: return frozenset([y])
        if y == 0 or lev[x] > lev[y]: return frozenset([x])
        if lev[x] < lev[y]: return frozenset([y])
        s = levels[lev[x]][1](x, y); return low[lev[x]] if s is None else frozenset([s])
    return [0]+list(lev), plus, lev
def report(name, levels):
    V, plus, lev = world(levels); T = {(x, y): plus(x, y) for x in V for y in V}
    big = lambda S, z: frozenset().union(*(T[u, z] for u in S)); size = lambda x: 0 if x == 0 else x[1]
    d = lambda x, y: abs(size(x)-size(y)) if x and y and x[0] == y[0] else size(x)+size(y)
    bad = sum(big(T[x, y], z) != big(T[y, z], x) for x, y, z in product(V, V, V)); order = sum(T[x, y] != T[y, x] for x in V for y in V); opp = all(any(0 in T[x, y] for y in V) for x in V)
    w = max(F(max(d(u, v) for u in T[x, y] for v in T[x, y]), size(x)+size(y)) for x in V for y in V if x or y)
    K = all(all(u and u[0] == x[0] for u in T[x, y]) for x in V if x for y in V if y == 0 or lev[y] < lev[x])
    print("%-58s values %3d | grouping fails %d, order %d of all | opposites %s | higher level keeps its kind %s | openness %s = %.3f" % (name, len(V), bad, order, opp, K, w, w))
def four(r):                                               # three kinds, one size: group of four, each its own opposite
    k = 'ABC'; return [(c, r) for c in k], (lambda x, y: None if x == y else (({'A', 'B', 'C'}-{x[0], y[0]}).pop(), r))
for q in (2, 10, 100): report("sizes 1, %d, %d, ... only, layers of four" % (q, q*q), [four(q**i) for i in range(4)])
def block(a, b):                                           # ALL whole sizes a..b-1 in three kinds: a clock with 3(b-a)+1 hours; opposite of size s has size a+b-1-s
    n = 3*(b-a)+1; half = [(k, s) for s in range(a, (a+b)//2) for k in 'ABC']; num = {}
    for i, (k, s) in enumerate(half): num[(k, s)] = i+1; num[(k, a+b-1-s)] = n-i-1
    back = {v: k for k, v in num.items()}; assert len(num) == n-1 == len(back)
    return list(num), (lambda x, y: back.get((num[x]+num[y]) % n))
report("all sizes 1 to 26, blocks 1-2, 3-8, 9-26", [block(1, 3), block(3, 9), block(9, 27)])
report("all sizes 1 to 24, blocks 1-4, 5-24", [block(1, 5), block(5, 25)])
report("all sizes 1 to 44, blocks 1-4, 5-44", [block(1, 5), block(5, 45)])

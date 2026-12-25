"""Exact finite tests of free grouping for sums that are sets. Whole sizes; values 0 = (None,0) and (kind,size). Commutative rules.
A rule is a function add(x,y) -> set. All triples with total size up to N are tested; sums never exceed the total, so nothing is cut off.
Rules: M  = 'any size up to the total, same parity, the two kinds involved';   M' = without parity;
       other rules are named in the output."""
from itertools import product
O = (None, 0)
def lift(add):
    def f(x, y):
        if x == O: return {y}
        if y == O: return {x}
        if x[0] == y[0]: return {(x[0], x[1]+y[1])}
        return add(x, y)
    return f
def M(x, y): n = x[1]+y[1]; return {(k, t) for k in (x[0], y[0]) for t in range(n, 0, -2)} | ({O} if n % 2 == 0 else set())
def M1(x, y): n = x[1]+y[1]; return {(k, t) for k in (x[0], y[0]) for t in range(1, n+1)} | {O}
def M3(x, y): n = x[1]+y[1]; return {(k, t) for k in range(K) for t in range(n, 0, -2)} | ({O} if n % 2 == 0 else set())
def far(x, y):                       # only between the difference and the total, all kinds
    n = x[1]+y[1]; d = abs(x[1]-y[1]); return {(k, t) for k in range(K) for t in range(max(d, 1), n+1)} | ({O} if d == 0 else set())
def test(name, add, N):
    f = lift(add); V = [(k, r) for k in range(K) for r in range(1, N+1)]; bad = weak = tot = 0; ex = None
    for x, y, z in product(V, repeat=3):
        if x[1]+y[1]+z[1] > N: continue
        L = set().union(*(f(u, z) for u in f(x, y))); R = set().union(*(f(x, u) for u in f(y, z))); tot += 1
        if L != R:
            bad += 1; ex = ex or (x, y, z, sorted(L ^ R, key=str)[:3])
            if not L & R: weak += 1
    print('  %-38s triples %6d  sets differ %6d  sets even disjoint %5d  first: %s' % (name, tot, bad, weak, ex))
for K in (3, 4):
    print('kinds', K); N = 9
    test('M: two kinds, same parity', M, N); test("M': two kinds, any size to the total", M1, N); test('all kinds, same parity', M3, N); test('all kinds, difference to total', far, N)
    test('pleccative, one answer', lambda x, y: {O} if x[1] == y[1] else {(max(x, y, key=lambda v: v[1])[0], abs(x[1]-y[1]))}, N)

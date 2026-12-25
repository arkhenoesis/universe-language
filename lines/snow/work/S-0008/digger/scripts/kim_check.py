"""Kim's three signs (arXiv:2602.21207, def. of hyperaddition), whole sizes: 1. the sign table alone, 2. signs with sizes."""
from itertools import product
A = frozenset('0+-L')
def s(x, y):
    if x == '0': return {y}
    if y == '0': return {x}
    if x == y: return set(A) if x == 'L' else {x}
    return {'L'} if 'L' in (x, y) else {'+', '-', '0'}
def h(x, y):
    (p, a), (q, b) = x, y
    if a == 0: return {y}
    if b == 0: return {x}
    if p == q == 'L': return {('L', a+b)} | ({('0', 0)} if a == b else {('+', abs(a-b)), ('-', abs(a-b))})
    if p == q: return {(p, a+b)}
    if 'L' in (p, q): return {('L', a+b)}
    return {('0', 0)} if a == b else {(p if a > b else q, abs(a-b))}
def test(f, V):
    d = n = t = 0; types = set()
    for x, y, z in product(V, repeat=3):
        L = set().union(*(f(u, z) for u in f(x, y))); R = set().union(*(f(x, u) for u in f(y, z))); t += 1; d += L != R; n += not L & R
        if L != R and len(x) == 2: types.add(''.join(sorted(x[0]+y[0]+z[0])))
    print('triples', t, 'groupings differ', d, 'nothing in common', n, sorted(types))
test(s, sorted(A)); test(h, [('0', 0)]+[(p, a) for p in '+-L' for a in range(1, 7)])

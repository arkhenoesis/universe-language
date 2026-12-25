"""Own check of the critic's world: three kinds, free grouping, everything cancels, equal kinds add.
A size is a pair (a,b), a>=1, b>=0, written as the one real number a + b*sqrt(2). Kind k = sector between u_k and u_k+1."""
from itertools import product
U = [(1, 0), (0, 1), (-1, -1)]
def val(k, a, b): u, w = U[k], U[(k + 1) % 3]; return (a*u[0] + b*w[0], a*u[1] + b*w[1])
def name(p):
    hits = []
    for k in range(3):
        u, w = U[k], U[(k + 1) % 3]; det = u[0]*w[1] - u[1]*w[0]      # always 1
        a = (p[0]*w[1] - p[1]*w[0]) // det; b = (u[0]*p[1] - u[1]*p[0]) // det
        if a >= 1 and b >= 0: hits.append((k, a, b))
    assert len(hits) == (0 if p == (0, 0) else 1), (p, hits)
    return hits[0] if hits else None
R = range(-12, 13)
for p in product(R, R):                       # every value has exactly one name, and the name gives it back
    n = name(p); assert (n is None and p == (0, 0)) or val(*n) == p
for k in range(3):                            # equal kinds add their sizes
    for a, b, c, d in product(range(1, 5), range(4), range(1, 5), range(4)):
        x, y = val(k, a, b), val(k, c, d); assert name((x[0]+y[0], x[1]+y[1])) == (k, a+c, b+d)
print("three kinds, 625 values, one name each, equal kinds add; grouping is free because this is addition in a plane grid")
print("opposite of kind 0, size 1:", name((-1, 0)), "  = kind 1, size 1 + 1*sqrt(2)")

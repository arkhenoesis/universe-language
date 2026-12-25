"""Critic 1, S-0004: counter-worlds for the draft. Exact whole-number arithmetic, fixed seed.
Run: timeout 60 python3 worlds4.py"""
import itertools, random
from math import gcd
random.seed(4)
def trim(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p
def mul(a, b, f=None, m=0):
    """product of polynomials (low power first), modulo f (leading 1) and modulo m"""
    r = [0]*(len(a)+len(b)-1) if a and b else []
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    if f:
        d = len(f)-1
        for i in range(len(r)-1, d-1, -1):
            c = r[i]
            for j in range(d+1): r[i-d+j] -= c*f[j]
        r = r[:d]
    return trim([x % m for x in r] if m else r)
def add(a, b):
    n = max(len(a), len(b)); return trim([(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)])
def powers(f, n, m=0):
    out, w = [[1]], [1]
    for _ in range(n-1): w = mul(w, [0, 1], f, m); out.append(w)
    return out, mul(w, [0, 1], f, m)
def order(f):
    w, k = mul([1], [0, 1], f), 1
    while w != [1]: w = mul(w, [0, 1], f); k += 1
    return k

# 1. Part A without "no product is 0": whole-number combinations of three signs, nothing else demanded
f = [-1, 0, 0, 1]
s = [1, 1, 1]
print("1. x^3=1: s =", s, "is not 0, but (w-1)s =", mul([-1, 1], s, f), "; three signs, neither pairs nor all three cancel")

# 2. Part C in a world that wraps round: four values, three signs in a circle
f = [1, 1, 1]; vals = [trim(v) for v in itertools.product(range(2), repeat=2)]
zero = [(a, b) for a in vals for b in vals if a and b and not mul(a, b, f, 2)]
p, back = powers(f, 3, 2)
print("2. four values: signs", p, "w^3 =", back, "products equal to 0:", len(zero), "; 1+1 = 0, so no grid")

# 3. fewer numbers than phi(n) if a product may be 0
def cyc(n):
    p = [-1]+[0]*(n-1)+[1]
    for d in range(1, n):
        if n % d == 0:
            q, g = p[:], cyc(d); out = [0]*(len(p)-len(g)+1)
            for i in range(len(out)-1, -1, -1):
                out[i] = q[i+len(g)-1]
                for j, c in enumerate(g): q[i+j] -= out[i]*c
            p = out
    return p
phi = lambda n: sum(gcd(k, n) == 1 for k in range(1, n+1))
def least(n):
    """least number of whole numbers for a circle of exactly n, zero products allowed (crystal restriction)"""
    t, k, q = 0, n, 2
    while k > 1:
        e = 1
        while k % q == 0: k //= q; e *= q
        if e > 1 and not (e == 2 and n > 2): t += phi(e)
        q += 1
    return max(t, 1)
g = mul(cyc(3), cyc(5)); print("3. Z[x]/(Phi_3 Phi_5): numbers", len(g)-1, "order of w", order(g), "phi(15) =", phi(15))
print("   n where fewer than phi(n) are enough, up to 60:", [(n, least(n), phi(n)) for n in range(2, 61) if least(n) < phi(n)])
print("   n that two numbers can carry:", [n for n in range(1, 400) if least(n) <= 2])

# 4. three-sector world: is the kind of a product fixed by the kinds?
def name(x):                       # x = a + b w ; u0 = 1, u1 = w, u2 = -1-w ; returns (sector, size)
    u = [(1, 0), (0, 1), (-1, -1)]; o = []
    for k in range(3):
        (p, q), (r, t) = u[k], u[(k+1) % 3]
        a, b = x[0]*t - x[1]*r, p*x[1] - q*x[0]
        if a >= 1 and b >= 0: o.append((k, (a, b)))
    assert len(o) == 1; return o[0]
def em(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
tab = {}
P = [x for x in itertools.product(range(-6, 7), repeat=2) if x != (0, 0)]
for x in P:
    for y in P: tab.setdefault((name(x)[0], name(y)[0]), set()).add(name(em(x, y))[0])
print("4. kinds (sectors) met by a product of two sectors:", {k: sorted(v) for k, v in sorted(tab.items())})
units = [x for x in P if any(em(x, y) == (1, 0) for y in P)]
print("   values with a one-over in the same grid:", len(units), units, "-> six, not three")
w6 = (1, 1); v = (1, 0); c = []                 # 1 + w = -(w^2)
for _ in range(6): c.append(v); v = em(v, w6)
print("   powers of 1+w:", c, "back to 1:", v == (1, 0), "-> n = 3 and n = 6 are the same grid")

# 5. escape without P2: real polynomials (whole coefficients here), size = |leading coefficient|
size = lambda p: abs(p[-1]) if p else 0
bad = big = 0
for _ in range(20000):
    a, b = [trim([random.randint(-5, 5) for _ in range(random.randint(1, 4))]) for _ in "ab"]
    r = random.randint(1, 9)
    bad += size(mul(a, b)) != size(a)*size(b)
    bad += size(add(a, [r*x for x in a])) != size(a)*(1+r)
    big += size(add(a, b)) > size(a)+size(b)
print("5. polynomials: failures of P1 and of 'equal kinds add':", bad, "; sums larger than P2 allows:", big, "of 20000")
print("   example: size(t+5) = 1, size(-t) = 1, size of the sum =", size(add([5, 1], [0, -1])))

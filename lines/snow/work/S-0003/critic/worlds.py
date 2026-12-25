"""Critic 1, S-0003: worlds with 3 or more kinds, and checks of the escape table.
Exact whole-number arithmetic, fixed seed, a few seconds. Run: timeout 60 python3 worlds.py"""
import itertools, random
random.seed(3)
R = 12

# --- A. n kinds, one-number sizes S = {a + b*sqrt(2): a >= 1, b >= 0}, group Z^2 ---
# Size a + b*sqrt(2) is stored as (a, b); the two are the same thing because sqrt(2) is irrational.
def rays(n):
    """n directions going round once; neighbours have determinant 1 (n >= 3)."""
    r = [(1, 0), (0, 1), (-1, -1)]
    while len(r) < n:                       # put the sum between two neighbours
        i = random.randrange(len(r)); u, v = r[i], r[(i + 1) % len(r)]
        r.insert(i + 1, (u[0] + v[0], u[1] + v[1]))
    return r
def val(r, k, s):
    u, v = r[k], r[(k + 1) % len(r)]
    return (s[0]*u[0] + s[1]*v[0], s[0]*u[1] + s[1]*v[1])
def names(r, x):
    """all (kind, size) with that value: solve x = a u + b v, a >= 1, b >= 0"""
    out = []
    for k in range(len(r)):
        u, v = r[k], r[(k + 1) % len(r)]
        assert u[0]*v[1] - u[1]*v[0] == 1
        a, b = x[0]*v[1] - x[1]*v[0], u[0]*x[1] - u[1]*x[0]
        if a >= 1 and b >= 0: out.append((k, (a, b)))
    return out
for n in [3, 4, 5, 7, 17]:
    r = rays(n); cnt = 0
    for x in itertools.product(range(-R, R + 1), repeat=2):
        nm = names(r, x)
        assert len(nm) == (0 if x == (0, 0) else 1)       # (1): one name, 0 has none
        if nm: assert val(r, *nm[0]) == x; cnt += 1
    for _ in range(20000):                                 # (2)
        k = random.randrange(n)
        s, t = [(random.randint(1, 50), random.randint(0, 50)) for _ in "st"]
        p, q = val(r, k, s), val(r, k, t)
        assert names(r, (p[0]+q[0], p[1]+q[1])) == [(k, (s[0]+t[0], s[1]+t[1]))]
    print("A: kinds", n, "values checked", cnt, "one name each, (2) holds; (3),(4) hold in Z^2")

# --- B. sizes with a largest value: 1..p-1 in the plane over F_p: p+1 kinds ---
for p in [2, 3, 5, 7]:
    dirs = [(1, m) for m in range(p)] + [(0, 1)]
    seen = {}
    for k, d in enumerate(dirs):
        for s in range(1, p):
            x = (s*d[0] % p, s*d[1] % p); assert x not in seen; seen[x] = (k, s)
    assert len(seen) == p*p - 1
    print("B: p", p, "sizes 1 ..", p-1, "kinds", len(dirs), "names are unique and cover all")

# --- C. table rows ---
def plec(x, y):
    if x == 0: return y
    if y == 0: return x
    if x[0] == y[0]: return (x[0], x[1] + y[1])
    if x[1] == y[1]: return 0
    return (x[0], x[1]-y[1]) if x[1] > y[1] else (y[0], y[1]-x[1])
def swallow(x, y):
    if x == 0: return y
    if y == 0: return x
    if x[0] == y[0]: return (x[0], x[1] + y[1])
    return x if x[0] > y[0] else y
for name, op in [("difference rule", plec), ("swallow", swallow)]:
    for n in [1, 2, 3, 4]:
        V = [0] + [(k, r) for k in range(n) for r in range(1, 6)]
        bad = sum(op(op(x, y), z) != op(x, op(y, z)) for x in V for y in V for z in V)
        inv = all(any(op(x, y) == 0 for y in V) for x in V)
        print("C:", name, "kinds", n, "| grouping failures", bad, "| all cancel:", inv)

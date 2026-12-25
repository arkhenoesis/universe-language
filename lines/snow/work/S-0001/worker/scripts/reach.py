"""Which end results can pairwise 'keep only the rest' give?  Own code, written from the statement.
x+y: same sign adds, different signs subtract and the larger sign stays. State = (sign, size) or None."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from functools import lru_cache
import random
rng = random.Random(1)

def plus(x, y):
    if x is None: return y
    if y is None: return x
    (i, a), (j, b) = x, y
    if i == j: return (i, a + b)
    if a == b: return None
    return (i, a - b) if a > b else (j, b - a)

def Q(v):
    S = sum(v); m = max(v)
    return (v.index(m), 2*m - S) if 2*m > S else None

def allowed(v, x):
    """Claimed exact set for divisible items: phi_i(x) >= 2v_i - S for all i, and size <= v_sign."""
    S = sum(v)
    for i, a in enumerate(v):
        phi = 0 if x is None else (x[1] if x[0] == i else -x[1])
        if phi < 2*a - S: return False
    return x is None or x[1] <= v[x[0]]

out = {}
# A. unit items: every tree, every fold; claim: allowed set cut to size = S mod 2
@lru_cache(None)
def trees(v):
    if sum(v) == 1: return frozenset([(v.index(1), 1)])
    r = set()
    for w in product(*[range(a+1) for a in v]):
        s = sum(w)
        if 0 < s <= sum(v) - s:
            for x in trees(w):
                for y in trees(tuple(a-b for a, b in zip(v, w))): r.add(plus(x, y))
    return frozenset(r)
@lru_cache(None)
def folds(v):
    if sum(v) == 0: return frozenset([None])
    r = set()
    for i, a in enumerate(v):
        if a:
            for x in folds(v[:i] + (a-1,) + v[i+1:]): r.add(plus(x, (i, 1)))
    return frozenset(r)
cases = 0
for n, top, cap in [(2,5,10),(3,4,10),(4,3,9),(5,2,8)]:
    for v in product(range(top+1), repeat=n):
        S = sum(v)
        if not 0 < S <= cap: continue
        claim = {(i, r) for i in range(n) for r in range(1, S+1) if (r-S) % 2 == 0 and allowed(v, (i, r))}
        if S % 2 == 0 and allowed(v, None): claim.add(None)
        assert claim == trees(v) == folds(v), (v, claim, trees(v), folds(v))
        q = Q(v)                              # Q is the smallest end result (up to parity)
        low = min(0 if x is None else x[1] for x in claim)
        assert low == (q[1] if q else S % 2)
        cases += 1
out['unit items: trees = folds = claimed set, count vectors'] = cases

# B. items of arbitrary size: never outside the allowed set
def tree_set(items):
    m = len(items); R = {1 << k: {items[k]} for k in range(m)}
    for mask in range(1, 1 << m):
        if mask in R: continue
        r = set(); s = (mask-1) & mask
        while s:
            if s >= mask ^ s:
                for x in R[s]:
                    for y in R[mask ^ s]: r.add(plus(x, y))
            s = (s-1) & mask
        R[mask] = r
    return R[(1 << m) - 1]
gaps = 0
for _ in range(1500):
    n = rng.choice((3, 4, 5)); m = rng.randrange(2, 7)
    it = [(rng.randrange(n), rng.randrange(1, 9)) for _ in range(m)]
    v = tuple(sum(a for i, a in it if i == j) for j in range(n))
    T = tree_set(it)
    assert all(allowed(v, x) for x in T)
    claim = {(i, r) for i in range(n) for r in range(1, sum(v)+1) if (r-sum(v)) % 2 == 0 and allowed(v, (i, r))}
    if sum(v) % 2 == 0 and allowed(v, None): claim.add(None)
    gaps += T != claim
out['random unsplit item lists: inside the set'] = 1500
out['  of these, lists with gaps (not every point reached)'] = gaps

# C. three signs and PARTITION: a_1..a_m of sign 0, one K of sign 1, one K of sign 2, K > sum a
yes = no = 0
for _ in range(400):
    a = [rng.randrange(1, 12) for _ in range(rng.randrange(2, 6))]
    K = sum(a) + 1
    zero = None in tree_set([(0, x) for x in a] + [(1, K), (2, K)])
    part = any(2*sum(c) == sum(a) for r in range(len(a)+1) for c in combinations(a, r))
    assert zero == part
    yes += zero; no += not zero
out['PARTITION reduction agrees (yes, no)'] = (yes, no)

# D. fold of m items = m times the inductive mean on the star tree (own geodesic code)
def geo(x, y, t):
    if x is None: x = (y[0], F(0))
    (i, a), (j, b) = x, y
    if i == j: return (i, a + t*(b-a))
    p = a - t*(a+b)
    return (i, p) if p > 0 else ((j, -p) if p < 0 else None)
for _ in range(2000):
    n = rng.randrange(2, 6)
    it = [(rng.randrange(n), F(rng.randrange(1, 20), rng.randrange(1, 7))) for _ in range(rng.randrange(1, 12))]
    s = mu = None
    for k, x in enumerate(it):
        s = plus(s, x); mu = x if k == 0 else geo(mu, x, F(1, k+1))
        want = None if s is None else (s[0], s[1]/(k+1))
        assert (mu if mu and mu[1] else None) == want
out['fold = count * inductive mean, random lists'] = 2000

# E. a fixed order repeated N times: 0 <= phi_k - N*D <= 2S, neutral: size <= 2S
worst = F(0)
for _ in range(3000):
    n = rng.randrange(3, 6)
    it = [(rng.randrange(n), rng.randrange(1, 9)) for _ in range(rng.randrange(2, 9))]
    v = tuple(sum(a for i, a in it if i == j) for j in range(n)); S = sum(v); q = Q(v); s = None
    for N in range(1, 25):
        for x in it: s = plus(s, x)
        if q:
            assert s[0] == q[0] and 0 <= s[1] - N*q[1] <= 2*S; e = s[1] - N*q[1]
        else: e = 0 if s is None else s[1]; assert e <= 2*S
        worst = max(worst, F(e, S))
out['repeated order, 24 rounds: lists'] = 3000
out['  largest error seen / S'] = str(worst)

# F. counts of associativity failures (stage 1), own count
for n in range(2, 6):
    X = [None] + [(i, r) for i in range(n) for r in range(1, 5)]
    bad = sum(plus(plus(a, b), c) != plus(a, plus(b, c)) for a, b, c in product(X, repeat=3))
    out[f'stage 1: failures of grouping, n={n}'] = (len(X)**3, bad)
for k, w in out.items(): print(k, ':', w)

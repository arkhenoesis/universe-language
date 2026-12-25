"""Critic 1, scouting for S-0010. Exact counts and one small noisy model. Fixed seed. Run: OPENBLAS_NUM_THREADS=2 timeout 100 python3 scout_checks.py"""
import numpy as np
from itertools import combinations, product
# 1. any graph, kinds 0..k-1, link read as x_ij+g_i+g_j. Worlds told apart in all, and by trios alone (brute force)
def both(n, E, k):
    ch = {tuple((g[i]+g[j]) % k for i, j in E) for g in product(range(k), repeat=n)}; ix = {e: a for a, e in enumerate(E)}
    T = [t for t in combinations(range(n), 3) if all(p in ix for p in combinations(t, 2))]
    c3 = [c for c in product(range(k), repeat=3) if (c[0]-c[1]) % k == 0 and (c[1]-c[2]) % k == 0 and 2*c[0] % k == 0]  # safe trio sums
    seen = {tuple(sum(x[ix[p]]*v for p, v in zip(combinations(t, 2), c)) % k for t in T for c in c3) for x in product(range(k), repeat=len(E))}
    return k**len(E)//len(ch), len(seen)
G = {"all 4 places linked": (4, list(combinations(range(4), 2))), "square, no diagonal": (4, [(0, 1), (1, 2), (2, 3), (0, 3)]), "square, one diagonal": (4, [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)]),
     "trio with a tail": (4, [(0, 1), (0, 2), (1, 2), (2, 3)]), "trio alone": (3, [(0, 1), (0, 2), (1, 2)]), "round of five": (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)])}
print("1. worlds told apart: in all / by trios alone")
for nm, (n, E) in G.items(): print("   %-22s" % nm, "  ".join("k=%d: %d/%d" % ((k,)+both(n, E, k)) for k in (2, 3, 4)))
# 2. quaternions: turns by a third of a circle, q_i = w^(i k). Average over k of q_i x conj(q_j) on the link (i,j)
def mul(a, b): return np.array([a[0]*b[0]-a[1:]@b[1:], *(a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:], b[1:]))])
w = lambda m: np.array([np.cos(2*np.pi*m/3), np.sin(2*np.pi*m/3), 0, 0]); con = lambda a: a*np.array([1, -1, -1, -1])
print("2. third roots in a quaternion world, trace of the averaged link (0 = record complete, 4 = untouched):", {(i, j): round(float(sum(mul(mul(w(i*k), e), con(w(j*k)))@e for k in range(3) for e in np.eye(4))/3), 6) + 0 for i, j in ((0, 1), (0, 2), (1, 2))})
# 3. k kinds, private unknowns on the whole circle, noise s per link. Multiply readings by q: the first q that gives a big singular value is the number of kinds
rng = np.random.default_rng(10)
def run(n, k, s):
    g = rng.uniform(0, 2*np.pi, n); N = rng.normal(0, s, (n, n)); X = 2*np.pi*rng.integers(0, k, (n, n))/k; th = np.triu(X+N, 1); th = th+th.T+g[:, None]+g[None]
    out = []
    for q in range(1, 9): M = np.exp(1j*q*th); np.fill_diagonal(M, 0); out.append(np.linalg.norm(M, 2)/(2*np.sqrt(n)))
    # edge of pure noise is 1. A first fixed cut 1.12 was too high for L = 1.5 (value expected there: (L+1/L)/2 = 1.083)
    hit = [q+1 for q, v in enumerate(out) if v > 1+1.5*n**(-2/3)]; return hit[0] if hit else 0
print("3. share of runs in which the number of kinds is found; L = exp(-k^2 s^2/2) sqrt(n), prediction: works for L above about 1")
for k in (2, 3, 5):
    for n in (50, 300):
        row = []
        for L in (.7, 1., 1.5, 2.5): s = np.sqrt(2*np.log(np.sqrt(n)/L))/k; row.append("L=%.1f: %.2f" % (L, np.mean([run(n, k, s) == k for _ in range(10)])))
        print("   k=%d n=%3d " % (k, n), "  ".join(row))

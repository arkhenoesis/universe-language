"""Critic 1, S-0006 second version: the lemma, the sign for a T that goes up and down, and islands that touch the rim.
Own solver, fixed seed. Run: timeout 60 python3 attack6_v2.py"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
rng = np.random.default_rng(62); pi = np.pi
def system(H, V):
    ny, nx = V.shape[0]+1, V.shape[1]; I = np.arange(nx*ny).reshape(ny, nx)
    i = np.r_[I[:, :-1].ravel(), I[:-1].ravel()]; j = np.r_[I[:, 1:].ravel(), I[1:].ravel()]; g = np.r_[H.ravel(), V.ravel()]
    W = sp.coo_matrix((np.r_[g, g], (np.r_[i, j], np.r_[j, i])), (nx*ny,)*2).tocsr()
    return I, sl.splu((sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()[1:, 1:])
def pot(lu, b): return np.r_[0, lu.solve(b[1:])]
def square(s):
    n = s.shape[0]; H = np.zeros((n+1, n)); V = np.zeros((n, n+1))
    H[:-1] += s/2; H[1:] += s/2; V[:, :-1] += s/2; V[:, 1:] += s/2; return system(H, V)
def rim(I): return np.r_[I[0, :-1], I[:-1, -1], I[-1, :0:-1], I[:0:-1, 0]]

# 1. sign of p_w; T waves up and down along AND across, contrast up to 1e4
for f in (1, 2, 4):
    worst = 9; n = 16*f; L = 4; nx = 2*L*n+1; u = np.linspace(-L, L, nx); w = (np.arange(n)+.5)/n; r = np.random.default_rng(5)
    for k in range(12):
        a, b, c, d = r.uniform(1, 9, 4); ph = r.uniform(0, 6, 4); amp = np.log(1e4)/4 if k % 2 else np.log(9)/4
        T = np.exp(amp*(np.sin(a*u[None]+ph[0])*np.cos(b*w[:, None]+ph[1])+np.sin(c*u[None]+d*w[:, None]+ph[2])))
        H = np.ones((n+1, nx-1)); H[[0, -1]] = .5; W = np.ones(nx); W[[0, -1]] = .5
        I, lu = system(H, T*W); e = np.zeros(I.size); ends = np.ones(n+1)/n; ends[[0, -1]] /= 2
        e[I[:, 0]] += ends/2; e[I[:, -1]] += ends/2; k4 = r.integers(nx//4, 3*nx//4); e[I[0, k4]] -= 1
        g = np.diff(pot(lu, e).reshape(n+1, nx), axis=0)*n
        mid = np.abs(u-u[k4]) < 1.5; worst = min(worst, (g[:, mid]*T[:, mid]).min())
    print("1. grid %3d: least T*p_w within 1.5 of contact 4, 12 waves: %.2e" % (n, worst))

# 2. lemma on square sheets: inner nodes where the neighbours are higher, lower, higher, lower
def saddles(v, I):
    P = v[I]; c = P[1:-1, 1:-1]; s = [np.sign(x-c) for x in (P[:-2, 1:-1], P[1:-1, 2:], P[2:, 1:-1], P[1:-1, :-2])]
    return int(((s[0] == s[2]) & (s[1] == s[3]) & (s[0] == -s[1])).sum())
def cells(v, I):
    P = v[I]; a, b, c, d = P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]
    return int(((np.minimum(a, c) > np.maximum(b, d)) | (np.maximum(a, c) < np.minimum(b, d))).sum())
cnt = {"three contacts": 0, "four, in and out not in turn": 0, "four, in and out in turn": 0}
for k in range(150):
    s = np.kron(1e3**rng.random((6, 6)), np.ones((4, 4))); I, lu = square(s); r = rim(I); c = r[np.sort(rng.choice(r.size, 4, replace=False))]
    for name, cur in (("three contacts", None), ("four, in and out not in turn", [1, 1, -1, -1]), ("four, in and out in turn", [1, -1, 1, -1])):
        x = np.array(cur, float) if cur else np.r_[rng.normal(size=2), 0, 0]
        if not cur: x[2] = -x.sum()
        else: x[:2] *= rng.uniform(.3, 1, 2); x = x if cur[1] > 0 else np.array([1, -1, 1, -1.])
        x[3] -= x.sum() if cur else 0
        e = np.zeros(I.size); np.add.at(e, c, x); v = pot(lu, e); cnt[name] += (saddles(v, I)+cells(v, I)) > 0
print("2. sheets (of 150) with a saddle inside:", cnt)

# 3. a metal bar from rim to rim between {1,2} and {3,4}: away from contacts, joins none
n = 48
for K in (1, 1e2, 1e4, 1e6):
    s = np.ones((n, n)); s[20:28, :] = K; I, lu = square(s); r = [I[0, 12], I[0, 36], I[-1, 36], I[-1, 12]]
    def P(i, j): b = np.zeros(I.size); b[r[i]] = 1; b[r[j]] = -1; return pot(lu, b)
    a, b = P(0, 1), P(1, 2); Ra, Rb = a[r[3]]-a[r[2]], b[r[0]]-b[r[3]]
    lo, hi = 1e-9, 1e12
    for _ in range(200):
        v = (lo*hi)**.5; lo, hi = (v, hi) if np.exp(-pi*v*Ra)+np.exp(-pi*v*Rb) > 1 else (lo, v)
    print("3. bar %.0e: R_a = %.2e  R_b = %.3f  v = %.2f" % (K, Ra, Rb, v))

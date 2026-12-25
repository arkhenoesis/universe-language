"""Critic 1, S-0006: own programs against theorem.md (not built on breakB_*.py). Fixed seed.
Run: timeout 300 python3 attack6.py"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.optimize import brentq
rng = np.random.default_rng(6)
pi = np.pi
# ---- 1. algebra: F and D from the six two-point numbers, symmetric response written with d_ij
bad = 0
for _ in range(1000):
    A = rng.normal(size=(4, 4)); G = A@A.T
    B = lambda I, J: np.array(I)@G@np.array(J)
    e = np.eye(4); Ra = B(e[0]-e[1], e[3]-e[2]); Rb = B(e[1]-e[2], e[0]-e[3])
    p = (e[0]+e[2])/2-e[3]; q = e[1]-(e[0]+e[2])/2; d13 = B(e[0]-e[2], e[0]-e[2])
    bad = max(bad, abs(Ra+Rb-2*B(p, q)-d13/2), abs(Ra-Rb-B(e[2]-e[0], e[1]-e[3])))
print("1. F = 2<p,q> + d13/2 and D = R_a - R_b = u2 - u4 (u = minus potential): largest error %.0e" % bad)

# ---- networks: node potentials for given edge conductances
def system(H, V):
    """H: conductances along x, shape (ny, nx-1); V: across, shape (ny-1, nx)"""
    ny, nx = V.shape[0]+1, V.shape[1]; I = np.arange(nx*ny).reshape(ny, nx)
    i = np.r_[I[:, :-1].ravel(), I[:-1].ravel()]; j = np.r_[I[:, 1:].ravel(), I[1:].ravel()]; g = np.r_[H.ravel(), V.ravel()]
    W = sp.coo_matrix((np.r_[g, g], (np.r_[i, j], np.r_[j, i])), (nx*ny,)*2).tocsr()
    return I, sl.splu((sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()[1:, 1:])
def solve(lu, b): return np.r_[0, lu.solve(b[1:])]
def vdp(Ra, Rb): return brentq(lambda v: np.exp(-pi*v*Ra)+np.exp(-pi*v*Rb)-1, 1e-12, 1e9)

# ---- 2. strip, T jumps everywhere, also at the contacts and all along the ends
ny, nx = 17, 129; h = 1/(ny-1)
def strip(T, a, b):                      # T >= 0 on vertical links; ends: whole edge fed evenly (as the 1 -> 3 current is)
    H = np.ones((ny, nx-1)); H[[0, -1]] = .5
    wx = np.ones(nx); wx[[0, -1]] = .5
    I, lu = system(H, T*wx); w = np.ones(ny)*h; w[[0, -1]] = h/2
    e = np.zeros((4, nx*ny)); e[0, I[:, 0]] = w; e[2, I[:, -1]] = w; e[1, I[-1, a]] = 1; e[3, I[0, b]] = 1   # row 0 is w = 0
    P = lambda c: solve(lu, c@e)
    R = lambda c, d: (d@e)@P(c); E = np.eye(4)
    p = P((E[0]+E[2])/2-E[3]).reshape(ny, nx); q = P(E[1]-(E[0]+E[2])/2).reshape(ny, nx)
    return R(E[0]-E[1], E[3]-E[2]), R(E[1]-E[2], E[0]-E[3]), np.diff(p, axis=0), np.diff(q, axis=0), wx
mx = dict(D=0, ident=0, sign=0, order=0)
for k in range(300):
    a, b = rng.integers(20, 109, 2); K = [3, 100, 1e6][k % 3]; up = k % 2
    T = K**(rng.random((ny-1, nx))*(1 if up else -1)); one = np.ones_like(T)
    if k % 5 == 0: T = np.where(np.arange(nx) < a, 1., K if up else 1/K)*one            # jump exactly at contact 2
    if k % 5 == 1: T = np.where(np.arange(ny-1)[:, None] < ny//2, 1., K if up else 1/K)*one  # jump all along, so at contacts 1 and 3
    A0, B0, p0, q0, wx = strip(one, a, b); A1, B1, p1, q1, _ = strip(T, a, b)
    F0, F1 = A0+B0, A1+B1
    mx["D"] = max(mx["D"], abs((A1-B1)-(A0-B0)))
    mx["ident"] = max(mx["ident"], abs(F1-F0+2*((T-1)*wx*p1*q0).sum())/(1+abs(F1-F0)))
    mx["sign"] = max(mx["sign"], -min(p1.min(), q1.min(), p0.min(), q0.min()))
    mx["order"] += (F1 > F0+1e-9) if up else (F1 < F0-1e-9)
print("2. 300 rough strips: change of D %.0e; exact one-step identity F(T)-F(1) = -2 sum (T-1) p^T_w q^1_w: error %.0e;"
      " wrong sign of a field at most %.0e; wrong order of F: %d" % (mx["D"], mx["ident"], mx["sign"], mx["order"]))

# ---- 3. square sheet, scalar sigma per cell, own solver; jumps placed exactly at contacts; v divided by the even value
def square(s):
    n = s.shape[0]; H = np.zeros((n+1, n)); V = np.zeros((n, n+1))
    H[:-1] += s/2; H[1:] += s/2; V[:, :-1] += s/2; V[:, 1:] += s/2; return system(H, V)
def rim(I): return np.r_[I[0, :-1], I[:-1, -1], I[-1, :0:-1], I[:0:-1, 0]]
def measure(s, c):
    I, lu = square(s); r = rim(I)[c]; M = I.size
    def P(i, j): b = np.zeros(M); b[r[i]] += 1; b[r[j]] -= 1; return solve(lu, b)
    a, b = P(0, 1), P(1, 2); return a[r[3]]-a[r[2]], b[r[0]]-b[r[3]], a, b, I, P
def refine(s, f): return np.kron(s, np.ones((f, f)))
out = 0; lo, hi = 9, 9
for k in range(120):
    B = 4; K = [3, 100, 1e4][k % 3]; s = K**rng.random((B, B)) if k % 2 else np.where(rng.random((B, B)) < .5, 1., K)
    f = 12; c = np.sort(rng.choice(4*B, 4, replace=False))*f          # contacts exactly on block corners: sigma jumps there
    v = vdp(*measure(refine(s, f), c)[:2])/vdp(*measure(np.ones((B*f,)*2), c)[:2])
    out += not (s.min()*.999 < v < s.max()*1.001); lo = min(lo, v/s.min()); hi = min(hi, s.max()/v)
print("3. 120 square sheets, sigma jumps AT every contact, contrast up to 1e4: outside the bounds %d; least v/min %.3f, least max/v %.3f" % (out, lo, hi))

# ---- 4. scalar uneven sheet: can a better spot lower v?  slope of v for each block, three grids
def slopes(s, c, f):
    B = s.shape[0]; Ra, Rb, a, b, I, P = measure(refine(s, f), c*f); v = vdp(Ra, Rb); a2, b2 = P(3, 2), P(0, 3)
    n = B*f; g = lambda u: (np.diff(u.reshape(n+1, n+1), axis=1), np.diff(u.reshape(n+1, n+1), axis=0))
    def dot(x, y):
        hx = x[0]*y[0]; vy = x[1]*y[1]; z = (hx[:-1]+hx[1:])/2+(vy[:, :-1]+vy[:, 1:])/2
        return z.reshape(B, f, B, f).sum((1, 3))
    wa, wb = np.exp(-pi*v*Ra), np.exp(-pi*v*Rb)
    return s*(wa*dot(g(a), g(a2))+wb*dot(g(b), g(b2)))/(wa*Ra+wb*Rb)/v*v, v
best = (9,)
for k in range(1500):
    B = 4; s = 10.**rng.integers(0, 4, (B, B)); c = np.sort(rng.choice(4*B, 4, replace=False))
    z, v = slopes(s, c, 4)
    if z.min() < best[0]: best = (z.min(), s, c, np.unravel_index(z.argmin(), z.shape))
_, s, c, w = best
print("4. scalar sheet with a block whose improvement lowers v: d ln v / d ln sigma =", ["%.4f" % slopes(s, c, f)[0][w] for f in (4, 8, 16, 32, 64)], "(grids 16 to 256); sum over blocks %.4f" % slopes(s, c, 16)[0].sum())
print("   sheet", s.astype(int).tolist(), "contacts at rim places", c.tolist(), "of 16, block", [int(x) for x in w])

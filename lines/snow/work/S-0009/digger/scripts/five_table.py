"""One five-contact table: all quartets have v >= 1, a planar network has these resistances, but K fails.
d in units with conductance 1: L_ij = exp(pi d_ij) = r_ij^2. The network exists if the dual table m (Gorbounov-Kazakov, arXiv:2601.08465) is a response matrix:
all m_ij >= 0 and m_ad m_bc >= m_ac m_bd for a<b<c<d in circular order. Then the network is built: response of the dual -> resistances, as a second check."""
import numpy as np
from itertools import combinations
from circular_quartets import setup, cons, worst
from scipy.optimize import brentq
n = 5; P, Q = setup(n); rng = np.random.default_rng(3)
w, x = worst(n, 1.0, True, 25, rng)
x = .98*np.log(np.round(np.exp(x-x.mean()), 3))      # rounded; all d a little smaller, so every v a little larger
d = np.zeros((n, n))
for (i, j), v in zip(P, x): d[i, j] = d[j, i] = 2*v/np.pi
def vdp(i, j, k, l):
    S = (d[i, k]+d[j, l])/2; A = S-(d[i, j]+d[k, l])/2; B = S-(d[j, k]+d[i, l])/2
    return A, B, brentq(lambda v: np.exp(-np.pi*v*A)+np.exp(-np.pi*v*B)-1, 1e-6, 1e6)
print('r =', {(i+1, j+1): round(float(np.exp(v)), 4) for (i, j), v in zip(P, x)})
for q in combinations(range(n), 4): print('quartet', [a+1 for a in q], 'R_a %.4f R_b %.4f v = %.5f' % vdp(*q))
L = np.exp(np.pi*d); np.fill_diagonal(L, 0); s = np.sqrt(L.sum(1)); print('eigenvalues of exp(pi d), gauge-scaled:', np.round(np.linalg.eigvalsh(L/np.outer(s, s)), 5))
for g in (1., 100., 1000.):                         # g = own resistance of each contact (changes no quartet)
    e = d+2*g*(1-np.eye(n)); m = np.zeros((n, n)); f = lambda i, j: e[i % n, j % n]
    for i in range(n):
        for j in range(n):
            if i != j: m[i, j] = (f(i, j)+f(i+1, j+1)-f(i, j+1)-f(i+1, j))/2
    mn = min(m[a, l]*m[b, c]-m[a, c]*m[b, l] for a, b, c, l in combinations(range(n), 4)); off = m[~np.eye(n, dtype=bool)].min()
    print('contact resistance %.0f: smallest m_ij %.4f, smallest 2x2 minor %.4f -> %s' % (g, off, mn, 'planar network exists' if min(off, mn) > 0 else 'no'))
# second check: build the network and measure it. Dual response m -> conductances; resistances of the primal from the dual response is what the theorem says;
# here the primal response is computed from e and must itself be a planar response matrix (all circular minors >= 0).
e = d+2000*(1-np.eye(n)); J = np.ones((n, n))/n; G = -.5*(np.eye(n)-J)@e@(np.eye(n)-J); Lam = np.linalg.pinv(G); C = -Lam
mn = min(C[a, l]*C[b, c]-C[a, c]*C[b, l] for p in range(n) for a, b, c, l in [[(q+p) % n for q in z] for z in combinations(range(n), 4)])
print('response matrix of the network itself: smallest conductance %.3e, smallest 2x2 circular minor %.2e' % (C[~np.eye(n, dtype=bool)].min(), mn))

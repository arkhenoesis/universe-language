"""Critic 1, S-0007: own full solves for parts A and B, and two ways of averaging. Fixed input, no search.
Method: stream function w on a grid, equation curl(rho j) = 0, bilinear elements; R from the energy form with boundary functions.
Run: timeout 120 python3 attack7.py"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.optimize import brentq
import itertools
from fractions import Fraction as F
pi = np.pi; gp = (.5-.5/3**.5, .5+.5/3**.5)
def solve(a, N, hf):
    """rectangle a x 1, contacts in corners 1=(0,0) 2=(a,0) 3=(a,1) 4=(0,1); returns R_a, R_b for the field +"""
    nx = int(round(a*N)); d = 1/N; I = np.arange((nx+1)*(N+1)).reshape(nx+1, N+1)
    T = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
    X, Y = np.meshgrid((np.arange(nx)+.5)*d, (np.arange(N)+.5)*d, indexing='ij'); h = hf(X, Y).ravel()
    S = np.zeros((4, 4)); A = np.zeros((4, 4))
    for x, y in itertools.product(gp, gp):
        gx = np.array([-(1-y), 1-y, y, -y]); gy = np.array([-(1-x), -x, x, 1-x]); S += (np.outer(gx, gx)+np.outer(gy, gy))/4; A += (np.outer(gx, gy)-np.outer(gy, gx))/4
    K = sp.csr_matrix(((S[None]+h[:, None, None]*A[None]).ravel(), (np.repeat(T, 4, 1).ravel(), np.tile(T, (1, 4)).ravel())), (I.size,)*2)
    side = [I[:, 0], I[-1], I[:, -1], I[0]]; rim = np.unique(np.concatenate(side)); inn = np.setdiff1d(np.arange(I.size), rim)
    lu = sl.splu(K[inn][:, inn].tocsc()); W = []
    for s in side:
        w = np.zeros(I.size); w[s] = 1; w[[I[0, 0], I[-1, 0], I[-1, -1], I[0, -1]]] *= .5; w[inn] = lu.solve(-(K[inn]@w)); W.append(w)
    B = np.zeros((4, I.size))
    for k, s in enumerate(side): B[k, s] = 1; B[k, [I[0, 0], I[-1, 0], I[-1, -1], I[0, -1]]] *= .5
    Z = lambda i, j: B[i]@(K@W[j])                       # response of side i to the current with stream function 1 on side j
    return -Z(2, 0), -Z(3, 1)                             # current 1->2 read 4-3 ; current 2->3 read 1-4
def rho(Ra, Rb): return 1/brentq(lambda v: np.exp(-pi*v*max(Ra, Rb))+np.expm1(-pi*v*min(Ra, Rb)), 1e-4, 1e4, xtol=1e-14)
def three(a, N, hf):
    e = rho(*solve(a, N, lambda x, y: 0*x)); p = solve(a, N, hf); m = solve(a, N, lambda x, y: -hf(x, y))
    return rho((p[0]+m[0])/2, (p[1]+m[1])/2)/e, rho(*p)/e, rho(*m)/e, p, m
print("Part B, strip with +t above, -t below: 1/v with resistances averaged first | for each field direction | mean of these two values | H allows")
for t in (.1, .5, 1):
    q, q1 = pi-2*np.arctan(t), pi+2*np.arctan(t)
    for a in (1, 2, 4, 6):
        r = three(a, 48, lambda x, y: np.where(y > .5, t, -t)); print("  t=%.1f a=%d: %.4f | %.4f %.4f | %.4f | %.4f   R_b %.2e %.2e" % (t, a, r[0], r[1], r[2], (r[1]+r[2])/2, 1+t*t, r[3][1], r[4][1]))
    print("  endless: %.4f | %.4f %.4f | %.4f" % (pi/q, pi/q, pi/q1, (pi/q+pi/q1)/2))
print("digger's square, a=1 and 4: averaged first | each direction | mean of values")
for A in (1, 4):
    f = lambda x, y: A*np.where((np.minimum(x, 1-x) < .375) & (np.minimum(y, 1-y) < .375), np.where((x < .5) == (y < .5), -1., 1.), 0.)
    r = three(1, 64, f); print("  a=%d: %.4f | %.4f %.4f | %.4f" % (A, r[0], r[1], r[2], (r[1]+r[2])/2))
print("Part A, quarter discs of radius e at the corners, signs + - + -: (1/v - 1), averaged first")
for a in (1, 1.5, 2, 3):
    for t in (.1, .5):
        out = []
        for e in (.4, .25):
            def f(x, y):
                X = np.where(x < a/2, x, a-x); Yy = np.where(y < .5, y, 1-y); return t*np.where(X**2+Yy**2 < e*e, np.where((x < a/2) == (y < .5), 1., -1.), 0.)
            out.append(["%.2e" % (three(a, N, f)[0]-1) for N in (32, 64)])
        print("  length %.1f t=%.1f: radius 0.4 (two grids)" % (a, t), out[0], " radius 0.25", out[1])
# part A, matrix for every quartet: M_ii M_jj = M_ij^2 as an identity; checked on more points than its degree needs
bad = n = 0
for x in itertools.combinations(range(0, 40, 3), 4):
    d = lambda i, j: F(x[i-1]-x[j-1]); L = d(3, 2)*d(4, 1)/(d(3, 1)*d(4, 2)); n += 1
    M = {(1, 1): d(4, 3)*d(3, 2)/(d(2, 1)*d(3, 1)**2*d(4, 1)), (2, 2): d(4, 3)*d(4, 1)/(d(2, 1)*d(4, 2)**2*d(3, 2)), (3, 3): d(4, 1)*d(2, 1)/(d(4, 3)*d(3, 1)**2*d(3, 2)), (4, 4): d(2, 1)*d(3, 2)/(d(4, 3)*d(4, 2)**2*d(4, 1)),
         (1, 2): (1-L)/d(2, 1)**2, (3, 4): (1-L)/d(4, 3)**2, (1, 4): L/d(4, 1)**2, (2, 3): L/d(3, 2)**2, (1, 3): -1/d(3, 1)**2, (2, 4): -1/d(4, 2)**2}
    bad += any(M[i, i]*M[j, j] != M[i, j]**2 for i, j in M if i != j)
print("matrix identity M_ii M_jj = M_ij^2 fails in", bad, "of", n)

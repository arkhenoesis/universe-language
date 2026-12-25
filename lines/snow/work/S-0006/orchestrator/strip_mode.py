"""Step 2-3 by program: strip 0<t<1, tensor diag(1,a(s,t)), a = 1 near both ends. How much of the first mode gets through,
in units of the even strip? Even strip: 1. Claim: a>=1 -> at most 1, a<=1 -> at least 1. Cosine basis in t, invariant imbedding."""
import numpy as np
rng = np.random.default_rng(6)
def through(a, ds, M):                     # a[i, j]: slice i, points t_j; returns K / K_even
    n, J = a.shape; t = (np.arange(J)+.5)/J; m = np.arange(1, M+1)
    dc = -np.pi*m[:, None]*np.sin(np.pi*np.outer(m, t))*2**.5; k = np.pi*m
    # phi' = -B phi for the solution dying to the right; B' = B^2 - L integrated from the right end where B = diag(k)
    B = np.diag(k).astype(float); T = np.eye(M)
    for i in range(n-1, -1, -1):
        L = (dc*a[i])@dc.T/J; w, U = np.linalg.eigh((L+L.T)/2); r = np.sqrt(np.maximum(w, 1e-14))
        b = U.T@B@U; C = np.diag(np.cosh(r*ds)); S = np.diag(np.sinh(r*ds)/r); D = np.diag(r*np.sinh(r*ds))
        # going LEFT by ds: phi(-ds) = (C + S b) phi(0); -phi'(-ds) = (D + C b) phi(0)
        P = C+S@b; Pi = np.linalg.inv(P); B = U@((D+C@b)@Pi)@U.T; T = T@(U@Pi@U.T)
    # incoming mode exp(-pi s) on the left side of an even half strip: transmitted = T * 2k (k+B)^-1 , first entry
    A = np.linalg.solve(np.diag(k)+B, 2*np.diag(k)); return (T@A)[0, 0]*np.exp(np.pi*n*ds)
def blob(n, J, hi):
    s = np.linspace(0, 1, n)[:, None]; t = ((np.arange(J)+.5)/J)[None, :]; a = np.ones((n, J))
    for _ in range(rng.integers(1, 4)):
        c, e = rng.uniform(.15, .85), rng.uniform(0, 1); w, h, th = rng.uniform(.03, .4), rng.uniform(.03, .4), rng.uniform(0, np.pi)
        u = (s-c)*np.cos(th)+(t-e)*np.sin(th); v = -(s-c)*np.sin(th)+(t-e)*np.cos(th)
        a = np.where((u/w)**2+(v/h)**2 < 1, hi**rng.uniform(.2, 1), a)
    return a
K, l, n = 9., .5, 40                       # layered slab a = K: even in t, known by hand
r = K**.5; exact = np.exp(np.pi*l)*4*r/((1+r)**2*np.exp(np.pi*r*l)-(1-r)**2*np.exp(-np.pi*r*l))
print("slab a = 9: program", round(through(np.full((n, 64), K), l/n, 6), 6), "by hand", round(exact, 6))
for name, hi in (("a >= 1", 100.), ("a <= 1", .01)):
    v = [through(blob(60, 96, hi), 1/60, 14) for _ in range(400)]; print(name, "smallest", round(min(v), 4), "largest", round(max(v), 4))

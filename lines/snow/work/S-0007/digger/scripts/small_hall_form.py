"""Conjecture H for a small Hall part: rho_xx = 1, rho_xy = t*h(x), t -> 0.
Second order: 1/v = 1 + t^2 * q(h), q(h) = (ea*B(12,43) + eb*B(23,14)) / (ea*Ra + eb*Rb), ea = exp(-pi Ra), eb = exp(-pi Rb).
B(i,j) = energy product of psi_i, psi_j;  psi_i = 0 on the rim, Laplace(psi_i) = div(h grad phi_i), phi_i = even-sheet potential of current i.
H says: 0 <= q(h) for every h (left side)  and  q(h) <= max (h-c)^2 (right side).
Square sheet, bilinear elements, h constant per cell. Prints least/largest eigenvalue of q per mean square of h, and the best +-1 pattern."""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, scipy.linalg as la
def setup(n):
    N = n+1; idx = lambda i, j: i*N+j
    i, j = np.meshgrid(np.arange(n), np.arange(n), indexing='ij'); i = i.ravel(); j = j.ravel()
    nod = np.stack([idx(i, j), idx(i+1, j), idx(i+1, j+1), idx(i, j+1)], 1)
    Ke = np.array([[4, -1, -2, -1], [-1, 4, -1, -2], [-2, -1, 4, -1], [-1, -2, -1, 4]])/6.
    K = sp.csr_matrix((np.tile(Ke.ravel(), n*n), (np.repeat(nod, 4, 1).ravel(), np.tile(nod, (1, 4)).ravel())), (N*N, N*N))
    I, J = np.divmod(np.arange(N*N), N); inner = np.where((I > 0) & (I < n) & (J > 0) & (J < n))[0]
    return N, nod, Ke, K, inner
def rim(n, s):                         # rim position s in 0..4n, counter-clockwise
    s = int(s) % (4*n); a, b = divmod(s, n); N = n+1
    return [(b, 0), (n, b), (n-b, n), (0, n-b)][a][0]*N+[(b, 0), (n, b), (n-b, n), (0, n-b)][a][1]
def form(n, pos):
    N, nod, Ke, K, inner = setup(n); c = [rim(n, round(p*n)) for p in pos]
    lu = sl.splu(K[1:, 1:].tocsc()); 
    def pot(a, b):
        f = np.zeros(N*N); f[c[a]] += 1; f[c[b]] -= 1; u = np.zeros(N*N); u[1:] = lu.solve(f[1:]); return u
    cur = {'12': pot(0, 1), '43': pot(3, 2), '23': pot(1, 2), '14': pot(0, 3)}
    Ra = cur['12'][c[3]]-cur['12'][c[2]]; Rb = cur['23'][c[0]]-cur['23'][c[3]]
    if Ra < 0: Ra = -Ra
    if Rb < 0: Rb = -Rb
    # solve van der Pauw on the grid value itself, so that the even sheet is v=1 up to grid error
    from scipy.optimize import brentq
    v = brentq(lambda v: np.exp(-np.pi*v*Ra)+np.exp(-np.pi*v*Rb)-1, 1e-3, 1e3); ea, eb = np.exp(-np.pi*v*Ra), np.exp(-np.pi*v*Rb)
    cells = np.arange(n*n); pos_in = -np.ones(N*N, int); pos_in[inner] = np.arange(len(inner)); G = {}
    for k, u in cur.items():
        val = (u[nod]@Ke); r = pos_in[nod]; m = r >= 0
        G[k] = sp.csr_matrix((val[m], (r[m], np.repeat(cells[:, None], 4, 1)[m])), (len(inner), n*n)).toarray()
    KD = sl.splu(K[inner][:, inner].tocsc()); S = {k: KD.solve(G[k]) for k in ('12', '23')}
    sa = np.sign(cur['12'][c[3]]-cur['12'][c[2]]); sb = np.sign(cur['23'][c[0]]-cur['23'][c[3]])
    Q = ea*sa*(G['43'].T@S['12'])+eb*sb*(G['14'].T@S['23']); return (Q+Q.T)/2/(ea*Ra+eb*Rb), v, ea
def main():
    rng = np.random.default_rng(7)
    for pos in ((0, 1, 2, 3), (.5, 1.5, 2.5, 3.5), (.25, .75, 2, 3), (.25, .5, .75, 1.5), (0, .5, 2, 3.5)):
        for n in (8, 16, 24, 32):
            if any(abs(p*n-round(p*n)) > 1e-9 for p in pos): continue
            Q, v, ea = form(n, pos); w, V = la.eigh(Q*n*n)
            best = 0
            for t in range(30):
                h = rng.choice((-1., 1.), n*n)
                for _ in range(200):
                    g = np.sign(Q@h+1e-300); 
                    if (g == h).all(): break
                    h = g
                best = max(best, h@Q@h)
            print('contacts', pos, 'grid', n, 'even v %.4f ea %.3f' % (v, ea), ' least eigenvalue %.5f  largest %.4f  best +-1 pattern q = %.4f' % (w[0], w[-1], best), ' negative ones:', int((w < -1e-9).sum()), flush=True)
main()

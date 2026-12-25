"""Full solution (no expansion) for sheets with rho_xx = 1 EXACTLY everywhere and uneven rho_xy = h(x). Conjecture H says v <= 1 after averaging field up and down.
Pattern h: taken from the least eigenvector of small_hall_form on a coarse grid of m x m blocks, scaled; then kept FIXED while the grid is refined.
Conductivity form, bilinear elements, sparse LU, both field directions solved separately. v is divided by the even sheet on the same grid."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.optimize import brentq
import importlib.util, os, sys, io, contextlib
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'small_hall_form.py')).read().replace('\nmain()\n', '\n'); ns = {}; exec(src, ns); setup, rim, form = ns['setup'], ns['rim'], ns['form']
A = np.array([[0, 1, 0, -1], [-1, 0, 1, 0], [0, -1, 0, 1], [1, 0, -1, 0]])/2.   # integral of grad a . J grad b on a cell
def resist(h, n, pos, sign, rxx=None):
    N, nod, Ke, K, inner = setup(n); m = h.shape[0]; H = np.kron(h, np.ones((n//m, n//m))).ravel()*sign; r = np.ones(n*n) if rxx is None else np.kron(rxx, np.ones((n//m, n//m))).ravel()
    s, a = r/(r*r+H*H), H/(r*r+H*H); d = s[:, None, None]*Ke+a[:, None, None]*A
    M = sp.csr_matrix((d.ravel(), (np.repeat(nod, 4, 1).ravel(), np.tile(nod, (1, 4)).ravel())), (N*N, N*N)); lu = sl.splu(M[1:, 1:].tocsc()); c = [rim(n, round(p*n)) for p in pos]
    def V(i, j, k, l):
        f = np.zeros(N*N); f[c[i]] += 1; f[c[j]] -= 1; u = np.zeros(N*N); u[1:] = lu.solve(f[1:]); return u[c[k]]-u[c[l]]
    return np.array([V(0, 1, 3, 2), V(1, 2, 0, 3), V(3, 2, 0, 1), V(0, 3, 1, 2)])     # two readings and the same two with leads swapped
def value(Ra, Rb):
    s = 1 if Ra > 0 else -1; return brentq(lambda v: np.exp(-np.pi*v*Ra*s)+np.exp(-np.pi*v*Rb*s)-1, 1e-4, 1e4)
if __name__ == '__main__':
    pos = (0, 1, 2, 3); m = 8; Q, _, _ = form(m, pos); w, W = np.linalg.eigh(Q*m*m); e = W[:, 0]; e = (e/abs(e).max()).reshape(m, m)
    pats = {'eigenvector, 8 x 8 blocks': e, 'only its sign': np.sign(np.where(abs(e) < .15, 0, e))}
    for name, h in pats.items():
        print(name); print(np.array2string(h, precision=2, suppress_small=True, max_line_width=150))
        for t in (.1, .3, 1., 2.):
            row = []
            for n in (32, 64, 128):
                z = resist(0*h, n, pos, 1); up = resist(t*h, n, pos, 1); dn = resist(t*h, n, pos, -1); v0 = value(z[0], z[1])
                both = value((up[0]+dn[0])/2, (up[1]+dn[1])/2)/v0; swap = value((up[0]+up[2])/2, (up[1]+up[3])/2)/v0; row.append((both, swap, value(up[0], up[1])/v0))
            print('  largest |rho_xy| %.1f  v (field both ways) on grids 32, 64, 128: ' % t+' '.join('%.6f' % r[0] for r in row)+'   by swapping leads: %.6f' % row[-1][1]+'   one direction: %.6f' % row[-1][2], '  (v-1)/t^2 = %.5f' % ((row[-1][0]-1)/t**2), flush=True)

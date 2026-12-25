"""S-0025 critic, second part: the worker's printed matrix in my fit, and separate scatter for radio and other surveys. Usage: python3 -I own2.py"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from own import *
p = lambda **k: {tuple(sorted(n.split('_'))): v for n, v in k.items()}
WK = p(NVSS_RACSlow=.70, NVSS_RACSmid=.84, NVSS_VLASS=.75, RACSlow_RACSmid=.80, RACSlow_VLASS=.59, RACSmid_VLASS=.67)
print("== the worker's printed matrix in my fit"); weights(go("worker's matrix", NAMES, WK))
print('== two free scatters: radio (NVSS, RACS, VLASS, LoTSS) and other (CatWISE, MALS)')
g2 = np.arange(0, 1.81, .1)
def two(tag, r, B=3000):
    y, C, M, T = make(NAMES, r); own_ = rows(NAMES)[3]; o = np.array([c in ('CatWISE', 'MALS') for c in own_])
    To = T*np.outer(o, o); Tr = T-To; grid = [(a, b) for a in g2 for b in g2]
    V = [C+a*a*Tr+b*b*To for a, b in grid]; K = np.array([np.linalg.inv(v) for v in V]); ld = np.array([np.linalg.slogdet(v)[1] for v in V])
    F = np.linalg.inv(M.T@K@M); Q = K-K@M@F@M.T@K
    def stat(Y):
        q0 = np.array([np.sum((Y@k)*Y, 1) for k in K])+ld[:, None]; q1 = np.array([np.sum((Y@k)*Y, 1) for k in Q])+ld[:, None]
        return q0.min(0)-q1.min(0), q0.argmin(0), q1.argmin(0)
    z, i0, i1 = stat(y[None]); R = F[i1[0]]@M.T@K[i1[0]]@y; out = []
    for v in (V[i0[0]], C+.5**2*T):
        out.append((np.sum(stat(rng.multivariate_normal(np.zeros(len(y)), v, B))[0] >= z[0])+1)/(B+1))
    print('  %-16s |R| %.2f scatter radio %.1f other %.1f | none shared: radio %.1f other %.1f | chance %.3f (own best scatter), %.3f (0.5 for all) = %.1f, %.1f errors' % ((tag, np.linalg.norm(R))+tuple(grid[i1[0]])+tuple(grid[i0[0]])+tuple(out)+tuple(norm.isf(np.array(out)/2))))
two('independent', 0.); two("worker's matrix", WK)

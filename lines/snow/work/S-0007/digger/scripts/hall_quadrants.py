"""A clean counterexample to the left side of Conjecture H.
Square, contacts in the four corners, rho_xx = 1 EVERYWHERE. rho_xy = -a, +a, -a, +a in the four corner squares (going round), 0 in the cross between them.
k = side of a corner square in units of 1/8 of the sheet; k = 4 means no cross (pure quadrants).
v: field up and down averaged, divided by the even sheet on the same grid. H says v <= 1.
Solver A: hall_counterexample.py (bilinear elements). Solver B: creative/scripts/hall_sheet.py (triangles, other author). Last column: two-contact resistance 1-3, change against the even sheet (must be >= 0, section 2 of the report)."""
import sys, os, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, '..', '..', 'creative', 'scripts'))
import hall_counterexample as hc, hall_sheet as cs, scipy.sparse as sp, scipy.sparse.linalg as sl
pos = (0, 1, 2, 3)
def pat(k):
    h = np.zeros((8, 8)); h[:k, :k] = -1; h[8-k:, 8-k:] = -1; h[:k, 8-k:] = 1; h[8-k:, :k] = 1; return h
def A(h, n):
    z = hc.resist(0*h, n, pos, 1); u = (hc.resist(h, n, pos, 1)+hc.resist(h, n, pos, -1))/2; return hc.value(u[0], u[1])/hc.value(z[0], z[1])
def B(h, n):
    H = np.kron(h, np.ones((n//8, n//8))); s = 1/(1+H*H); C = [cs.node(n, t) for t in (0, 1, 2, 3)]; keep = cs.value; R = []; cs.value = lambda a, b: R.append((a, b))
    for sg in (1, -1): cs.vdp(s, sg*H/(1+H*H), C)
    cs.vdp(np.ones((n, n)), 0*H, C); cs.value = keep; R = np.array(R); return cs.value(*(R[0]+R[1])/2)/cs.value(*R[2]) if False else cs.value(*((R[0]+R[1])/2))/cs.value(*R[2])
def two(h, n):
    out = []
    for g in (h, 0*h):
        N, nod, Ke, K, _ = hc.setup(n); H = np.kron(g, np.ones((n//8, n//8))).ravel(); d = (1/(1+H*H))[:, None, None]*Ke+(H/(1+H*H))[:, None, None]*hc.A
        M = sp.csr_matrix((d.ravel(), (np.repeat(nod, 4, 1).ravel(), np.tile(nod, (1, 4)).ravel())), (N*N, N*N)); f = np.zeros(N*N); a, b = hc.rim(n, 0), hc.rim(n, 2*n); f[a] = 1; f[b] = -1; u = np.zeros(N*N); u[1:] = sl.splu(M[1:, 1:].tocsc()).solve(f[1:]); out.append(u[a]-u[b])
    return out[0]-out[1]
if __name__ == '__main__':
    for k in (2, 3, 4):
        for a in (.1, .5, 1., 2., 4.):
            h = a*pat(k); print('corner squares %d/8  a %.1f   A, grids 32 64 128: %s   B, grids 64 128: %s   R13 change %+.4f' % (k, a, ' '.join('%.5f' % A(h, n) for n in (32, 64, 128)), ' '.join('%.5f' % B(h, n) for n in (64, 128)), two(h, 64)), flush=True)

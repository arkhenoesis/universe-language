"""One sheet ("thin bridge", 16) moved outside when H and the grid grew: slack -6.8e-2. A violation, or rounding?
Same elements as the critic, but the equations are solved with residuals and solution in long double (iterative refinement),
and each resistance is found in two ways (reciprocity): the two must agree. (lead, S-0015)"""
import sys, os, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strip_fem_path as f
K = f.K; LD = np.longdouble
def res(s, x2, x4, n, H):
    s = np.kron(s, np.ones((n, n))); nx, ny = s.shape; id = np.arange((nx+1)*(ny+1)).reshape(nx+1, ny+1)
    e = np.stack([id[:-1,:-1], id[1:,:-1], id[:-1,1:], id[1:,1:]], -1).reshape(-1, 4); N = id.size
    A = np.rint(6*(f.A+f.B)).astype(int)                  # whole numbers, so nothing is rounded here
    sl = s.reshape(-1).astype(LD)/6
    L = sp.csc_matrix(((s.reshape(-1,1,1)/6*A).ravel(), (np.repeat(e, 4, 1).ravel(), np.tile(e, (1, 4)).ravel())), (N, N))
    w = np.ones(ny+1, LD)/ny; w[[0,-1]] /= 2; C = np.zeros((N, 4), LD)
    C[id[0], 0] = w; C[id[-1], 2] = w; C[id[round((x2+H)*K*n), -1], 1] = 1; C[id[round((x4+H)*K*n), 0], 3] = 1
    F = np.stack([C[:,0]-C[:,1], C[:,1]-C[:,2], C[:,3]-C[:,2], C[:,0]-C[:,3]], 1)   # currents 1>2, 2>3, 4>3, 1>4
    lu = sla.splu(L[1:,1:], permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True))
    def mul(U):   # by differences along each element, so that a large common value drops out before it can round
        V = U[e]; V = V-V[:,:1]; Y = np.zeros_like(U); R = np.einsum('ij,njk->nik', A.astype(LD), V)*sl[:,None,None]
        for i in range(4): np.add.at(Y, e[:,i], R[:,i])
        return Y
    U = np.zeros((N, 4), LD); first = None
    for _ in range(7):
        r = F-mul(U); U[1:] += lu.solve(r[1:].astype(float)); 
        Q = F.T@U
        if first is None: first = Q.copy()
    # R_a: 1>2 read 4-3, and 4>3 read 1-2.  R_b: 2>3 read 1-4, and 1>4 read 2-3
    return Q[2,0], Q[0,2], Q[3,1], Q[1,3], first[2,0], first[3,1]
def lnv(Ra, Rb): return brentq(lambda t: float(np.exp(-np.pi*np.exp(t)*Ra)+np.expm1(-np.pi*np.exp(t)*Rb)), -30, 30, xtol=1e-14)
if __name__ == '__main__':
    H, n = int(sys.argv[1]), int(sys.argv[2])
    z = f.pick(H, 'thin bridge', 16); s, x2, x4 = z
    a = res(s, x2, x4, n, H); b = res(np.ones_like(s), x2, x4, n, H); e0 = lnv(float(b[0]), float(b[2]))
    r = lnv(float(a[0]), float(a[2]))-e0; r1 = lnv(float(a[4]), float(a[5]))-e0 if min(a[4:]) > 0 else float('nan')
    print(f"H={H} grid={n}: R_a {float(a[0]):.6e} / {float(a[1]):.6e}  R_b {float(a[2]):.6e} / {float(a[3]):.6e} (unrefined {float(a[5]):.6e})  slack to m {r-np.log(s.min()):+.4e}  to M {np.log(s.max())-r:+.4e}  (unrefined, to m {r1-np.log(s.min()):+.4e})", flush=True)

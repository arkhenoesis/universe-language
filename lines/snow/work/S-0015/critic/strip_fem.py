"""Own solver: bilinear finite elements on the strip [-H, H] x [0, 1], H = 6, blocks only for |u| < 2. Any sheet without holes is such a strip after a conformal map.
Contacts 1 and 3 are the ends, 2 is on the top edge, 4 on the bottom edge, often exactly on a jump.
Paired test: v is divided by the v of the even sheet on the SAME grid, so that most of the grid error drops out."""
import time, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.optimize import brentq
H = 6; K = 6                                              # blocks per unit length
A = np.array([[1,-1,0,0],[-1,1,0,0],[0,0,1,-1],[0,0,-1,1]])/3+np.array([[0,0,1,-1],[0,0,-1,1],[1,-1,0,0],[-1,1,0,0]])/6
A1 = np.array([[1,-1,0,0],[-1,1,0,0],[0,0,1,-1],[0,0,-1,1]])/2 # lumped: links along the grid only, no false oscillations when T is large
B = A[np.ix_([0,2,1,3],[0,2,1,3])]                     ; B1 = A1[np.ix_([0,2,1,3],[0,2,1,3])]   # nodes: (0,0),(1,0),(0,1),(1,1); A is the x part, B the y part
def solve(s, x2, x4, n, T=None, lump=False):
    """s[i, j]: block values, i along the strip. T: extra factor for the cross direction. Returns R_a, R_b, and p_w, q_w at cell centres"""
    s = np.kron(s, np.ones((n, n))); t = s if T is None else s*np.kron(T, np.ones((n, n)))
    nx, ny = s.shape; id = np.arange((nx+1)*(ny+1)).reshape(nx+1, ny+1)
    e = np.stack([id[:-1,:-1], id[1:,:-1], id[:-1,1:], id[1:,1:]], -1).reshape(-1, 4)
    k = s.reshape(-1,1,1)*(A1 if lump else A)+t.reshape(-1,1,1)*(B1 if lump else B); N = id.size
    L = sp.csc_matrix((k.ravel(), (np.repeat(e, 4, 1).ravel(), np.tile(e, (1, 4)).ravel())), (N, N))
    w = np.ones(ny+1)/ny; w[[0,-1]] /= 2; C = np.zeros((N, 4))
    C[id[0], 0] = w; C[id[-1], 2] = w; C[id[round((x2+H)*K*n), -1], 1] = 1; C[id[round((x4+H)*K*n), 0], 3] = 1
    U = np.zeros((N, 4)); U[1:] = sla.splu(L[1:,1:], permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True)).solve(C[1:])
    G = C.T@U                                          # node 0 is earth; differences of sources and of readings do not feel it
    g = lambda i, j: G[i-1, j-1]
    Ra = g(4,1)-g(4,2)-g(3,1)+g(3,2); Rb = g(1,2)-g(1,3)-g(4,2)+g(4,3)
    d = lambda z: ((z[e[:,2]]+z[e[:,3]]-z[e[:,0]]-z[e[:,1]])/2).reshape(nx, ny)
    p = (U[:,0]+U[:,2])/2-U[:,3]; q = U[:,1]-(U[:,0]+U[:,2])/2
    return Ra, Rb, d(p), d(q), p, q, L, e
def vdp(Ra, Rb): return np.exp(brentq(lambda t: np.exp(-np.pi*np.exp(t)*Ra)+np.exp(-np.pi*np.exp(t)*Rb)-1, -30, 30, xtol=1e-14))
even = {}
def ratio(s, x2, x4, n):
    if (x2, x4, n) not in even: even[x2, x4, n] = vdp(*solve(np.ones((2*H*K, K)), x2, x4, n)[:2])
    return vdp(*solve(s, x2, x4, n)[:2])/even[x2, x4, n]
rng = np.random.default_rng(3)
def sheet(kind, c):
    s = np.ones((2*H*K, K)); lo, hi = (H-2)*K, (H+2)*K; a = slice(lo, hi); r = rng.random((4*K, K))
    if kind == 'mixed': s[a] = c**r
    if kind == 'two values': s[a] = np.where(r < rng.random(), 1, c)
    if kind == 'better spot': s[rng.integers(lo, hi), rng.integers(K)] = c
    if kind == 'worse spot': s[rng.integers(lo, hi), rng.integers(K)] = 1/c
    if kind == 'thin bridge': i = rng.integers(lo, hi, 2); s[i] = 1/c; s[i, rng.integers(K, size=2)] = 1
    if kind == 'chess at contact': s[a] = np.where(np.add.outer(np.arange(4*K), np.arange(K)) % 2, 1, c)
    return s
if __name__ == '__main__':
    t0 = time.time(); place = lambda: rng.integers(-2*K, 2*K+1)/K
    print('even sheet, v on two grids (exact 1): %.6f %.6f' % tuple(vdp(*solve(np.ones((2*H*K, K)), .5, -.5, n)[:2]) for n in (4, 8)))
    print('PAIRED TEST. slack = distance of ln v to the nearer bound, on two grids; below 0 = violation')
    for kind in ('mixed', 'two values', 'better spot', 'worse spot', 'thin bridge', 'chess at contact'):
        low = []
        for _ in range(25):
            c = 10**rng.uniform(.5, 5); s = sheet(kind, c); x2, x4 = place(), place(); r = ratio(s, x2, x4, 3)
            low.append((min(np.log(r/s.min()), np.log(s.max()/r)), s, x2, x4))
        low.sort(key=lambda z: z[0]); sl = lambda z, n: (lambda r: min(np.log(r/z[1].min()), np.log(z[1].max()/r)))(ratio(z[1], z[2], z[3], n))
        bad = [z for z in low if z[0] < 0]; fine = [sl(z, 8) for z in bad]
        print('  %-17s 25 sheets, below 0: %d, of these still below 0 on the finer grid: %d   three least %s -> finer %s' % (kind, len(bad), sum(f < 0 for f in fine), ' '.join('%+.1e' % z[0] for z in low[:3]), ' '.join('%+.1e' % sl(z, 8) for z in low[:3])), flush=True)
        for z, f in zip(bad, fine):
            if f < 0: print('      grids 3, 8, 16, 24: %+.1e %+.1e %+.1e %+.1e' % (z[0], f, sl(z, 16), sl(z, 24)))
    print('STEP 4 AND 5 with rough T on the strip, contrast 1e3')
    far = {4: 0., 8: 0.}; keepT = []; err = 0; stat = {4: [0, 0, 0.], 8: [0, 0, 0.]}
    for k in range(10):
        T = np.ones((2*H*K, K)); T[(H-2)*K:(H+2)*K] = 10**rng.uniform(-1.5, 1.5, (4*K, K)); one = np.ones_like(T); x2, x4 = place(), place(); keepT.append((T, x2, x4))
        for n in stat:
            a = solve(one, x2, x4, n, T); b = solve(one, x2, x4, n)
            line = -2*np.sum(np.kron(T-1, np.ones((n, n))).ravel()*np.einsum('ni,ij,nj->n', a[4][a[7]], B, b[5][a[7]]))
            err = max(err, abs(a[0]+a[1]-b[0]-b[1]-line)/abs(line)); c = slice((H-2)*K*n, (H+2)*K*n)
            for f, X, Y in ((a[2], (x4+H)*K*n, 0), (a[3], (x2+H)*K*n, K*n)):
                i, j = np.nonzero(f[c] < 0)
                if len(i): far[n] = max(far[n], np.hypot(i+c.start+.5-X, j+.5-Y).max())
            for f in (a[2][c], a[3][c]): stat[n][0] += np.sum(f < 0); stat[n][1] += f.size; stat[n][2] = min(stat[n][2], f.min()/np.median(f))
        if k == 0: print('  D kept: %.10f %.10f' % (a[0]-a[1], b[0]-b[1]))
    print('  exact line, largest relative error %.1e' % err)
    for n in stat: print('  grid %d: cells with p_w or q_w below 0: %d of %d, worst value / median %.1e, farthest from its own contact: %.1f cells' % (n, *stat[n], far[n]))
    neg = tot = 0
    for T, x2, x4 in keepT:
        a = solve(np.ones_like(T), x2, x4, 8, T, True); c = slice((H-2)*K*8, (H+2)*K*8); neg += np.sum(a[2][c] < 0)+np.sum(a[3][c] < 0); tot += 2*a[2][c].size
    print('  lumped elements, grid 8, same sheets: below 0: %d of %d' % (neg, tot))
    print('CLAIM "in an uneven sheet a better spot can lower v": raise one block tenfold'); down = []
    for _ in range(40):
        s = sheet('two values', 100.); x2, x4 = place(), place(); s2 = s.copy(); s2[rng.integers((H-2)*K, (H+2)*K), rng.integers(K)] *= 10
        down.append((np.log(ratio(s2, x2, x4, 3)/ratio(s, x2, x4, 3)), s, s2, x2, x4))
    d, s, s2, x2, x4 = min(down, key=lambda z: z[0])
    print('  v fell in %d of 40; strongest: change of ln v %+.2e, finer grid %+.2e' % (sum(z[0] < 0 for z in down), d, np.log(ratio(s2, x2, x4, 8)/ratio(s, x2, x4, 8))))
    print('time %.0f s' % (time.time()-t0))

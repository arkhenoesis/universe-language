"""Part S of clm-qd9bwk8k: is noise with Kraus operators in the commutant always
a mixture of chance phases, one per sector?  Own code, invented cases only.
A channel with Kraus operators in span{P_q} multiplies block (q,r) by G[q,r];
G is positive with ones on the diagonal.  Chance phases: G is an average of z z^dag, |z_q|=1."""
import numpy as np, itertools
rng = np.random.default_rng(18)
s = 1/np.sqrt(2)

print("1. THE EXAMPLE: four sectors, hidden qubit states 0, 1, +, +i")
v = np.array([[1,0],[0,1],[s,s],[s,1j*s]])          # rows v_q
G = v @ v.conj().T                                   # G[q,r] = <v_r|v_q>
K = [np.diag(v[:,m]) for m in range(2)]              # Kraus operators, sums of P_q
print("  sum K^dag K = 1:", np.allclose(sum(k.conj().T@k for k in K), np.eye(4)))
def ch(r, Ks): return sum(k@r@k.conj().T for k in Ks)
def rstate(d):
    x = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); r = x@x.conj().T; return r/np.trace(r)
worst = 0
dims = [1,2,1,3]; lab = np.repeat(range(4), dims); n = len(lab)   # sectors of unequal size
KB = [np.diag(v[lab,m]) for m in range(2)]
for _ in range(200):
    r = rstate(n); a = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); a = a*(lab[:,None]==lab)
    worst = max(worst, abs(np.trace(a@ch(r,KB))-np.trace(a@r)))
print("  invisible to every block observable, sectors 1,2,1,3: worst change %.1e" % worst)
print("  rank G:", np.linalg.matrix_rank(G), " eigenvalues", np.round(np.linalg.eigvalsh(G),4))

print("2. HOW FAR from every mixture of chance phases (witness, with a checked upper bound)")
def cmax(W, N):
    """max of z^dag W z over phases, grid N^3 on z_2..z_4 is exact in z_1 (closed form)."""
    t = np.exp(2j*np.pi*np.arange(N)/N)
    z2, z3, z4 = np.meshgrid(t, t, t, indexing="ij")
    Z = [None, z2, z3, z4]
    val = np.trace(W).real + 0*z2.real
    for i in (1,2,3):
        for j in range(i+1,4): val = val + 2*(Z[i].conj()*W[i,j]*Z[j]).real
    val = val + 2*abs(sum(W[0,j]*Z[j] for j in (1,2,3)))
    # each phase lies within pi/N of the grid; the slope in phase i is at most 2*sum_j|W_ij|
    err = np.pi/N*sum(2*sum(abs(W[i,j]) for j in range(4) if j!=i) for i in (1,2,3))
    return val.max(), err
def fw(G, it=3000):
    """nearest mixture: Wolfe's nearest-point method on the points z z^dag - G"""
    k = len(G); iu = np.triu_indices(k,1)
    def pt(z): M = (np.outer(z,z.conj())-G)[iu]; return np.concatenate([M.real, M.imag])
    def back(y):
        D = np.zeros((k,k),complex); m = len(iu[0]); D[iu] = y[:m]+1j*y[m:]; return D+D.conj().T
    S = [pt(np.exp(2j*np.pi*rng.random(k)))]; lam = np.array([1.]); gap = 9
    for _ in range(it):
        y = lam@np.array(S); D = -back(y)            # D = G - M
        if np.linalg.norm(D) < 1e-6: break
        best = None
        for _ in range(30):                          # coordinate ascent on z^dag D z
            z = np.exp(2j*np.pi*rng.random(k)); old = -9
            for _ in range(200):
                for i in range(k):
                    g = D[i]@z
                    if abs(g)>1e-300: z[i] = g/abs(g)
                c = (z.conj()@D@z).real
                if c-old < 1e-14: break
                old = c
            if best is None or c > best[0]: best = (c, z.copy())
        q = pt(best[1]); gap = y@y-y@q
        if gap < 1e-9: break
        S.append(q); lam = np.append(lam, 0.)
        while True:                                  # minor cycles
            A = np.array(S); n = len(S)
            B = np.block([[np.zeros((1,1)), np.ones((1,n))],[np.ones((n,1)), A@A.T]])
            a = np.linalg.lstsq(B, np.append(1., np.zeros(n)), rcond=1e-14)[0][1:]
            if (a > 1e-12).all(): lam = a; break
            bad = a <= 1e-12
            th = min(1., (lam[bad]/np.maximum(lam[bad]-a[bad],1e-300)).min())
            lam = (1-th)*lam+th*a; keep = lam > 1e-12
            if keep.all(): keep[np.argmin(np.where(bad,lam,9))] = False
            S = [s_ for s_,h in zip(S,keep) if h]; lam = lam[keep]/lam[keep].sum()
    y = lam@np.array(S); D = -back(y)
    return np.linalg.norm(D), D, gap
def report(name, G):
    dist, D, gap = fw(G); W = D/np.linalg.norm(D)
    c, err = cmax(W, 160); t = np.trace(W@G).real
    print("  %-22s distance to nearest mixture %.4f; witness: example %.4f, mixtures at most %.4f + %.4f (grid)"
          % (name, dist, t, c, err))
    return W
report("0,1,+,+i", G)
a = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]          # tetrahedron on the Bloch ball
tet = []
for x,y,zz in np.array(a)/np.sqrt(3): tet.append([np.sqrt((1+zz)/2), (x+1j*y)/np.sqrt(2*(1+zz))])
tet = np.array(tet); GT = tet@tet.conj().T
report("tetrahedron", GT)
print("  control, planted mixture:", "%.1e" % fw(sum(np.outer(z,z.conj()) for z in np.exp(2j*np.pi*rng.random((5,4))))/5)[0])

print("3. RANDOM NOISE IN THE COMMUTANT: share that is no mixture")
print("   (counted only if distance minus the remaining gap of the search is above 1e-3)")
for k in (2,3,4,5,6):
    for r in (2,3):
        N = 10; out = 0; mx = 0
        for _ in range(N):
            x = rng.normal(size=(k,r))+1j*rng.normal(size=(k,r)); x /= np.linalg.norm(x,axis=1)[:,None]
            d, D, gap = fw(x@x.conj().T, 60 if k>3 else 1500)
            low = d-2*gap/d if d>1e-6 else 0.        # both off-diagonal halves count in d
            out += low>1e-3; mx = max(mx,d)
        print("  sectors %d, Kraus rank %d: %2d of %d, largest distance %.4f" % (k,r,out,N,mx), flush=True)

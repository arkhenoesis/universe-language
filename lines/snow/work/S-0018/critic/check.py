"""Critic's own check of S-0018.  Invented cases only.  Needs numpy, scipy."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(5)
c = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
dag = lambda a: a.conj().T
def channel(n, r):
    q, _ = np.linalg.qr(c(n*r, n)); return q.reshape(r, n, n)
heis = lambda L, a: sum(dag(l)@a@l for l in L)

print("1. The example against dice, by a route of its own")
s = 2**-.5
v = np.array([[1,0],[0,1],[s,s],[s,1j*s]]); G = v@dag(v)
w, U = np.linalg.eigh(G); N = U[:,:2]@dag(U[:,:2])       # N kills G
f = lambda t: (lambda z: (z.conj()@N@z).real)(np.exp(1j*np.r_[0, t]))
low = min(minimize(f, rng.uniform(0, 2*np.pi, 3)).fun for _ in range(300))
print("  tr(N G) = %.1e; least z*Nz over phase lists (300 starts) = %.4f" % (abs(np.trace(N@G)), low))

print("2. Identity: sum [L,a]*[L,a] = P(a*a) - a*P(a) - P(a*)a + a*a, any channel, any a")
bad = 0
for _ in range(300):
    n, r = rng.integers(2, 6), rng.integers(1, 5); L = channel(n, r); a = c(n, n)
    lhs = sum(dag(l@a-a@l)@(l@a-a@l) for l in L)
    rhs = heis(L, dag(a)@a)-dag(a)@heis(L, a)-heis(L, dag(a))@a+dag(a)@a
    bad = max(bad, np.linalg.norm(lhs-rhs)/np.linalg.norm(rhs))
print("  worst relative error %.1e" % bad)

print("3. Channels that fix a set, found by projections; do they commute with it?")
def fixed(S, n, it=4000):
    """Choi matrix J[(i,k),(j,l)] with P(a)_{ij} = sum J[(i,k),(j,l)] a_kl; start at random"""
    S = [np.eye(n)]+S
    M = np.array([a.reshape(-1) for a in S]); pinv = np.linalg.pinv(M)
    T = np.array([a.reshape(-1) for a in S])
    def aff(J):
        R = J.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n, n*n)       # R @ vec(a) = vec P(a)
        R = R-(R@M.T-T.T)@pinv.T
        return R.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n, n*n)
    def psd(J):
        J = (J+dag(J))/2; w, V = np.linalg.eigh(J); return (V*np.maximum(w, 0))@dag(V)
    x = c(n*n, n*n); x = x@dag(x)/n; p = q = 0*x
    for _ in range(it):
        y = aff(x+p); p = x+p-y; x = psd(y+q); q = y+q-x
    w, V = np.linalg.eigh(x)
    K = [np.sqrt(w[i])*dag(V[:,i].reshape(n,n)) for i in range(n*n) if w[i] > 1e-7]
    return K, max(np.linalg.norm(heis(K, a)-a) for a in S)
def E(n,i,j): e = np.zeros((n,n), complex); e[i,j] = 1; return e
def alg(bl):
    n = sum(d*m for d,m in bl); g = []; o = 0
    for d,m in bl:
        for i in range(d):
            for j in range(d):
                x = np.zeros((n,n), complex); x[o:o+d*m,o:o+d*m] = np.kron(E(d,i,j), np.eye(m)); g.append(x)
        o += d*m
    return n, g
X = E(2,0,1)+E(2,1,0); Z = E(2,0,0)-E(2,1,1)
cases = [("algebra "+str(b),)+alg(b) for b in ([(1,1)]*4, [(2,1),(1,1)], [(2,2)], [(1,2),(1,1)], [(1,2),(2,1)])]
cases += [("system 1,Z3 (qutrit)", 3, [np.diag([1.,0,-1]).astype(complex)]), ("system 1,X,Z (qubit)", 2, [X, Z])]
for name, n, S in cases:
    d = k = i = 0
    for _ in range(3):
        K, e = fixed(S, n); d = max(d, e)
        k = max(k, max(np.linalg.norm(l@a-a@l) for l in K for a in S))
        i = max(i, max(np.linalg.norm(l-np.trace(l)/n*np.eye(n)) for l in K))
    print("  %-34s leaves the set within %.0e, commutator %.0e, distance from doing nothing %.2f" % (name, d, k, i))

print("4. Sectors with copies: two sectors, each 2 copies; noise acts on the copies only")
n, S = alg([(2,2),(1,2)])
g = .6; D = [np.diag([1, np.sqrt(1-g)]), np.sqrt(g)*E(2,0,1)]
L = [np.block([[np.kron(np.eye(2), d), np.zeros((4,2))], [np.zeros((2,4)), d]]) for d in D]
print("  keeps trace %s, invisible %s, Kraus in commutant %s" % (np.allclose(sum(dag(l)@l for l in L), np.eye(n)),
      all(np.allclose(heis(L,a), a) for a in S), all(np.allclose(l@a, a@l) for l in L for a in S)))
print("  moves the unit table (size 6) by %.2f; a chance unitary moves it by 0" % np.linalg.norm(sum(l@dag(l) for l in L)-np.eye(n)))

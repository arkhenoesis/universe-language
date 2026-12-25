"""Parts M, U, O and the two conditions of clm-qd9bwk8k.  Own code, invented cases only."""
import numpy as np, sympy as sp
rng = np.random.default_rng(81)
def ru(n):
    q,r = np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); return q*(np.diag(r)/abs(np.diag(r)))
print("0. EXACT CHECK of the hand proof for part S (sympy)")
s = 1/sp.sqrt(2); v = [sp.Matrix([1,0]),sp.Matrix([0,1]),sp.Matrix([s,s]),sp.Matrix([s,sp.I*s])]
B = sp.Matrix([[ (w*w.H)[i,j] for i in range(2) for j in range(2)] for w in v])
print("  the four projectors span all 2x2 tables, rank:", B.rank(), "(so |<v_q|x>|=1 for all q forces x x^dag = 1, impossible)")

print("1. MAIN PART, search for a violation: only-if direction")
# algebras sum_i M_d x 1_m; look for near-invisible channels with large commutator
def alg(blocks):
    n = sum(d*m for d,m in blocks); gens=[]; o=0
    for d,m in blocks:
        for i in range(d):
            for j in range(d):
                e = np.zeros((d,d)); e[i,j]=1; g=np.zeros((n,n),complex)
                g[o:o+d*m,o:o+d*m]=np.kron(e,np.eye(m)); gens.append(g)
        o += d*m
    return n, gens
from scipy.optimize import minimize
for blocks in ([(2,1)],[(1,1),(1,1),(1,1)],[(2,2)],[(1,2),(2,1)],[(1,1),(2,1),(1,1)]):
    n, gens = alg(blocks); U = ru(n); gens=[U@g@U.conj().T for g in gens]; r=3
    def split(x):
        X = (x[:r*n*n]+1j*x[r*n*n:]).reshape(r*n,n)
        w,V = np.linalg.eigh(X.conj().T@X); W = X@(V/np.sqrt(w))@V.conj().T
        return W.reshape(r,n,n)
    def defect(L): return sum(np.linalg.norm(sum(l.conj().T@a@l for l in L)-a)**2 for a in gens)
    def comm(L): return sum(np.linalg.norm(l@a-a@l)**2 for l in L for a in gens)
    best = 9
    for _ in range(3):     # smallest defect at commutator size about 1
        f = lambda x: (lambda L: defect(L)+(comm(L)-1)**2)(split(x))
        best = min(best, minimize(f, rng.normal(size=2*r*n*n), method="L-BFGS-B", options=dict(maxiter=300)).fun)
    print("  blocks (size, copies) %-26s smallest defect^2 with commutator^2 near 1: %.3f" % (blocks, best))

print("2. OPERATOR SYSTEMS: does the criterion always fail there?")
s0 = 2**-.5
# their map: Psi*(a) = diag(a00,(a00+a22)/2,a22)
E = lambda i,j: np.outer(np.eye(3)[i],np.eye(3)[j])
K = [E(0,0), s0*E(0,1), s0*E(2,1), E(2,2)]; Z = np.diag([1.,0,-1])
P = lambda a: sum(k.conj().T@a@k for k in K)
print("  their qutrit case: keeps 1 and Z3:", np.allclose(P(np.eye(3)),np.eye(3)) and np.allclose(P(Z),Z),
      "; commutator %.4f" % max(np.linalg.norm(k@Z-Z@k) for k in K))
# span{1,X,Z} on a qubit: no algebra.  Map fixing 1,X,Z sends Y to p1+aX+lY+cZ. Search all such maps.
X2=np.array([[0,1],[1,0]],complex); Y2=np.array([[0,-1j],[1j,0]]); Z2=np.diag([1.,-1]).astype(complex)
ok=[]
for _ in range(200000):
    y=rng.normal(size=4)*rng.choice([1e-3,1e-2,.1,1]); y[2]+=1
    img=[np.eye(2),X2,y[0]*np.eye(2)+y[1]*X2+y[2]*Y2+y[3]*Z2,Z2]
    C=sum(np.kron(b.T,i) for b,i in zip([np.eye(2),X2,Y2,Z2],img))/2
    if np.linalg.eigvalsh(C)[0]>-1e-9: ok.append(np.linalg.norm(y-[0,0,1,0]))
print("  span{1,X,Z} on a qubit: of 200000 maps that fix it, valid channels other than identity:", len(ok))
C=lambda y: sum(np.kron(b.T,i) for b,i in zip([np.eye(2),X2,Y2,Z2],[np.eye(2),X2,y[0]*np.eye(2)+y[1]*X2+y[2]*Y2+y[3]*Z2,Z2]))/2
print("  control, identity itself is valid: least eigenvalue %.1e" % np.linalg.eigvalsh(C([0,0,1,0]))[0])

print("3. ONE INTERVAL: sectors 1+1, V = Hadamard, noise = full dephasing (in the commutant)")
H=np.array([[1,1],[1,-1]])/2**.5; F=lambda r: np.diag(np.diag(H@r@H)); r=np.diag([1.,0])
print("  chance of sector 1 after one step: %.2f with noise, %.2f without" % (F(r)[0,0],(H@r@H)[0,0]))
print("  after two steps:                  %.2f with noise, %.2f without" % (F(F(r))[0,0],(H@H@r@H@H)[0,0]))

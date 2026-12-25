"""Plain floating-point test of the finished X on concrete matrices, with the definitions of the paper (no word algebra).
Reads only the 13 coefficients of X. Checks: both operator inequalities, sum_h <X_h> = 0 for real product states, and a complex control."""
import json,itertools,numpy as np
c=json.load(open('cert_acc.json'))['X']; from fractions import Fraction as F
q=6**.5; X={w:float(F(a))+float(F(b))*q for w,(a,b) in c.items()}
P=list(itertools.permutations(range(3))); sg=[round(np.linalg.det(np.eye(3)[list(p)])) for p in P]
def letters(A,C,h,s,b): return [(-1)**((i==b-1)+(b==0))*s*np.kron(A[h[i]],C[i]) for i in range(3)]
def evalX(L):
    n=len(L[0]);R=np.zeros((n,n),L[0].dtype)
    for w,x in X.items():
        for p in P:
            M=np.eye(n)
            for ch in w: M=M@L[p[int(ch)]]
            R=R+x*M
    return R
def rnd(d,rng,cx=False):
    G=rng.normal(size=(d,d))+(1j*rng.normal(size=(d,d)) if cx else 0)
    U=np.linalg.qr(G)[0]; k=rng.integers(1,d) if d>1 else rng.integers(0,2); D=np.diag([1.]*k+[-1.]*(d-k)); return U@D@U.conj().T
def state(d,rng,cx=False):
    G=rng.normal(size=(d,d))+(1j*rng.normal(size=(d,d)) if cx else 0); r=G@G.conj().T; return r/np.trace(r).real
rng=np.random.default_rng(1); m1=m2=9; z=0; ind=0
def test(A,C,ra,rc):
    global m1,m2,ind
    tot=0
    for h,s in zip(P,sg):
        X0=evalX(letters(A,C,h,s,0))
        for b in range(4):
            L=letters(A,C,h,s,b); Xb=evalX(L); ind=max(ind,abs(Xb-X0).max())
            m1=min(m1,np.linalg.eigvalsh(q*np.eye(len(X0))+Xb-sum(L))[0])
        m2=min(m2,np.linalg.eigvalsh((3-q)*np.eye(len(X0))+X0)[0]); tot+=np.trace(np.kron(ra,rc)@X0).real
    return tot
for t in range(150):
    d,e=rng.integers(1,6,2); z=max(z,abs(test([rnd(d,rng) for _ in range(3)],[rnd(e,rng) for _ in range(3)],state(d,rng),state(e,rng))))
print('real models: least eigenvalue accepted %.3e, failed %.3e; largest |sum_h <X_h>| %.1e; X depends on b by %.1e'%(m1,m2,z,ind))
# near the extreme classical points
for t in range(100):
    A=[];C=[]
    for i in range(3):
        for T in (A,C):
            a=rng.normal()*.15; T.append(rng.choice([-1,1])*np.array([[np.cos(a),np.sin(a)],[np.sin(a),-np.cos(a)]]))
    test(A,C,np.eye(2)/2,np.eye(2)/2)
print('with nearly commuting ones: %.3e %.3e'%(m1,m2))
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
print('control, complex Pauli model: sum_h <X_h> = %.4f (not 0, as it must be; inequalities still: %.3e %.3e)'%(test(s,s,np.eye(2)/2,np.eye(2)/2),m1,m2))
zz=max(abs(test([rnd(3,rng,1) for _ in range(3)],[rnd(3,rng,1) for _ in range(3)],state(3,rng,1),state(3,rng,1))) for _ in range(10)); print('control, random complex models: largest |sum_h <X_h>| %.2e'%zz)

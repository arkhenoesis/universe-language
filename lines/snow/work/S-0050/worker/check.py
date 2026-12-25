"""Own checks for sections 8-10 (standard library + numpy). Single core, seconds."""
import numpy as np
from math import comb
rng=np.random.default_rng(1)
# 1. rank r = dim Herm_n(F) - 1 : counted from the table, then tested for power of 2
def dimH(n,d): return n + d*(n*(n-1)//2)
pow2=lambda k:k>0 and k&(k-1)==0
hits=[(n,d,dimH(n,d)-1) for d in(1,2,4,8) for n in range(2,200001) if pow2(dimH(n,d)-1)]
print("1. r = power of 2, n=2..200000, d=1,2,4,8 :",hits)
print("   smallest r for n>=4, d=1,2,4:",min(dimH(n,d)-1 for d in(1,2,4) for n in range(4,50)))
assert all(dimH(n,d)-1==(n-1)*(2+d*n)//2 and (n-1)*(2+d*n)%2==0 for d in(1,2,4) for n in range(2,3000))
# 2. Adem: Sq^r = (sum of products) iff some 0<a<r: a<2b, a+b=r, C(b-1,a) odd
def decomposable(r): return any(comb(r-a-1,a)%2 for a in range(1,r) if a<2*(r-a) and r-a-1>=a)
bad=[r for r in range(1,600) if decomposable(r)==pow2(r)]
print("2. Adem: r<600 where 'decomposable <=> no power of 2' fails:",bad)
# 3. quaternions as 2x2 complex tables
I=np.eye(2,dtype=complex); qi=np.array([[1j,0],[0,-1j]]); qj=np.array([[0,1],[-1,0]],dtype=complex); qk=qi@qj
units={1:[np.eye(1,dtype=complex)],2:[np.eye(1,dtype=complex),1j*np.eye(1)],4:[I,qi,qj,qk]}
def vec(n,d):
    u=units[d]; v=np.vstack([sum(rng.normal()*e for e in u) for _ in range(n)])
    return v/np.sqrt(np.trace(v.conj().T@v).real/u[0].shape[0])
def flat(p): return np.concatenate([p.real.ravel(),p.imag.ravel()])
for d in(1,2,4):
  for n in(3,4,5):
    D=dimH(n,d); M=np.array([flat((lambda v:v@v.conj().T)(vec(n,d))) for _ in range(D+15)])
    print(f"3. span of rank-one tables d={d} n={n}: {np.linalg.matrix_rank(M,tol=1e-8)} expected {D}")
# 4. skew form over H, conj(x) i x + conj(y) i y, has a zero vector: x=1,y=j
print("4. skew-Hermitian form over H at (1,j):",np.abs(I.conj().T@qi@I+qj.conj().T@qi@qj).max())
# 5. Gleason for signed continuous functions: is the space of frame functions of degree<=4 (even) on R^3
#    just the quadratic forms?  (degree 4 even polynomials on the sphere: dim 15)
mon=[(a,b,4-a-b) for a in range(5) for b in range(5-a)]
ev=lambda v:np.array([v[0]**a*v[1]**b*v[2]**c for a,b,c in mon])
rows=[]
F0=sum(ev(e) for e in np.eye(3))
for _ in range(200):
    q,_r=np.linalg.qr(rng.normal(size=(3,3))); rows.append(sum(ev(q[:,i]) for i in range(3))-F0)
print("5. frame functions of degree <=4 on R^3: dimension",15-np.linalg.matrix_rank(np.array(rows),tol=1e-8),"(quadratic forms: 6)")
# 6. section 10: quantum bound 4 sqrt t for two states with <w|f|w> >= 1-t ; third condition
worst=0;worst3=0
for _ in range(20000):
    n=rng.integers(2,5); t=rng.uniform(0,1)**3
    def near(w):
        a=np.sqrt(1-t*rng.uniform()); z=rng.normal(size=n)+1j*rng.normal(size=n); z-=w*(w.conj()@z); z/=np.linalg.norm(z)
        return a*w+np.sqrt(1-a*a)*z*np.exp(1j*rng.uniform(0,6.28))
    w=np.zeros(n,complex); w[0]=1; f,g=near(w),near(w)
    tn=np.abs(np.linalg.eigvalsh(np.outer(f,f.conj())-np.outer(g,g.conj()))).sum(); worst=max(worst,tn/np.sqrt(t))
print("6. largest ||f-g||/sqrt t seen:",round(worst,3),"(allowed 4)")

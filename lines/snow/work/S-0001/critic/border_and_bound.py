"""Critic 2. (1) Where is the border for random items? (2) attack on 1 - top(whole) >= Q(v) with other states than
the climbing test: weak mixtures of near-product states, GHZ-like and classical wholes, 2 to 4 parts, up to 5 levels."""
import numpy as np, time
t0=time.time(); rng=np.random.default_rng(20261225)
for p in ((.5,.5),(.4,.4,.2),(.5,.25,.25),(.45,.45,.1),(.55,.25,.2)):
    line=[]
    s=np.zeros(3000,int); r=np.zeros(3000,int); big=np.zeros(3000,int)
    for t in range(1,6401):
        k=rng.choice(len(p),size=3000,p=p); same=(k==s)|(r==0); s=np.where(r==0,k,s); r=np.where(same,r+1,r-1); big=np.maximum(big,r)
        if t in (400,1600,6400): line.append((round(float(r.mean()),2),round(float(big.mean()),1)))
    print("shares",p,"(mean rest, mean of the largest rest so far) after 400, 1600, 6400:",line)
def v_of(rho,dims):
    n=len(dims); R=rho.reshape(dims*2); out=[]
    for i in range(n):
        a=list(range(n)); b=list(range(n)); b[i]=n
        out.append(1-np.linalg.eigvalsh(np.einsum(R,a+b,[i,n]))[-1])
    return np.array(out)
def ket(d): x=rng.normal(size=d)+1j*rng.normal(size=d); return x/np.linalg.norm(x)
worst=9; pos=0; N=0
while time.time()-t0<45:
    dims=tuple(int(x) for x in rng.integers(2,6,size=rng.integers(2,5)))
    D=int(np.prod(dims))
    if D>120: continue
    N+=1; kind=rng.integers(4); rho=np.zeros((D,D),complex); w=rng.dirichlet(np.ones(rng.integers(1,5))*rng.choice([.05,.3,2]))
    for q in w:
        if kind==0: psi=ket(D)
        else:
            psi=np.zeros(D,complex)
            for j in range(rng.integers(1,4)):
                f=np.ones(1)
                for d in dims:
                    f=np.kron(f, np.eye(d)[rng.integers(d)] if kind<3 else np.eye(d)[0]+rng.choice([.05,.5])*ket(d))
                psi=psi+rng.choice([.1,.5,1])*f
            psi/=np.linalg.norm(psi)
        rho+=q*np.outer(psi,psi.conj())
    v=v_of(rho,dims); g=1-np.linalg.eigvalsh(rho)[-1]; Q=max(0,2*v.max()-v.sum()); pos+=Q>1e-6; worst=min(worst,g-Q)
print("bound: states",N,"with a rest above zero",pos,"smallest (g - Q)",f"{worst:.1e}")

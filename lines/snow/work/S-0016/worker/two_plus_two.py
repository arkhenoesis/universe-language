"""Silent push: can the share of "yes" fall in a switch with 2 yes and 2 no places?
Exact tree count (powers of the push) and a numerical search. Seeded."""
import itertools, numpy as np
from scipy.optimize import minimize
def trees(ny, nn):
    """set of (up steps, down steps) in all trees that lead to a yes place / to a no place"""
    n=ny+nn; Y=set(range(ny)); out={'yes':set(),'no':set()}
    for r in range(n):
        others=[i for i in range(n) if i!=r]
        for tgt in itertools.product(range(n),repeat=n-1):
            f=dict(zip(others,tgt))
            if any(a==b for a,b in f.items()): continue
            ok=True
            for i in others:
                s=i;k=0
                while s!=r and k<n: s=f[s];k+=1
                if s!=r: ok=False;break
            if not ok: continue
            u=sum(a not in Y and b in Y for a,b in f.items()); d=sum(a in Y and b not in Y for a,b in f.items())
            out['yes' if r in Y else 'no'].add((u,d))
    return out
for s in [(2,2),(2,3),(3,2),(3,3)]:
    t=trees(*s); print(s,'yes (up,down):',sorted(t['yes']),' no:',sorted(t['no']))
    print('   up-down: smallest for yes',min(u-d for u,d in t['yes']),' largest for no',max(u-d for u,d in t['no']))
def slope(L,ny,nn,split=None):
    n=ny+nn; W=np.exp(L.reshape(n,n)); np.fill_diagonal(W,0)      # W[i,j]: rate i->j
    S=np.zeros((n,n)); th=np.full((ny,nn),.5) if split is None else split
    S[ny:,:ny]=th.T; S[:ny,ny:]=-(1-th)
    A=W.T-np.diag(W.sum(1)); dW=W*S; dA=dW.T-np.diag(dW.sum(1))
    M=A.copy(); M[-1]=1; b=np.zeros(n); b[-1]=1
    p=np.linalg.solve(M,b); c=-dA@p; c[-1]=0; dp=np.linalg.solve(M,c)
    py=p[:ny].sum(); return dp[:ny].sum()/(py*(1-py))             # slope of the log odds
rng=np.random.default_rng(16)
for (ny,nn,sp,starts) in [(2,2,0,60),(2,2,1,60),(2,3,0,60)]:
    n=ny+nn; best=9
    for _ in range(starts):
        k=n*n+(ny*nn if sp else 0)
        f=lambda v:slope(v[:n*n],ny,nn,v[n*n:].reshape(ny,nn) if sp else None)
        r=minimize(f,np.r_[rng.uniform(-5,5,n*n),rng.uniform(0,1,k-n*n)],method='L-BFGS-B',bounds=[(-5,5)]*(n*n)+[(0,1)]*(k-n*n))
        best=min(best,r.fun)
    print(ny,'+',nn,'free split per edge' if sp else 'same split','| smallest slope of log odds found:',round(best,5))

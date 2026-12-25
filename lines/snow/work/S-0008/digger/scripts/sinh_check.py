"""t + L*sinh(d), t = cosh(d): number of positive eigenvalues for random points of the hyperbolic plane, and for L*sinh(d) alone."""
import numpy as np
g=np.random.default_rng(1); worst={}
for run in range(300):
    n=g.integers(3,9); r=g.uniform(0,3,n); a=g.uniform(0,2*np.pi,n)
    t=np.outer(np.cosh(r),np.cosh(r))-np.outer(np.sinh(r),np.sinh(r))*np.cos(a[:,None]-a); np.fill_diagonal(t,1); t=np.maximum(t,1)
    s=np.sqrt(t*t-1)
    for name,M in(("sinh",s),("t+sinh",t+s),("t+100 sinh",t+100*s)):
        D=np.exp(-r); M=M*np.outer(D,D); e=np.linalg.eigvalsh(M); k=int((e>1e-9*e[-1]).sum()); worst[name]=max(worst.get(name,0),k)
print("most positive eigenvalues in 300 random tables:",worst)

# Conjecture K on the exactly solved sheet: half plane, left quarter 1, right quarter s >= 1. L_ij = exp(pi d_ij) up to allowed factors.
# Count the positive eigenvalues of the zero-diagonal matrix. Expected: one. Exact arithmetic with 60 digits (Sturm count by LDL).
import numpy as np
from mpmath import mp,mpf,matrix,log,eigsy
mp.dps=60;r=np.random.default_rng(20261225)
def L(x,y,s):
    if x*y<0:return abs(x-y)**(mpf(4)/(1+s))
    c,k=(s,(s-1)/(s+1)) if x>0 else (mpf(1),(1-s)/(s+1));return (abs(x-y)*abs(x+y)**k)**(2/c)
def count(x,s):
    n=len(x);M=matrix(n,n)
    for i in range(n):
        for j in range(n):
            if i!=j:M[i,j]=L(x[i],x[j],s)
    a=[1/mp.sqrt(max(M[i,j] for j in range(n))) for i in range(n)]
    for i in range(n):
        for j in range(n):M[i,j]*=a[i]*a[j]
    e=sorted([v for v in eigsy(M,eigvals_only=True)],reverse=True);return sum(v>mpf(10)**-45 for v in e),e[1]
for s in("1","1.05","2","10","1000","0.95","0.6","0.3"):
    out=[]
    for n in(4,5,6,9):
        c=[]
        for _ in range(40):
            x=[mpf(float(v)) for v in r.choice([-1,1],n)*10**r.uniform(-1.5,1.5,n)] if r.random()<.5 else [mpf(float(v)) for v in r.normal(0,1,n)]
            c.append(count(x,mpf(s))[0])
        out.append("n=%d: %s"%(n,dict(zip(*[a.tolist() for a in np.unique(c,return_counts=True)]))))
    print("s=%-5s positive eigenvalues (how often) "%s," ".join(out),flush=True)

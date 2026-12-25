"""Own repeat of the critic's cases in S-0032 (no code shared)."""
from math import log
from itertools import product
import numpy as np
from scipy.linalg import expm
# 1. A switch with two ways. The record depends only on the joined rates u = sum of ways up, d = sum of ways down.
A=(1.,1.);B=(3.,1.); u=A[0]+B[0]; d=A[1]+B[1]; p0=d/(u+d); p1=u/(u+d)
JA=p0*A[0]-p1*A[1]; JB=p0*B[0]-p1*B[1]
print("one hidden state: chances %.3f %.3f, flows by way %.3f %.3f, heat %.3f per time; joined net flow %.1e -> no arrow"%(p0,p1,JA,JB,JA*log(A[0]/A[1])+JB*log(B[0]/B[1]),p0*u-p1*d))
# two hidden states: joined machine in balance, products u*d = 8 and 1 differ
U=np.array([4.,1.]);D=np.array([2.,1.]); P=np.array([[1/6,1/3],[1/4,1/4]]); a=.1  # P[h,x]; hidden flip flow a for each x
F=np.zeros((2,2,2))   # F[x][h->g]
for x in (0,1): F[x]=[[0,a/P[0,x]],[a/P[1,x],0]]
Q=[F[0]-np.diag(F[0].sum(1)+U),F[1]-np.diag(F[1].sum(1)+D)]; K=[np.diag(U),np.diag(D)]
rng=np.random.default_rng(3); worst=0
for _ in range(400):
    n=rng.integers(2,6); t=rng.exponential(.5,n); x=int(rng.integers(2))
    def dens(ts,x):
        v=P[:,x].copy()
        for i,s in enumerate(ts):
            v=v@expm(Q[x]*s)
            if i<len(ts)-1: v=v@K[x]; x=1-x
        return v.sum(),x
    f,e=dens(t,x); b,_=dens(t[::-1],e); worst=max(worst,abs(f/b-1))
print("two hidden states, products 8 and 1: largest forward/backward difference in 400 records %.1e; heat of the two ways in state 1: %.3f"%(worst,(P[0,0]*3-P[0,1]*1)*log(3)))
# 2.-4. rules for signs, sizes up to 4
Z=('0',0); V=[Z]+[(k,s) for k in 'ABC' for s in range(1,5)]
def larger(x,y):   # the larger keeps the difference
    if x==Z: return y
    if y==Z: return x
    if x[0]==y[0]: return (x[0],x[1]+y[1])
    return Z if x[1]==y[1] else (x[0],x[1]-y[1]) if x[1]>y[1] else (y[0],y[1]-x[1])
def swallow(x,y):  # A and B as plus and minus, C swallows both
    if (x[0]=='C')!=(y[0]=='C'): return x if x[0]=='C' else y
    return larger(x,y)
for n,r in (("larger keeps the difference",larger),("C swallows plus and minus",swallow)):
    bad=[(x,y,z) for x,y,z in product(V,V,V) if r(r(x,y),z)!=r(x,r(y,z))]
    print("%-28s: free grouping broken in %d of %d triples; first %s; kinds that can cancel: %s"%(n,len(bad),len(V)**3,bad[:1],sorted({x[0] for x in V[1:] for y in V[1:] if r(x,y)==Z})))

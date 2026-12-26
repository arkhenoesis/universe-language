"""The three-state machine of arXiv:2609.14623 (law P_q) against our condition 'all products up*down differ'.
States: R (switch off), A, B (switch on). R->A 1, R->B q, A->R q, B->R 1, A->B 1, B->A q.
Reads: (1) heat, (2) silence in time direction, (3) sign of the weights of the stay times,
(4) where it sits in our class: two off-states (A,0),(B,0) that swap very fast (speed k), switch never jumps with a hidden flip.
"""
import numpy as np, itertools
from scipy.linalg import expm, null_space
def gen(n,r):
    Q=np.zeros((n,n))
    for (i,j),x in r.items(): Q[i,j]=x
    return Q-np.diag(Q.sum(1))
def rest(Q):
    p=null_space(Q.T)[:,0]; return p/p.sum()
def heat(Q):
    p=rest(Q);n=len(p)
    return sum((p[i]*Q[i,j]-p[j]*Q[j,i])*np.log(p[i]*Q[i,j]/(p[j]*Q[j,i])) for i in range(n) for j in range(i) if Q[i,j]>0)
def arrow(Q,x,seed=1,rows=60,L=6):
    """largest |log ratio| of densities of a row of stays read forwards and backwards"""
    rng=np.random.default_rng(seed);x=np.array(x);p=rest(Q);w=0
    I=[np.flatnonzero(x==0),np.flatnonzero(x==1)]
    E=[Q[np.ix_(I[s],I[s])] for s in(0,1)]; J=[Q[np.ix_(I[s],I[1-s])] for s in(0,1)]
    def dens(s,t):
        v=p[I[1-s]]@J[1-s]
        for a in t: v=v@expm(E[s]*a)@J[s]; s=1-s
        return v.sum()
    for _ in range(rows):
        t=rng.exponential(1,L);s=rng.integers(2);last=(s+L-1)%2
        w=max(w,abs(np.log(dens(s,t)/dens(last,t[::-1]))))
    return w
def three(q): return gen(3,{(0,1):1,(0,2):q,(1,0):q,(2,0):1,(1,2):1,(2,1):q})
for q in(0.05,0.3,0.7):
    Q=three(q); S=Q[1:,1:]; a=np.array([1,q])/(1+q); t=-S.sum(1)
    lam,V=np.linalg.eig(S); c=(a@V)*(np.linalg.solve(V,t))          # density = sum c exp(lam t)
    print(f"q={q}: heat {heat(Q):.6f}, (1-q)log(1/q) = {(1-q)*np.log(1/q):.6f}; arrow {arrow(Q,[0,1,1]):.1e}; weights/rate {np.round(c/-lam,4)}")
print("\nIn our class: states (A,0),(B,0),(A,1),(B,1); share of A among the off-states = m; swap speed k; q=0.3")
q=0.3
for m in(0.5,0.3):
    uA,uB=1/m,q/(1-m)
    for k in(1,10,100,1000):
        Q=gen(4,{(0,2):uA,(1,3):uB,(2,0):q,(3,1):1,(0,1):k*(1-m),(1,0):k*m,(2,3):1,(3,2):q})
        print(f" m={m} products {uA*q:.3f} {uB*1:.3f}  k={k:5d}  heat {heat(Q):.4f}  arrow {arrow(Q,[0,0,1,1]):.1e}")

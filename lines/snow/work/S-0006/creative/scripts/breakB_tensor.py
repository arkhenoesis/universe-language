# Sheets with a direction: diagonal tensors (ax along x, ay along y) in every cell. Claim: only sqrt(ax*ay) counts.
import numpy as np
from sheet import *
r=np.random.default_rng(20261225)
def solve(S,a,b,C):
    n=S.n;H=np.zeros((n+1,n));H[:-1]+=a/2;H[1:]+=a/2;V=np.zeros((n,n+1));V[:,:-1]+=b/2;V[:,1:]+=b/2;g=np.r_[H.ravel(),V.ravel()];M=(n+1)**2
    W=sp.coo_matrix((g,(S.i,S.j)),(M,M)).tocsr();W=W+W.T;lu=sl.splu((sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()[1:,1:])
    B=np.zeros((M,4));B[C,range(4)]=1;U=np.zeros((M,4));U[1:]=lu.solve(B[1:]);G=U[C];d=lambda i,j:G[i,i]+G[j,j]-2*G[i,j]
    S1=d(0,2)+d(1,3);return value(S1-d(0,1)-d(2,3),S1-d(1,2)-d(3,0))
for name,f in(("sqrt(ax ay)=1, ax/ay random up to 100",lambda:(np.ones((8,8)),r.uniform(-1.15,1.15,(8,8)))),("sqrt(ax ay) in [1,5], ax/ay up to 100",lambda:(np.exp(r.uniform(0,np.log(5),(8,8))),r.uniform(-1.15,1.15,(8,8))))):
    out=[]
    for _ in range(12):
        m,k=f();q=np.sort(r.choice(32,4,replace=False))/8;v=[]
        for n in(48,96,192):S=Sheet(n);o=np.ones((n//8,)*2);v.append(solve(S,np.kron(m*np.exp(2*k),o),np.kron(m/np.exp(2*k),o),[S.node(t) for t in q]))
        out.append(v)
    out=np.array(out);print(name,"| grids 48,96,192: least",out.min(0).round(4),"most",out.max(0).round(4))

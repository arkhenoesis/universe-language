"""Directed search (differential evolution) for a wrong sign. usage: hunt.py N kind seed ; kind = point | length | log.
Score = (D * sign(p-r)) / (|cov1|+|cov2|) ; negative = counterexample."""
import numpy as np, sys
from scipy.optimize import differential_evolution, minimize
from scipy.linalg import expm
from pointwise import model, stat
def L(A):
    w,V=np.linalg.eig(-A); return np.real(V@np.diag(np.log(w.astype(complex)))@np.linalg.inv(V))
def parts(g,R,r,G,p,kind,t=0,u=0):
    A,J,F=model(g,R,[r]*len(g),G,p); pi0,pi1=stat(A,J); one=np.ones(len(pi0)); Z=(pi1@J[1]).sum()
    if kind=='point': X1,X0=expm(A[1]*t),expm(A[0]*u)
    elif kind=='length': X1,X0=np.linalg.inv(-A[1]),np.linalg.inv(-A[0])
    else: # E log = operator -(gamma+L) on b=pi*(-A); gamma part is constant and drops out of covariances
        X1,X0=-L(A[1]),-L(A[0]); a=pi1@J[1]/Z; b=pi0@J[0]/Z
        T1=np.linalg.solve(-A[1],J[1]); T0=np.linalg.solve(-A[0],J[0]); m=(b@X1@one)*(a@X0@one)
        return b@X1@T1@X0@one-m, a@X0@T0@X1@one-m
    m=(pi1@X1@J[1]@one)*(pi0@X0@J[0]@one)/Z**2
    return pi1@X1@J[1]@X0@one/Z-m, pi0@X0@J[0]@X1@one/Z-m
def score(x,N,kind,full=False):
    g=10**x[:N]; R=10**x[N:2*N]; G=10**x[2*N]; p,r=x[2*N+1:2*N+3]; t,u=(10**x[-2:] if kind=='point' else (0,0))
    if abs(p-r)<1e-3: return 1.
    try: c1,c2=parts(g,R,r,G,p,kind,t,u)
    except Exception: return 1.
    if not np.isfinite(c1+c2) or abs(c1)+abs(c2)<1e-7: return 1.
    s=(c1-c2)*np.sign(p-r)/(abs(c1)+abs(c2))
    return (s,c1,c2) if full else s
if __name__=='__main__':
    N=int(sys.argv[1]); kind=sys.argv[2]; seed=int(sys.argv[3]); B=2.5
    b=[(-B,B)]*(2*N)+[(-B,B)]+[(.01,.99)]*2+([(-2,1.5)]*2 if kind=='point' else [])
    q=differential_evolution(score,b,args=(N,kind),seed=seed,popsize=20,maxiter=400,tol=1e-10,polish=False)
    x=q.x; print(N,kind,seed,'score',q.fun,'g',(10**x[:N]).round(4),'R',(10**x[N:2*N]).round(4),'G',(10**x[2*N]).round(4),'p,r',x[2*N+1:2*N+3].round(4),'t,u',(10**x[-2:]).round(4) if kind=='point' else '',score(x,N,kind,True),flush=True)

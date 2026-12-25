"""Restricted cases: identical parts; near equilibrium; one part looked at in time steps. usage: restrict.py what seed"""
import numpy as np, sys
from scipy.optimize import differential_evolution
from scipy.linalg import expm
from pointwise import model, stat
def rel(g,R,r,G,p,t=None,u=None):
    A,J,F=model(g,R,[r]*len(g),G,p); pi0,pi1=stat(A,J); one=np.ones(len(pi0)); Z=(pi1@J[1]).sum()
    if t is None: X1,X0=np.linalg.inv(-A[1]),np.linalg.inv(-A[0])
    else: X1,X0=expm(A[1]*t),expm(A[0]*u)
    m=(pi1@X1@J[1]@one)*(pi0@X0@J[0]@one)/Z**2; c=pi1@X1@J[1]@X0@one/Z-m; d=pi0@X0@J[0]@X1@one/Z-m
    return c-d,c,d
def step(g,R,r,G,p,tau,n,m):
    A,J,F=model(g,R,[r]*len(g),G,p); k=len(A[0]); P=expm(tau*np.block([[A[0],J[0]],[J[1],A[1]]])); pi0,pi1=stat(A,J); one=np.ones(k)
    B0,C0,C1,B1=P[:k,:k],P[:k,k:],P[k:,:k],P[k:,k:]; Z=(pi1@C1).sum(); W1=np.linalg.matrix_power(B1,n); W0=np.linalg.matrix_power(B0,m)
    e=(pi1@W1@C1@one)*(pi0@W0@C0@one)/Z**2; c=pi1@W1@C1@W0@one/Z-e; d=pi0@W0@C0@W1@one/Z-e
    return c-d,c,d
def obj(x,what):
    p,r=x[0],x[1]
    if what.startswith('same'):          # identical parts, sameN or sameNpoint
        N=int(what[4]); g=[10**x[2]]*N; R=[10**x[3]]*N
        if abs(p-r)<.02: return 1.
        D=rel(g,R,r,1.,p,*( (10**x[4],10**x[5]) if 'point' in what else ()))
    elif what.startswith('near'):         # near2, near2point : r = p + 1e-3 p(1-p)
        N=int(what[4]); r=p+1e-3*p*(1-p); g=10**x[2:2+N]; R=10**x[2+N:2+2*N]
        D=rel(g,R,r,1.,p,*( (10**x[-2],10**x[-1]) if 'point' in what else ()))
    else:                                 # step1
        if abs(p-r)<.02: return 1.
        D=step([10**x[2]],[10**x[3]],r,1.,p,10**x[4],1+int(x[5]),1+int(x[6]))
    if not np.isfinite(D[0]) or abs(D[1])+abs(D[2])<1e-6: return 1.
    return D[0]*np.sign(p-r)/(abs(D[1])+abs(D[2]))/abs(p-r)
if __name__=='__main__':
    w=sys.argv[1]; sd=int(sys.argv[2]); b=[(.005,.995)]*2
    if w.startswith('same'): b+=[(-2.5,2.5)]*2+([(-2,1.5)]*2 if 'point' in w else [])
    elif w.startswith('near'): b+=[(-2.5,2.5)]*(2*int(w[4]))+([(-2,1.5)]*2 if 'point' in w else [])
    else: b+=[(-2.5,2.5)]*2+[(-2,1.5),(0,4.99),(0,4.99)]
    q=differential_evolution(obj,b,args=(w,),seed=sd,popsize=25,maxiter=250,tol=1e-12,polish=False); print(w,sd,'min of D*sign/(size*|p-r|)',q.fun,'at',q.x.round(3),flush=True)

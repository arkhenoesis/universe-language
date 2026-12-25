"""One hidden thing with 3 levels n=0,1,2 (ladder), one bath r: free exchange and bath rates per rung. Hunt for a wrong sign. usage: ladder.py kind seed B"""
import numpy as np, sys
from scipy.optimize import differential_evolution
from scipy.linalg import expm
from pointwise import stat
def f(x,kind):
    p,r=x[:2]; g=10**x[2:4]; R=10**x[4:6]
    if abs(p-r)<.05: return 1.
    A=[np.zeros((3,3)),np.zeros((3,3))];J=[p*np.eye(3),(1-p)*np.eye(3)]
    for k in (0,1):
        J[1][k,k+1]=g[k];J[0][k+1,k]=g[k]
        for q in (0,1): A[q][k,k+1]=R[k]*r;A[q][k+1,k]=R[k]*(1-r)
    for q in (0,1): A[q]-=np.diag(A[q].sum(1)+J[q].sum(1))
    p0,p1=stat(A,J);o=np.ones(3);Z=(p1@J[1]).sum()
    X1,X0=(np.linalg.inv(-A[1]),np.linalg.inv(-A[0])) if kind=='length' else (expm(A[1]*10**x[6]),expm(A[0]*10**x[7]))
    m=(p1@X1@J[1]@o)*(p0@X0@J[0]@o)/Z**2;c=p1@X1@J[1]@X0@o/Z-m;d=p0@X0@J[0]@X1@o/Z-m
    if not np.isfinite(c+d) or abs(c)+abs(d)<1e-6: return 1.
    return (c-d)*np.sign(p-r)/(abs(c)+abs(d))/abs(p-r)
k=sys.argv[1];B=float(sys.argv[3]);q=differential_evolution(f,[(.005,.995)]*2+[(-B,B)]*4+([(-2,1.5)]*2 if k!='length' else []),args=(k,),seed=int(sys.argv[2]),popsize=25,maxiter=400,tol=1e-12,polish=False);print('3-level ladder',k,'min score',q.fun,'at p,r',q.x[:2].round(3),'g',(10**q.x[2:4]).round(4),'R',(10**q.x[4:6]).round(4),'t,u',(10**q.x[6:]).round(4))

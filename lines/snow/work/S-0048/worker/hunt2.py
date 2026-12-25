"""Hunt for the LARGEST wrong-sign D in correlation units. usage: hunt2.py N kind seed B gap"""
import numpy as np, sys
from scipy.optimize import differential_evolution
from pointwise import model, stat
from hunt import L
def corrD(g,R,r,G,p,kind):
    rr=[r]*len(g) if np.isscalar(r) else list(r)
    A,J,F=model(g,R,rr,G,p); pi0,pi1=stat(A,J); one=np.ones(len(pi0)); Z=(pi1@J[1]).sum(); a=pi1@J[1]/Z; b=pi0@J[0]/Z
    I1,I0=np.linalg.inv(-A[1]),np.linalg.inv(-A[0])
    if kind=='length':
        m1,m0=pi1.sum()/Z,pi0.sum()/Z; v1=2*pi1@I1@one/Z-m1**2; v0=2*pi0@I0@one/Z-m0**2
        c=pi1@I1@J[1]@I0@one/Z-m1*m0; d=pi0@I0@J[0]@I1@one/Z-m1*m0
    else:
        X1,X0=-L(A[1]),-L(A[0]); m1,m0=b@X1@one,a@X0@one
        v1=b@X1@X1@one-m1**2+np.pi**2/6; v0=a@X0@X0@one-m0**2+np.pi**2/6
        c=b@X1@I1@J[1]@X0@one-m1*m0; d=a@X0@I0@J[0]@X1@one-m1*m0
    s=np.sqrt(v1*v0); return (c-d)/s,c/s,d/s
def obj(x,N,kind,gap):
    g=10**x[:N];R=10**x[N:2*N]; p,r=x[-2:]
    if abs(p-r)<gap: return 1e6
    try: D=corrD(g,R,r,1.,p,kind)
    except Exception: return 1e6
    if not np.isfinite(D[0]): return 1e6
    return D[0]*np.sign(p-r)*1e3 if D[0]*np.sign(p-r)<0 else D[0]*np.sign(p-r)/(abs(D[1])+abs(D[2])+1e-300)/abs(p-r)*1e3
if __name__=='__main__':
    N=int(sys.argv[1]);kind=sys.argv[2];seed=int(sys.argv[3]);B=float(sys.argv[4]);gap=float(sys.argv[5])
    q=differential_evolution(obj,[(-B,B)]*(2*N)+[(.005,.995)]*2,args=(N,kind,gap),seed=seed,popsize=25,maxiter=500,tol=1e-12,polish=False)
    x=q.x; print(N,kind,seed,'obj',q.fun,'g',(10**x[:N]).round(5),'R',(10**x[N:2*N]).round(5),'G 1 p,r',x[-2:].round(4),'D,c1,c0',corrD(10**x[:N],10**x[N:2*N],x[-1],1.,x[-2],kind),flush=True)

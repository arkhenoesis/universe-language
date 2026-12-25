# Loss: is the coarser bound  F_e <= <B1(x1+u)+Pi v>  (u,v = (|x2-x3| -+ |x2+x3|)/2) still below the line of statement 2 ?
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); s6=6**.5; mu=2*s6-3; nu=6-2*s6
def ab(M): e,v=np.linalg.eigh(M); return (v*abs(e))@v.T
def orth(p,d):
    K=np.zeros((d,d)); K[np.triu_indices(d,1)]=p; K=K-K.T; I=np.eye(d); return np.linalg.solve(I+K,I-K)
def refl(p,d,sg): o=orth(p,d); return (o*sg)@o.T
def model(th,dA,dC,sA,sC,free):
    nA=dA*(dA-1)//2; nC=dC*(dC-1)//2; k=0; A=[];C=[]
    for i in range(3): A.append(refl(th[k:k+nA],dA,sA[i])); k+=nA
    for i in range(3): C.append(refl(th[k:k+nC],dC,sC[i])); k+=nC
    if free:
        ra=np.exp(th[k:k+dA]); k+=dA; rc=np.exp(th[k:k+dC]); ra/=ra.sum(); rc/=rc.sum()
    else: ra=np.ones(dA)/dA; rc=np.ones(dC)/dC
    return A,C,np.sqrt(np.kron(ra,rc))   # diagonal sqrt rho (basis choice is free)
def Ts(A,C,r):
    out=[]
    for x1,x2,x3 in [(np.kron(A[0],C[0]),np.kron(A[1],C[1]),np.kron(A[2],C[2])),(-np.kron(A[0],C[0]),-np.kron(A[2],C[1]),-np.kron(A[1],C[2]))]:
        p,m=ab(x2+x3)/2,ab(x2-x3)/2; n=len(r); v=p+m-mu*np.eye(n); w=x1+m-p; R=np.outer(r,r)**1.0
        out.append([R*(v+w),R*(v-w)])
    return out
def inner(T,Y,it):
    n=T[0].shape[0]; H=[T[0],T[1],0*T[0]]; sh=max(0,-min(np.linalg.eigvalsh(h)[0] for h in H))+1e-3
    for _ in range(it):
        Z=np.concatenate([y@(h+sh*np.eye(n)) for y,h in zip(Y,H)]); a,_,b=np.linalg.svd(Z,full_matrices=False); Y=np.split(a@b,3)
    return Y,sum(np.sum((y.T@y)*h) for y,h in zip(Y,H))
def go(dA,dC,free,it=60):
    # random signature of the observables
    sA=[np.sign(rng.normal(size=dA)) for _ in range(3)]; sC=[np.sign(rng.normal(size=dC)) for _ in range(3)]
    n=dA*dC; m=3*(dA*(dA-1)//2+dC*(dC-1)//2)+(dA+dC if free else 0); th=rng.normal(size=m)
    Ys=[np.split(np.linalg.qr(rng.normal(size=(3*n,n)))[0],3) for _ in range(2)]; best=-9
    for k in range(it):
        T=Ts(*model(th,dA,dC,sA,sC,free)); val=0
        for j in range(2): Ys[j],w=inner(T[j],Ys[j],60); val+=w
        E=[[y.T@y for y in Y[:2]] for Y in Ys]
        f=lambda q: -sum(np.sum(E[j][l]*TT[j][l]) for TT in [Ts(*model(q,dA,dC,sA,sC,free))] for j in range(2) for l in range(2))+1e-4*0
        r=minimize(f,th,method='L-BFGS-B',options=dict(maxiter=15)); th=r.x
        if -r.fun-best<1e-9 and k>15: break
        best=max(best,-r.fun)
    pe=[np.sum(sum(e)*np.diag(model(th,dA,dC,sA,sC,free)[2]**2)) for e in E]
    return best-nu,pe
if __name__=="__main__":
    import time; t0=time.time(); lim=float(sys.argv[2])
    res={}
    while time.time()-t0<lim:
        for dA,dC in [(1,2),(1,3),(1,4),(2,2),(2,3),(2,4)]:
            free=rng.random()<.5
            try: v,p=go(dA,dC,free)
            except np.linalg.LinAlgError: continue
            if v>res.get((dA,dC),(-9,))[0]: res[(dA,dC)]=(v,np.round(p,3),free); print(dA,dC,free,'excess over line',v,np.round(p,4),flush=True)

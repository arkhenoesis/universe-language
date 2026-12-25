"""K(t,u) = P(stay1>t, next stay0>u) - P(stay0>u, next stay1>t): sign for every t,u ? exact matrices."""
import numpy as np, itertools, sys
from scipy.linalg import expm
def model(g,R,rr,G,p,X=None):
    N=len(g); F=list(itertools.product((0,1),repeat=N)); ix={f:i for i,f in enumerate(F)}; n=len(F)
    A=[np.zeros((n,n)) for _ in (0,1)]; J=[np.zeros((n,n)) for _ in (0,1)]
    for q in (0,1):
        for f in F:
            i=ix[f]
            for k in range(N):
                h=f[:k]+(1-f[k],)+f[k+1:]; a=R[k]*((1-rr[k]) if f[k] else rr[k]); A[q][i,ix[h]]+=a; A[q][i,i]-=a
                if f[k]!=q: J[q][i,ix[h]]+=g[k]; A[q][i,i]-=g[k]
                if X is not None:
                    for l in range(k):
                        if f[k]!=f[l]:
                            h=list(f); h[k],h[l]=h[l],h[k]; A[q][i,ix[tuple(h)]]+=X[k,l]; A[q][i,i]-=X[k,l]
            a=G*((1-p) if q else p); J[q][i,i]+=a; A[q][i,i]-=a
    return A,J,F
def stat(A,J):
    n=len(A[0]); Q=np.block([[A[0],J[0]],[J[1],A[1]]]); M=np.vstack([Q.T,np.ones(2*n)]); b=np.zeros(2*n+1); b[-1]=1
    pi=np.linalg.lstsq(M,b,rcond=None)[0]; return pi[:n],pi[n:]
def K(A,J,ts,us):
    pi0,pi1=stat(A,J); one=np.ones(len(pi0)); Z=(pi1@J[1]).sum()
    E1=[expm(A[1]*t) for t in ts]; E0=[expm(A[0]*u) for u in us]
    return np.array([[ (pi1@e1@J[1]@e0@one - pi0@e0@J[0]@e1@one)/Z for e0 in E0] for e1 in E1])
if __name__=='__main__':
    r=np.random.default_rng(1)
    for mode in ('same','below','swap'):
      for N in (1,2,3):
        if N==1 and mode!='same': continue
        bad=[];tot=0
        for _ in range(1500 if N<3 else 500):
            g=10**r.uniform(-1.5,1.5,N); R=10**r.uniform(-1.5,1.5,N); G=10**r.uniform(-1.5,1.5); p,h=r.uniform(.02,.98,2); rr=[h]*N
            if mode=='below': rr=list(p*r.uniform(0,1,N)); h=0
            X=None
            if mode=='swap': X=10**r.uniform(-1.5,1.5,(N,N))
            A,J,F=model(g,R,rr,G,p,X); ts=10**r.uniform(-1.5,1,4); us=10**r.uniform(-1.5,1,4)
            k=K(A,J,ts,us)*np.sign(p-h); tot+=np.sum(abs(k)>1e-11)
            m=k.min()
            if m<-1e-11: bad.append((m,k.max(),g.round(3),R.round(3),round(G,3),round(p,3),np.round(rr,3)))
        bad.sort(key=lambda x:x[0]); print(mode,N,'points',tot,'cases with wrong sign',len(bad)); [print('   ',b) for b in bad[:2]]

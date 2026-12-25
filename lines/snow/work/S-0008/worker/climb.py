# S-0008, plan_v4: constrained climb. Largest s with every weight >= lower bound + s. Steps are linear programs in a trust box.
# Weights come from exact linear algebra (polar parts), many parameter sets at once. A step outside the box is refused.
import numpy as np
from scipy.optimize import linprog
PAIRS=((0,1),(0,2),(1,2))
def solve_all(M,Y):
    "M (m,d,k), Y (m,d,q) -> weights (m,q,k), condition"
    if M.shape[1]==M.shape[2]:W=np.linalg.solve(M,Y)
    else:W=np.linalg.pinv(M,rcond=1e-14)@Y
    return np.swapaxes(W.real,1,2)
def f1_all(p,R):
    "p (m,n), R (m,K,n); K kinds, n simple places, t0 at infinity"
    m,K,n=R.shape;D=p[:,:,None]-p[:,None,:];D[:,range(n),range(n)]=1;I=1/D;I[:,range(n),range(n)]=0
    h=1+np.einsum("mkj,mij->mki",R,I);one=np.ones((m,1),R.dtype);z=np.zeros((m,n),R.dtype)
    vec=lambda a,b:np.concatenate([one,a,b],1)
    cols=[vec(z,z)]
    for k in range(K):cols+=[vec(z,R[:,k]),vec(R[:,k]**2,2*R[:,k]*h[:,k])]
    Y=[vec(R[:,a]*R[:,b],R[:,a]*h[:,b]+R[:,b]*h[:,a]) for a in range(K) for b in range(a+1,K)]
    return np.stack(cols,2),np.stack(Y,2)
def f2_all(k,l):
    "k (m,3,3): coefficients of 1/t, 1, t on the hyperbola; l (m,3): slopes on the line; crossing t=1, s=0"
    m=len(k);c=k.sum(2);z=np.zeros(m)
    one=np.stack([z,z,z+1,z,z,z+1,z,z],1);cols=[one]
    lin=lambda K:np.stack([z,k[:,K,0],k[:,K,1],k[:,K,2],z,c[:,K],l[:,K],z],1)
    def mul(a,b):
        A,B=k[:,a],k[:,b]
        return np.stack([A[:,0]*B[:,0],A[:,0]*B[:,1]+A[:,1]*B[:,0],A[:,0]*B[:,2]+A[:,1]*B[:,1]+A[:,2]*B[:,0],A[:,1]*B[:,2]+A[:,2]*B[:,1],A[:,2]*B[:,2],
                         c[:,a]*c[:,b],c[:,a]*l[:,b]+c[:,b]*l[:,a],l[:,a]*l[:,b]],1)
    for K in range(3):cols+=[lin(K),mul(K,K)]
    return np.stack(cols,2),np.stack([mul(a,b) for a,b in PAIRS],2)
class Two:      # two kinds, places 0 and 1
    n=4;lo=np.full(4,-5.);hi=-lo;kinds=2
    def sys(s,X):return f1_all(np.tile([0.,1.],(len(X),1)),X.reshape(-1,2,2))
    def face(s,r):
        E=[]
        for K in range(2):
            i=r.integers(3)
            if i<2:E.append((np.eye(4)[2*K+i],0.))
        return E
class F1r:      # places 0,1,p ; x = p, residues
    n=10;lo=np.r_[1.001,np.full(9,-5.)];hi=np.r_[20.,np.full(9,5.)];kinds=3
    def sys(s,X):
        m=len(X);return f1_all(np.stack([np.zeros(m),np.ones(m),X[:,0]],1),X[:,1:].reshape(-1,3,3))
    def face(s,r):
        while 1:
            Z=r.integers(0,2,(3,3)).astype(bool)      # True = residue 0
            if Z.any() and not Z.all(1).any() and not Z.all(0).any():break
        return [(np.eye(10)[1+3*K+i],0.) for K in range(3) for i in range(3) if Z[K,i]]
class F1c:      # places 0, m+-i ; x = m, (real residue, re, im) per kind
    n=10;lo=np.r_[-10.,np.full(9,-5.)];hi=-lo;kinds=3
    def sys(s,X):
        m=len(X);R=X[:,1:].reshape(-1,3,3);q=R[...,1]+1j*R[...,2]
        return f1_all(np.stack([0*X[:,0]+0j,X[:,0]+1j,X[:,0]-1j],1),np.stack([R[...,0]+0j,q,q.conj()],2))
    def face(s,r):
        while 1:
            c=r.integers(0,3,3)                       # 0 free, 1 no real place, 2 no pair
            if c.any() and (c!=1).any() and (c!=2).sum()>1:break
        return [(np.eye(10)[1+3*K+i],0.) for K in range(3) for i in {0:(),1:(0,),2:(1,2)}[c[K]]]
class F2l:      # t0 on the line at s=1 ; x = 9 coefficients, slope = 1 - sum
    n=9;lo=np.full(9,-5.);hi=-lo;kinds=3
    def sys(s,X):k=X.reshape(-1,3,3);return f2_all(k,1-k.sum(2))
    def ok(s,x):return np.abs(1-x.reshape(3,3).sum(1)).max()<=5
    def face(s,r):
        while 1:                                      # per kind: F free, L slope 0 on the line, Z zero on the hyperbola
            c=r.integers(0,3,3)
            if c.any() and (c==2).sum()<2 and not (c==1).all():break
        E=[]
        for K in range(3):
            e=np.eye(9)[3*K:3*K+3]
            if c[K]==1:E.append((e.sum(0),1.))
            if c[K]==2:E+=[(v,0.) for v in e]
        return E
class F2h:      # t0 on the hyperbola at t=tau ; x = tau, (k_-1, k_1, slope) per kind
    n=10;lo=np.r_[-20.,np.full(9,-5.)];hi=-lo;kinds=3
    def parts(s,X):
        a=X[:,1:].reshape(-1,3,3);t=X[:,:1];k0=1-a[...,0]/t-a[...,1]*t;return np.stack([a[...,0],k0,a[...,1]],2),a[...,2]
    def sys(s,X):return f2_all(*s.parts(X))
    def ok(s,x):return abs(x[0])>=1e-3 and abs(x[0]-1)>=1e-3 and np.abs(s.parts(x[None])[0]).max()<=5
    def face(s,r):
        while 1:                                      # per kind: 0 free, 1 constant on the hyperbola, 2 slope 0
            c=r.integers(0,3,3)
            if c.any() and (c==1).sum()<2 and not (c==2).all():break
        return [(np.eye(10)[1+3*K+i],0.) for K in range(3) for i in {0:(),1:(0,1),2:(2,)}[c[K]]]
def weights(F,X):
    M,Y=F.sys(np.atleast_2d(X));return solve_all(M,Y).reshape(len(M),-1)
def cond(F,x):return np.linalg.cond(F.sys(x[None])[0][0])
def valid(F,x):return (x>=F.lo-1e-12).all() and (x<=F.hi+1e-12).all() and (not hasattr(F,"ok") or F.ok(x))
def jac(F,x):
    h=1e-6*np.maximum(1,np.abs(x));D=np.diag(h);W=weights(F,np.r_[x+D,x-D]);return ((W[:F.n]-W[F.n:])/(2*h[:,None])).T
def climb(F,x,b,E=(),steps=150,stop=-1e-10,start_box=.5,cmax=1e8):
    "returns x, s (least of weights - b)"
    try:s=(weights(F,x)[0]-b).min()
    except np.linalg.LinAlgError:return x,-np.inf
    d=start_box;log=[s];A=np.array([e[0] for e in E]) if len(E) else None
    for it in range(steps):
        if s>=stop or d<1e-9 or (it>=20 and s-log[-15]<.02*abs(s)):break     # last: stuck
        try:W=weights(F,x)[0];J=jac(F,x)
        except np.linalg.LinAlgError:break
        if not np.isfinite(J).all():break
        q=1/np.maximum(1,np.abs(J).max(1))            # row scaling for the program only
        r=linprog(np.r_[np.zeros(F.n),-1.],A_ub=np.c_[-J*q[:,None],q],b_ub=(W-b)*q,A_eq=None if A is None else np.c_[A,np.zeros(len(A))],b_eq=None if A is None else np.zeros(len(A)),
                  bounds=[(max(-d,l-v),min(d,u-v)) if l<=v<=u else (0,0) for l,u,v in zip(F.lo,F.hi,x)]+[(None,None)],method="highs")
        if r.x is None:d/=4;continue
        pred=r.x[-1]-s;y=x+r.x[:-1]
        if pred<1e-13:break
        good=False
        if valid(F,y):
            try:
                sy=(weights(F,y)[0]-b).min();good=np.isfinite(sy) and sy-s>.05*pred and cond(F,y)<=cmax
            except np.linalg.LinAlgError:pass
        if good:
            rate=(sy-s)/pred;x,s=y,sy;d=min(2*d,5.) if rate>.6 else d
        else:d/=4
        log.append(s)
    return x,s
def start(F,r,E=()):
    for _ in range(1000):
        x=r.uniform(F.lo,F.hi)
        if len(E):
            A=np.array([e[0] for e in E]);c=np.array([e[1] for e in E]);x=x-np.linalg.pinv(A)@(A@x-c)
        if valid(F,x):return x
    raise RuntimeError("no start")

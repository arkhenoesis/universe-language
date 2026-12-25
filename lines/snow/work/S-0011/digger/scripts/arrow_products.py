"""Digger, S-0011, NO push. If all products u_h d_h are different, does every engine leave an arrow in the record?
Arrow of a row of stays: |ln(chance of the row / chance of the row read backwards)|, largest over 40 random rows."""
import numpy as np
rng=np.random.default_rng(11)
def expm(M):
    w,V=np.linalg.eig(M); return ((V*np.exp(w))@np.linalg.inv(V)).real
def machine(n,kind,see):
    e=lambda s: np.exp(rng.normal(0,.7,s))
    u,d=e(n),e(n)
    if kind=="equal products": d=1.3/u
    if kind=="two equal": d[1]=u[0]*d[0]/u[1]
    A=[e((n,n))*(1-np.eye(n)) for _ in 'ab']
    if not see: A[1]=A[0]
    if kind=="balanced":                       # random energies of the 2n states, symmetric traffic
        g=e(2*n); g/=g.sum(); u=e(n)/g[:n]; d=u*g[:n]/g[n:]; A=[]
        for x in (0,1):
            s=e((n,n)); s=(s+s.T)*(1-np.eye(n)); A.append(s/g[x*n:(x+1)*n][None,:])
    return u,d,A
def parts(u,d,A):
    n=len(u); G=[A[x]-np.diag(A[x].sum(0)+(u,d)[x]) for x in (0,1)]
    L=np.block([[G[0],np.diag(d)],[np.diag(u),G[1]]]); w,V=np.linalg.eig(L); p=V[:,np.argmin(abs(w))].real; p/=p.sum()
    K=L-np.diag(np.diag(L)); F=K*p[None,:]; m=(F>0)&(F.T>0); H=.5*np.sum((F-F.T)[m]*np.log(F[m]/F.T[m]))
    return G,p,H
def chance(u,d,G,p,x0,st):
    """jump into x0, then the stays st, each ended by a jump"""
    n=len(u); R=(u,d); v=R[1-x0]*p[(1-x0)*n:(2-x0)*n]; x=x0; l=0
    for t in st: v=R[x]*(expm(G[x]*t)@v); s=v.sum(); l+=np.log(s); v/=s; x=1-x
    return l
def arrow(m,rows=40,k=8):
    u,d,A=m; G,p,H=parts(*m); a=0
    for _ in range(rows):
        x0=rng.integers(2); st=rng.exponential(1.,k)
        last=(x0+k-1)%2
        a=max(a,abs(chance(u,d,G,p,x0,st)-chance(u,d,G,p,last,st[::-1])))
    return a,H
for n,kind,see,N in [(2,"different",1,300),(3,"different",1,300),(3,"different",0,300),(4,"different",1,300),
                     (3,"balanced",1,100),(2,"equal products",1,100),(3,"equal products",1,100),(3,"equal products",0,100),(3,"two equal",1,100)]:
    r=np.array([arrow(machine(n,kind,see)) for _ in range(N)])
    print(f"{n} hidden states, {kind:15s}, flips see the switch: {'yes' if see else 'no '} | arrow smallest {r[:,0].min():.1e} median {np.median(r[:,0]):.1e} largest {r[:,0].max():.1e} | heat smallest {r[:,1].min():.1e}")

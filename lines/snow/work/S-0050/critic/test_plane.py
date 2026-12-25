"""Function space 1,x,y,|x|^2,|y|^2,x*conj(y) on the plane with lines x = s o y + t.
Needed for a world: dimension 3m+3 on the plane and m+2 on each line. Classical products, then bent ones."""
import numpy as np
rng=np.random.default_rng(3)
conj=lambda a: np.concatenate([a[...,:1],-a[...,1:]],-1)
def mul(a,b):
    n=a.shape[-1]
    if n==1: return a*b
    h=n//2; p,q,r,s=a[...,:h],a[...,h:],b[...,:h],b[...,h:]
    return np.concatenate([mul(p,r)-mul(conj(s),q), mul(s,p)+mul(q,conj(r))],-1)
rank=lambda F: int((lambda s:(s>1e-9*s[0]).sum())(np.linalg.svd(F/np.linalg.norm(F,axis=0),compute_uv=False)))
def F(x,y):
    o=np.ones((len(x),1)); return np.hstack([o,x,y,(x*x).sum(1,keepdims=True),(y*y).sum(1,keepdims=True),mul(x,conj(y))])
def lines(op,m,k=20):
    r=[]
    for _ in range(k):
        s,t=rng.normal(size=(2,m)); y=rng.normal(size=(400,m)); r.append(rank(F(op(np.broadcast_to(s,y.shape),y)+t,y)))
    return min(r),max(r)
for m,n in((1,'R'),(2,'C'),(4,'H'),(8,'O')):
    x,y=rng.normal(size=(2,400,m))
    print(f"{n}: plane {rank(F(x,y))} (want {3*m+3}), lines min,max {lines(mul,m)} (want {m+2})")
# Bent planes. Two quadratic forms N1(x), N2(y) fit all lines x = s o y only if N1(s o y) = c(s) N2(y).
# Then every A_s = L_{s0}^-1 L_s is a similarity of N2, so all eigenvalues of A_s have ONE modulus.
# Test value: largest ratio (biggest/smallest modulus) - 1. Zero for each classical plane in any coordinates.
def table(m): 
    I=np.eye(m); return np.array([[mul(I[i],I[j]) for j in range(m)] for i in range(m)])
def spread(T,k=50):
    m=T.shape[0]; L=lambda s: np.einsum('i,ijk->kj',s,T); L0=L(np.eye(m)[0]); w=0
    for _ in range(k):
        e=abs(np.linalg.eigvals(np.linalg.solve(L0,L(rng.normal(size=m))))); w=max(w,e.max()/e.min()-1)
    return w
def smallest(T,k=20000):  # smallest |det L_s| over sampled unit s: >0 suggests no zero divisors
    s=rng.normal(size=(k,T.shape[0])); s/=np.linalg.norm(s,axis=1,keepdims=True)
    return abs(np.linalg.det(np.einsum('ni,ijk->nkj',s,T))).min()
for m,n in((2,'C'),(4,'H'),(8,'O')):
    T=table(m); A,B,C=[np.eye(m)+.1*rng.normal(size=(m,m))/m**.5 for _ in range(3)]
    iso=np.einsum('ijk,ia,jb,kc->abc',T,A,B,C)
    print(f"{n}: classical {spread(T):.1e}; classical in other coordinates {spread(iso):.1e}")
    for eps in(.01,.05,.1):
        G=T+eps*rng.normal(size=T.shape)/m**.5
        print(f"   random bend {eps}: smallest |det| {smallest(G):.3f}, spread {spread(G):.1e}")

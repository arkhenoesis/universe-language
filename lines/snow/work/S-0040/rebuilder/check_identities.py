"""Numerical check of the steps of cone.md on known symmetric cones (sanity only, no proof).
Hermitian n x n matrices, inner product Re tr(xy), u = 1, faces = projections."""
import numpy as np
rng=np.random.default_rng(1)
ip=lambda a,b: np.trace(a@b).real
def proj(n,k):
    q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); q=q[:,:k]; return q@q.conj().T
def expi(h):
    w,v=np.linalg.eigh(h); return (v*np.exp(1j*w))@v.conj().T
worst=dict(quad=0.,mid=0.,tangent=0.,flow=0.,pure=0.)
for _ in range(400):
    n=int(rng.integers(2,6)); k=int(rng.integers(1,n)); u=np.eye(n)
    p=proj(n,k); h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); h=(h+h.conj().T)*rng.uniform(0,.1)
    U=expi(h); q=U@p@U.conj().T
    # step 4: |b|^2 = tau(u)-|p-q|^2 and |p-m|^2+|q-m|^2 = sum (1-|mu|) tau
    b=p+q-u; mu,v=np.linalg.eigh(b); m=(v*(mu>0))@v.conj().T
    d=ip(p-q,p-q)
    worst['quad']=max(worst['quad'],abs(ip(b,b)-(n-d)))
    worst['mid']=max(worst['mid'],abs(ip(p-m,p-m)+ip(q-m,q-m)-np.sum(1-abs(mu))))
    # step 5: top spectral unit of p+eps w is p+eps w+O(eps^2)
    p=proj(n,1); x=rng.normal(size=(n,n)); x=x+x.T; c=u-p; w=p@x@c+c@x@p; w/=np.sqrt(ip(w,w))
    eps=1e-3; mu,v=np.linalg.eigh(p+eps*w); m=np.outer(v[:,-1],v[:,-1].conj())
    worst['tangent']=max(worst['tangent'],np.linalg.norm(m-p-eps*w)/eps**2)
    # steps 8, 10: P_F of an atom has rank <=1; exp(s D) keeps the cone
    F=proj(n,k); Fc=u-F; y=F@p@F; worst['pure']=max(worst['pure'],np.linalg.eigvalsh(y)[-2])
    s=rng.uniform(-2,2); e=np.exp(s)*F@p@F+np.exp(-s)*Fc@p@Fc+F@p@Fc+Fc@p@F
    worst['flow']=max(worst['flow'],-np.linalg.eigvalsh(e)[0])
print(worst)

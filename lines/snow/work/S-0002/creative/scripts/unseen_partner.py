# g >= Q(v) for any dimensions: try to break it by search; and compare with entropy as a witness.
import numpy as np
r=np.random.default_rng(20261225)
def lam(M):return np.linalg.svd(M,compute_uv=False)**2
def val(x,dims):
    n=len(x)//2;p=(x[:n]+1j*x[n:]);p=(p/np.linalg.norm(p)).reshape(dims)
    v=[1-lam(np.moveaxis(p,i,0).reshape(dims[i],-1))[0] for i in range(len(dims))]
    return max(2*v[i]-sum(v[:-1]) for i in range(len(v)-1))-v[-1],v
import time
for dims in ((2,2,2),(3,3,2),(2,3,4,3),(2,2,2,2,2)):
    best=-9;t=time.time();N=2*int(np.prod(dims))
    while time.time()-t<9:
        x=r.normal(size=N)*r.choice([.05,.3,1]);x[0]+=r.choice([0,1,2]);f=val(x,dims)[0];s=.3
        for _ in range(1500):
            y=x+s*r.normal(size=N)*(r.random(N)<.3);h=val(y,dims)[0]
            if h>f:x,f,s=y,h,s*1.2
            else:s*=.97
        best=max(best,f)
    print("last part is the unseen one",dims,"largest Q-g found %.1e"%best)
h=lambda v:-(v*np.log2(v)+(1-v)*np.log2(1-v))
v=r.uniform(1e-9,.5,size=(200000,3));q=2*v.max(1)-v.sum(1);e=2*h(v).max(1)-h(v).sum(1)
print("random qubit triples: Q sees a partner",(q>0).mean().round(3),"entropy sees",(e>0).mean().round(3),"entropy only",((e>1e-12)&(q<=0)).sum())

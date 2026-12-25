# Smallest open case: four contacts, two inside, two on the rim, sigma >= 1. Direct value v (no eigenvalues, no tolerance). Law: v >= 1.
import time;from anglelab import Sheet,table,np
from inner_round import G
from scipy.optimize import brentq,minimize
def v4(d):
    S=np.sort([d[0,1]+d[2,3],d[0,2]+d[1,3],d[0,3]+d[1,2]])*np.pi/2;x,y=S[2]-S[1],S[2]-S[0]
    return 1e6 if x<1e-9 else brentq(lambda q:np.exp(-q*x)+np.exp(-q*y)-1,1e-9,1e9)
if __name__=="__main__":
    rng=np.random.default_rng(12)
    def make(p,mode):
        a=.02+.96/(1+np.exp(-p[0]));K=np.exp(min(abs(p[1]),14));r=np.r_[1,1,.999/(1+np.exp(-p[2:4]))];return r*np.exp(1j*p[4:8]),a,(K,1.)if mode==0 else(1.,K)
    def f(p,mode):
        z,a,(k,s)=make(p,mode);return 1e6 if(abs(z[:,None]-z)+9*np.eye(4)).min()<.02 else v4(-2*G(z,a,k,s))
    print("round sheets, exact series")
    for mode,name in((0,"good core, ring 1"),(1,"core 1, good ring")):
        t0=time.time();R=[]
        while time.time()-t0<8:p=np.r_[rng.normal(0,1.5),rng.uniform(.3,11),rng.normal(1,2,2),rng.uniform(0,6.283,4)];R.append((f(p,mode),p))
        R.sort(key=lambda x:x[0]);o=min((minimize(f,x[1],args=(mode,),method="Nelder-Mead",options=dict(maxfev=500,maxiter=500))for x in R[:5]),key=lambda o:o.fun);z,a,ks=make(o.x,mode)
        print("  %s: %d random, lowest v %.5f, below 1: %d; five climbs, lowest %.7f (core radius %.3f, core/ring %s, |z| %s)"%(name,len(R),R[0][0],sum(x[0]<1 for x in R),o.fun,a,np.round(ks,2),abs(z).round(3)),flush=True)
    print("square, descents over 8 x 8 blocks, ln sigma in [0,6], contacts move too")
    S={n:Sheet(n)for n in(32,64,128)}
    def val(h,P,n):k=n//8;return v4(table(S[n],np.exp(np.kron(h,np.ones((k,k)))),[int(S[n].I[y*n//16,x*n//16])for x,y in P]))
    def place(rim):
        if rim:t=int(rng.integers(64));return[(t,0),(16,t-16),(48-t,16),(0,64-t)][t//16]
        return tuple(map(int,rng.integers(1,16,2)))
    ok=lambda P:min(max(abs(a[0]-b[0]),abs(a[1]-b[1]))for i,a in enumerate(P)for b in P[:i])>=2
    t0=time.time();out=[]
    while time.time()-t0<72:
        P=[place(1),place(1),place(0),place(0)]
        if not ok(P):continue
        h=np.where(rng.random((8,8))<.5,0.,rng.uniform(0,6,(8,8)));b=b0=val(h,P,32)
        for _ in range(220):
            g=h.copy();Q=list(P)
            if rng.random()<.25:i=int(rng.integers(4));Q[i]=place(i<2)
            else:i=rng.random((8,8))<.1;g[i]=np.where(rng.random(i.sum())<.6,rng.choice([0.,6.],i.sum()),np.clip(g[i]+rng.normal(size=i.sum()),0,6))
            if not ok(Q):continue
            w=val(g,Q,32)
            if w<b:h,P,b=g,Q,w
        out.append((b,b0,h,P))
    out.sort(key=lambda x:x[0]);print("  %d descents, below 1: %d; lowest five (start -> end | meshes 64, 128)"%(len(out),sum(o[0]<1 for o in out)))
    for b,b0,h,P in out[:5]:print("   %9.3f -> %.5f | %.5f %.5f  mean ln sigma %.1f"%(b0,b,val(h,P,64),val(h,P,128),h.mean()),P)

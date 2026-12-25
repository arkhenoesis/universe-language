# Shapes chosen to break B. Each sheet is computed on two grids; the even-sheet error of the same grid and quartet is divided out,
# then extrapolated (error ~ 1/n^2). Bound: values between 1 and K for conductivities between 1 and K, so margin = value-1 or 1-value/K.
import numpy as np, sys, time
from sheet import *
r=np.random.default_rng(20261225);n0=48
def quartet(kind):
    if kind=="close":
        t=r.integers(6,4*n0-24)/n0;d=np.cumsum(r.integers(3,7,3))/n0;q=[t,*(t+d)]
        if r.random()<.5:q[3]=(t+r.uniform(1,3))
    else:q=r.uniform(0,4,4)
    q=np.round(np.sort(np.mod(q,4))*n0)/n0;return q if min(np.diff(np.r_[q,q[0]+4]))>=3/n0 else quartet(kind)
P=lambda t:np.array([(t%1,0),(1,t%1),(1-t%1,1),(0,1-t%1)][int(t)%4])
def shape(kind,q,X,Y):
    m=np.zeros_like(X,bool)
    for _ in range({"many":12}.get(kind,r.integers(1,4))):
        if kind=="rim touching":c=P(r.uniform(0,4));a,b=r.uniform(.05,.35,2)
        elif kind=="on a contact":c=P(q[r.integers(4)]);a,b=r.uniform(.05,.35,2)
        elif kind=="thin near two contacts":
            i=r.integers(4);A,B=P(q[i]),P(q[(i+1)%4]);c=(A+B)/2+(.5-(A+B)/2)*r.uniform(0,.3);a,b=np.hypot(*(A-B))*r.uniform(.3,1)+.03,1.2/n0
            t=np.arctan2(*(B-A)[::-1])+r.normal(0,.2)
        else:c=r.uniform(.05,.95,2);a,b=r.uniform(.03,.12 if kind=="many" else .4,2)
        if kind!="thin near two contacts":t=r.uniform(0,np.pi)
        u=(X-c[0])*np.cos(t)+(Y-c[1])*np.sin(t);v=(Y-c[1])*np.cos(t)-(X-c[0])*np.sin(t);m^=(u/a)**2+(v/b)**2<1
    return m
S={k:Sheet(n0*k) for k in(1,2,4)};Y,X=(np.mgrid[:n0,:n0]+.5)/n0;t0=time.time()
for kind in("rim touching","on a contact","thin near two contacts","many","free"):
    for K in(3.,1e3,1e6):
        lo=hi=9;tight=[0,0];N=0
        while N<12:
            q=quartet("close" if N%2 else "any");m=shape(kind,q,X,Y)
            if not m.any() or m.all():continue
            c=np.where(m,K,1.);v=[]
            for inv in(0,1):
                z=c if not inv else K/c
                w=[S[k].solve(np.kron(z,np.ones((k,k))),[S[k].node(t) for t in q])/S[k].solve(np.ones((n0*k,)*2),[S[k].node(t) for t in q]) for k in(1,2)]
                e=w[1]+(w[1]-w[0])/3
                if min(e-1,1-e/K)<.002:
                    w.append(S[4].solve(np.kron(z,np.ones((4,4))),[S[4].node(t) for t in q])/S[4].solve(np.ones((n0*4,)*2),[S[4].node(t) for t in q]));e=w[2]+(w[2]-w[1])/3
                lo=min(lo,e-1);hi=min(hi,1-e/K)
            N+=1
        print("%-24s K=%-8g 24 sheets: smallest value-1 = %+.1e , smallest 1-value/K = %+.1e"%(kind,K,lo,hi),flush=True)
print("seconds",round(time.time()-t0))

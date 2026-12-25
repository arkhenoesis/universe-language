"""Low contrast: v = 1 + e A(f) + e^2 B(f), A = a.f, B = f.Q.f for all f at once (one number for each cell).
Low bound broken at contrast 1+e only if f in [0,1] has A + e B < 0 ; high bound (sigma = 1 - e f) only if e B > A.
So the largest -B/A and B/A over f in [0,1] tell how large e must be before second order could win."""
import numpy as np
from scipy.optimize import minimize
from sheet import *
rng=np.random.default_rng(8)
def quad(s,l):
    m=s.mesh(l); n=s.nc; U,solve=m.fields(np.ones(n)); R=np.array(m.R(U)); v=vfrom(*R); w=np.exp(-np.pi*v*R)
    ld=[]
    for k in range(4):
        d=U[m.dof,k]; y=np.einsum('tij,tj->ti',m.Ke,d-d[:,:1])
        ld.append(sp.csc_matrix((y.ravel(),(m.dof.ravel(),np.repeat(m.par,6))),shape=(m.n,n)))
    Z=[solve(ld[k].toarray()) for k in (0,1)]
    D=np.array([-(ld[2].T@U[:,0]),-(ld[3].T@U[:,1])]); S=[ld[2].T@Z[0],ld[3].T@Z[1]]
    a=-v*(w@D)/(w@R); Q=0
    for i in (0,1):
        x=v*D[i]+a*R[i]; Q=Q+w[i]*(np.pi/2*np.outer(x,x)-v*(S[i]+S[i].T)/2-(np.outer(a,D[i])+np.outer(D[i],a))/2)
    return a/v,Q/(w@R)/v
for name,(P,T),ix in (('disc wide',disc(8),[0,12,24,36]),('disc uneven',disc(8),[0,2,5,30]),('triangle',triangle(16),[0,16,24,40])):
    rm=rim_nodes(P,T); s=Sheet(P,T,rm[ix],hmax=.12,slope=.35)
    (a0,Q0),(a,Q)=quad(s,0),quad(s,1); f=rng.random(s.nc); _,A,B=s.series(f,1)
    print('%s, %d cells; check with series: A %.1e B %.1e ; even f=1: B %.1e'%(name,s.nc,a@f-A,f@Q@f-B,Q.sum()))
    d=np.diag(Q)/a; de=abs(np.diag(Q0)/a0-d); print('  single cells: B/A from %.4f to %.4f, largest change between mesh levels %.1e; smallest A %.1e'%(d.min(),d.max(),de.max(),a.min()))
    for sg,nm in ((1,'-B/A'),(-1,' B/A')):
        best=(-9,)
        for tr in range(60):
            f0=rng.random(s.nc)**rng.choice([1,4,20])
            if tr%3==0: c=s.cen[rng.integers(s.nc)]; f0*=np.hypot(*(s.cen-c).T)<rng.uniform(.1,.6)
            ob=lambda f:(lambda A,g:(sg*(f@g)/A,sg*(2*g/A-(f@g)/A**2*a)))(a@f,Q@f)
            r=minimize(ob,f0+1e-9,jac=True,method='L-BFGS-B',bounds=[(0,1)]*s.nc,options=dict(maxiter=400))
            if -r.fun>best[0]: best=(-r.fun,r.x)
        f=best[1]; print('  largest %s over f in [0,1]: %.4f (coarser mesh %.4f), A there %.2e, cells at 0/1/between %d/%d/%d'%(nm,best[0],-sg*(f@Q0@f)/(a0@f),a@f,(f<1e-6).sum(),(f>1-1e-6).sum(),((f>1e-6)&(f<1-1e-6)).sum()),flush=True)

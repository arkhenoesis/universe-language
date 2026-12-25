# Correction run: the growth rate of step 3 from h at single times (mean square over ONE round around each time), not over the last fifth.
import numpy as np
from scipy.integrate import solve_ivp
from hold_itself import group,frame
def series(mu,kick,q,seed):
    G=group(0);N=12;a,b=frame(np.array([1.,1,1]));r=np.random.default_rng(seed)
    x=np.array([g@a for g in G])+kick*r.normal(size=(N,3));v=np.array([g@b for g in G])
    def f(t,y):
        x=y[:3*N].reshape(N,3);d=x[None]-x[:,None];r2=(d**2).sum(2)+np.eye(N);R3=(x**2).sum(1)[:,None]**1.5
        return np.r_[y[3*N:],(mu*(d/r2[:,:,None]**1.5).sum(1)-x/R3-mu*(x/R3).sum(0)).ravel()]
    t=np.array([[c-.5+k/20 for k in range(20)] for c in q]).ravel()*2*np.pi
    s=solve_ivp(f,(0,t[-1]+.1),np.r_[x.ravel(),v.ravel()],method='DOP853',rtol=1e-11,atol=1e-13,t_eval=t)
    X=s.y[:36].T.reshape(-1,12,3);R=np.linalg.norm(X,axis=2);U=X/R[...,None];T=3*np.einsum('ti,tij,tik->tjk',R**-3,U,U);T-=np.eye(3)*np.trace(T,axis1=1,axis2=2)[:,None,None]/3
    return np.sqrt(((T**2).sum((1,2))/6).reshape(-1,20).mean(1))
print("slope of ln h against mu n t, for mu n t from 1.0 to the last time with h < 0.02;  seed = h / e at t = 0 on that line")
for mu,e,seed in((3e-3,1e-7,1),(3e-3,1e-7,2),(3e-3,1e-7,3),(2e-3,1e-7,1),(2e-3,1e-7,2)):
    q=np.arange(.8,1.61,.05)/(mu*2*np.pi);h=series(mu,e,q,seed);z=mu*2*np.pi*q;k=(z>.99)&(h<.02);p=np.polyfit(z[k],np.log(h[k]),1)
    print("mass %.0e start %d: rate/mu = %.2f, seed = %.1f e, largest misfit factor %.2f"%(mu,seed,p[0],np.exp(p[1])/e,np.exp(np.abs(np.polyval(p,z[k])-np.log(h[k])).max())),flush=True)

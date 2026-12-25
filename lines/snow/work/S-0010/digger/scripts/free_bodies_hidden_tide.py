# Can FREE bodies keep their tide at the centre at zero? Twelve equal bodies, start placed by the 12 turns of a tetrahedron.
# Gravity respects the turns, so the pattern stays. Units: G = 1, central mass 1, start distance 1, one round = 2 pi.
# Tide T = sum m (3 n n' - 1) / r^3; printed: size of T divided by the size for ONE of the bodies at distance 1.
import numpy as np
from itertools import permutations, product
from scipy.integrate import solve_ivp
G=[]
for p in permutations(range(3)):
    for s in product([1,-1],repeat=3):
        M=np.zeros((3,3))
        for i in range(3): M[i,p[i]]=s[i]
        if np.linalg.det(M)>0 and np.prod(s)==1: G.append(M)          # even permutations, even number of minus signs
assert len(G)==12
def tide(x,m):
    r=np.linalg.norm(x,axis=1); n=x/r[:,None]
    T=(m/r**3)[:,None,None]*(3*n[:,:,None]*n[:,None,:]-np.eye(3)); return np.linalg.norm(T.sum(0))/(m[0]*np.sqrt(6))
def rhs(t,y,m):
    N=len(m); x=y[:3*N].reshape(N,3); v=y[3*N:]
    d=x[None]-x[:,None]; r2=(d**2).sum(2)+np.eye(N)
    a=(m[None,:,None]*d/r2[:,:,None]**1.5).sum(1)
    R=np.linalg.norm(x,axis=1)[:,None]; a-=x/R**3
    a-=(m[:,None]*x/R**3).sum(0)                                      # frame of the central body, itself free
    return np.r_[v,a.ravel()]
def run(mass,kick,rounds,seed=1):
    rng=np.random.default_rng(seed)
    x0=np.array([.3,.5,.81]); x0/=np.linalg.norm(x0); v0=np.cross(x0,[.6,-.2,.7]); v0/=np.linalg.norm(v0)
    x=np.array([g@x0 for g in G]); v=np.array([g@v0 for g in G]); m=np.full(12,mass)
    x=x+kick*rng.normal(size=x.shape)
    te=2*np.pi*np.array(rounds)
    s=solve_ivp(rhs,(0,te[-1]),np.r_[x.ravel(),v.ravel()],args=(m,),method='DOP853',rtol=1e-12,atol=1e-13,t_eval=te)
    out=[tide(s.y[:36,k].reshape(12,3),m) for k in range(s.y.shape[1])]
    rad=[np.ptp(np.linalg.norm(s.y[:36,k].reshape(12,3),axis=1)) for k in range(s.y.shape[1])]
    r=[np.linalg.norm(s.y[:3,k]) for k in range(s.y.shape[1])]
    return out,rad,r
rounds=[0,1,2,5,10,20]
print('mass  kick  | tide after rounds',rounds,'| distance of body 1')
for mass in (1e-3,1e-4,1e-5):
    for kick in (0,1e-6,1e-3):
        o,_,r=run(mass,kick,rounds); print('%.0e %.0e |'%(mass,kick),' '.join('%.1e'%q for q in o),'|',' '.join('%.3f'%q for q in r),flush=True)

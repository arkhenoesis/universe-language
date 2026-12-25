"""Directed attack on Conjecture K with rings. Near the even sheet P_n = -(D_(n-1) + D_(n+1) - 2 D_n), D_k = 1/k - 1/L_k, D_0 = 0 (n >= 2),
which is < 0. Quantity to push down: ratio_n = -P_n / (that second difference). K breaks if a ratio gets <= 0. Climb with many starts."""
import numpy as np, rings as R
from scipy.optimize import minimize
R.J=600; R.k=np.arange(1,R.J+1); rng=np.random.default_rng(10); N=np.arange(2,31)
def ratio(p,full=False):
    m=(len(p)-1)//2; gaps=np.exp(-np.abs(p[:m])); r=np.cumprod(gaps)[::-1]; s=1+np.exp(np.clip(p[m:],-14,12))
    s=np.r_[s[:-1],s[-1]]; L=R.response(np.clip(r,1e-4,1-1e-6),s); P,_=R.coeff(L); D=np.r_[0,1/R.k-1/L]
    d2=D[N-1]+D[N+1]-2*D[N]; ok=d2>1e-11
    q=np.where(ok,-P[N]/np.where(ok,d2,1),np.inf)
    return (q.min(),int(N[q.argmin()]),r,s) if full else q.min()
best=[]
for t in range(24):
    m=int(rng.integers(1,5)); p0=np.r_[10**rng.uniform(-2,.3,m),rng.uniform(-3,8,m+1)]
    o=minimize(ratio,p0,method='Nelder-Mead',options=dict(maxfev=500,xatol=1e-4,fatol=1e-9)); q=ratio(o.x,True); best.append((q[0],q[1],q[2].round(4).tolist(),q[3].round(4).tolist(),ratio(p0)))
best.sort(key=lambda b:b[0])
print('24 climbs, smallest ratio reached (<= 0 would break K):')
for b in best[:6]: print('  ratio %.3e at n=%d  from %.3f  radii %s  conductances %s'%(b[0],b[1],b[4],b[2],b[3]))

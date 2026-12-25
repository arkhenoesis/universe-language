"""Downhill search with closed formulas. R = lam2 / (first-order lam2 for the same 1-1/sigma); R < 0 would be a violation."""
import sys, time
from exact import *
from scipy.optimize import minimize
mp.mp.dps=50; rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); H=mp.mpf(10)**-14
def R(f,s):
    s=[mp.mpf(float(x)) for x in s]; a=spec(f(s))[1]; b=spec(f([1+H*(1-1/x) for x in s]))[1]/H
    if abs(b)*H<mp.mpf(10)**-44: return (9.,float(a)) if a<mp.mpf(10)**-44 else (-9.,float(a))   # reference below the digits
    return float(a/b),float(a)
best={}; runs=0
while time.time()-t0<T:
    n=int(rng.integers(4,10)); kind=['cut poor side','cut','rings'][runs%3]
    if kind=='rings':
        k=int(rng.integers(2,5))
        def dec(p):
            t=np.cumsum(np.exp(p[:n])); t=t/t[-1]*2*np.pi; r=np.cumsum(np.exp(p[n:n+k])); r=.95*r/r[-1]; return t,list(r[:-1])+[1.] if k>1 else [1.],np.exp(np.minimum(abs(p[n+k:n+2*k]),14))
        fun=lambda p:(lambda t,r,s:R(lambda z:rings(t,r,z),s))(*dec(p)); p0=np.r_[rng.normal(size=n)*.7,rng.normal(size=k),rng.uniform(0,5,k)]
    else:
        # poor side: all contacts at x>0 where sigma=1, good quarter beyond the cut
        one=kind=='cut poor side'
        dec=lambda p:(np.cumsum(np.exp(np.clip(p[:n],-12,12))) if one else p[:n],[np.exp(min(abs(p[n]),14)),1.])
        fun=lambda p:(lambda X,s:R(lambda z:cut(X,*z),s))(*dec(p)); p0=np.r_[rng.normal(size=n)*(2 if one else 1),rng.uniform(0,5)]
    def ob(p):
        try: v=fun(p)[0]
        except Exception: return 9.
        return v if np.isfinite(v) else 9.
    r=minimize(ob,p0,method='Nelder-Mead',options=dict(maxfev=250,xatol=1e-6,fatol=1e-9)); runs+=1
    key=(kind,n); 
    if key not in best or r.fun<best[key][0]: best[key]=(r.fun,fun(r.x)[1],[np.round(np.asarray(x,float),5).tolist() for x in dec(r.x)])
print('searches',runs,'%.0fs'%(time.time()-t0))
for k in sorted(best): print(k,'smallest R %.3e lam2 %.2e at'%best[k][:2],best[k][2])

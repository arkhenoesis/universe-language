"""Search: change sigma to push v out of [m,M]. usage: search.py seed
objective 'ratio': (distance of v from the bound)/(first-order distance) ; negative = violation.
objective 'value': v itself, start from a random sheet."""
import numpy as np, sys, time
from scipy.optimize import minimize
from sheet import *
seed=int(sys.argv[1]); rng=np.random.default_rng(seed); t0=time.time()
def setup(k):
    P,T={'disc':lambda:disc(8),'triangle':lambda:triangle(14),'L':lambda:rect(12,12,keep=lambda x,y: not(x>.5 and y>.5)),'square':lambda:rect(12,12)}[k]()
    rim=rim_nodes(P,T); n=len(rim); c=rim[np.sort(rng.choice(n//2,4,False)*2)]
    return Sheet(P,T,c,hmax=.12,slope=.5,extra=[node(P,.5,.5)] if k=='L' else [])
for q,k in enumerate(['disc','triangle','L','square']):
    s=setup(k); one=s.v(np.ones(s.nc)); w=s.vgrad(np.ones(s.nc))[1]/one
    print(k,'cells',s.nc,'even sheet: smallest gradient per area %.2e'%(w/s.area).min())
    # low contrast: how far can the second order fight the first?
    for C in (1.01,1.5,10,1000):
        for side in (1,-1):
            sig=lambda f: 1+(C-1)*f if side==1 else C-(C-1)*f
            b=1 if side==1 else C
            def obj(f):
                v,g,_=s.vgrad(sig(f)); d=side*(v/one-b)/(C-1); A=w@f; return d/A, g/one/A-d*w/A**2
            f=rng.random(s.nc)**3; r=minimize(obj,f,jac=True,method='L-BFGS-B',bounds=[(1e-6,1)]*s.nc,options=dict(maxiter=60)); f=r.x
            c=s.check(sig(f),1); mr=c['lo'] if side==1 else c['hi']; A=w@f
            print('  ratio  C %-5g %-4s start %.4f end %.4f | rechecked margin %.3e err %.0e ratio %.4f, sum of first order %.2e'%(C,'low' if side==1 else 'high',obj(rng.random(s.nc)**3)[0],r.fun,mr,c['err'],mr/A,A))
    for C in (1.01,10,1000):
        for side in (1,-1):
            def obj2(x):
                S=np.exp(np.log(C)*x); v,g,_=s.vgrad(S); return side*np.log(v/one)/np.log(C), side*g*S/v
            x0=rng.random(s.nc); r=minimize(obj2,x0,jac=True,method='L-BFGS-B',bounds=[(0,1)]*s.nc,options=dict(maxiter=80))
            print('  value  C %-5g %-4s log position in [m,M]: end %.6f ; cells not at the bound %d'%(C,'low' if side==1 else 'high',side*r.fun,(abs(r.x-(0 if side==1 else 1))>1e-3).sum()))
    # is v monotone in every cell of an uneven sheet?
    neg=[]
    for C in (1.01,2,10,1000):
        g=np.array([(lambda g:(g.min()/g.max(),(g<0).sum()))(s.vgrad(np.exp(np.log(C)*(rng.random(s.nc)<.5)),1)[1]/s.area) for _ in range(5)])
        neg.append('C %g: %d of %d cells negative, worst min/max %.1e'%(C,g[:,1].sum(),5*s.nc,g[:,0].min()))
    print('  gradient signs:',' ; '.join(neg)); sys.stdout.flush()
print('time %.0f'%(time.time()-t0))

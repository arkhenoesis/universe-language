"""Is the invented wind like the printed one? 3 h averages of power: printed Weibull k=1.06 (spread/mean 0.94)."""
import numpy as np, worlds as W
r=np.random.default_rng(1); P,N,z=W.wind(10*W.YR,r); a=lambda x,l:np.corrcoef(x[:-l],x[l:])[0,1]
for nm,x in (('power',P),('other formula',N),('worker power',W.w.wind(10*W.YR,r)[0])):
    q=x[:len(x)//36*36].reshape(-1,36).mean(1); print(nm,'3 h spread/mean %.2f'%(q.std()/q.mean()),'percentiles 5,50,95,99.9',np.percentile(x,[5,50,95,99.9]).round(2),'link at 1,3,12 h',[round(a(np.log(x+.01),l),2) for l in (12,36,144)])
print('southward field, link at 0.5,1,3,12 h',[round(a(z,l),2) for l in (6,12,36,144)])
for k in W.KINDS:
    d=W.make(k,3,3); A=W.ruleA(d['b']); B=W.ruleB(d['b']); print(f"{k:45s} true/yr {len(d['ev'])/3:6.0f} A {len(A)/3:6.0f} B {len(B)/3:6.0f} mean index {d['b'].mean():5.0f} size A {np.median([s for _,s in A]):5.0f} B {np.median([s for _,s in B]):5.0f}")

"""Survivor B with invented trials: what does a zero index in the placebo arm tell?
uA, uB = share who really found out in the drug and the placebo arm.
p = share of all others who say 'drug' (the leaning). No 'do not know' answers here.
Index drug = 2H-1, index placebo = 1-2F; H, F = share saying 'drug' in each arm."""
import numpy as np
rng=np.random.default_rng(5)
print("0. Index placebo = 0 means (1-uB)*p = 1/2, so uB = 1 - 1/(2p):")
print("   "+", ".join(f"p {p:.2f} -> found out {1-1/(2*p):.0%}" for p in (.5,.55,.6,.65,.75,1)))
H=(1+.26)/2; F=(1-.01)/2
print(f"   printed means 0.26 / 0.01 (back pain): if uA = uB, found out {H-F:.1%}, leaning {F/(1-H+F):.1%}")

print("\n1. Same discovery u in both arms: how often the trial gets the label 'drug unblinded, placebo random'")
m=100000
for n in (50,150):
  for u,p in ((0,.5),(0,.65),(.1,.65),(.2,.5),(.2,.65),(.3,.75)):
    a=2*rng.binomial(n,u+(1-u)*p,m)/n-1; b=1-2*rng.binomial(n,(1-u)*p,m)/n
    print(f"   {n:3d} per arm, u={u:.1f} p={p:.2f}: mean index drug {a.mean():+.2f}, placebo {b.mean():+.2f}, label {((a>.2)&(abs(b)<=.2)).mean():.2f}")

print("\n2. Test that can fail: trials that asked twice (early, before any effect; and at the end).")
print("   Does the share saying 'drug' fall in the placebo arm? 60 per arm, one-sided t, 5 percent.")
from math import sqrt
crit={8:1.895,15:1.761,30:1.699}
for lo,hi in ((0,0),(.05,.15),(.1,.4)):
  for drift in (0,.05):
    r=[]
    for K in (8,15,30):
      hit=0
      for _ in range(4000):
        u=rng.uniform(lo,hi,K); p=rng.uniform(.5,.75,K); n=60
        q=np.clip(p+rng.normal(0,drift,K),0,1)      # leaning drifts for other reasons
        d=(rng.binomial(n,p)-rng.binomial(n,(1-u)*q))/n
        hit+=d.mean()/(d.std(ddof=1)/sqrt(K))>crit[K]
      r.append(f"{K} trials {hit/4000:.2f}")
    print(f"   found out {lo:.0%} to {hi:.0%}, other drift sd {drift:.2f}: "+", ".join(r))

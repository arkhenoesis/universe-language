# Critic's count: how large is the sunlight taken in each of the 14 cases, against the toy? (cover x sine of sun height)
import numpy as np
c={2023:[(47,41),(78,33),(83,28),(56,26),(62,46),(28,41),(54,34)],2024:[(100,54),(68,57),(52,55),(48,49),(91,61),(91,47),(75,53)]}
toy=.9*np.sin(np.pi*7/12)
f=np.array([k/100*np.sin(np.radians(s))/toy for y in c for k,s in c[y]])
print('share of the toy eclipse, 2023:',f[:7].round(2),' 2024:',f[7:].round(2),' median %.2f'%np.median(f))
drop=10.1*f
print('cases with cooling above 7 degrees (scaled from the toy):',(drop>7).sum(),' below 5:',(drop<5).sum(),' median %.1f'%np.median(drop))
rng=np.random.default_rng(1)
for base in (0,.5,1.,1.5):
  for shared in (0,.05,.1):
    s=[]
    for _ in range(4000):
        i=rng.choice(14,6,replace=False);ev=rng.normal(0,shared,2)
        s.append(np.median(1+rng.normal(0,.12,6)+rng.normal(0,base,6)/drop[i]+ev[(i>=7).astype(int)]))
    print('error of the day without eclipse %.1f deg, shared by one eclipse %.2f: uncertainty of middle ratio %.3f'%(base,shared,np.std(s)))
# Chance of a clear verdict (95 percent, one side) when the sum rule is true: ratios 1.01 and 1.16, so the winner turns at 1.085
from math import erf
P=lambda x:.5*(1+erf(x/2**.5))
for u in (.02,.03,.05,.07,.10,.11): print('uncertainty %.2f: chance that the true winner is clearly shown %.0f%%'%(u,100*P(.075/u-1.645)))

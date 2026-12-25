# Invented data only. How well do first choices of 99 locusts (3 sets each, one angle) tell the rules apart?
# Animals differ: each has its own chance, Beta with overlap rho between two choices of one animal.
import numpy as np
r=np.random.default_rng(20261225)
rules={"neighbours cancel first (zip)":0.0,"nearest to a random heading":35/360,"no order, all equal":1/3,"halving, mean of the last two":0.5}
for keep in(1.0,0.6):
    for rho in(0.0,0.3):
        print("share of sets with an arrival",keep,"overlap",rho)
        for name,p in rules.items():
            if 0<p<1 and rho>0:
                k=1/rho-1;q=r.beta(p*k,(1-p)*k,(20000,99))
            else:q=np.full((20000,99),p)
            n=r.binomial(3,keep,(20000,99));c=r.binomial(n,q)
            s=c.sum(1)/n.sum(1);print("  %-32s mean %.3f scatter %.3f"%(name,s.mean(),s.std()))

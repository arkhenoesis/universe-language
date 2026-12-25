# Critic 2's simple example: a ring of five resistors 0.3,0.3,30,30,0.3 with contacts at the corners. Do the three angles close?
import numpy as np
from itertools import combinations
from angles import test
x=np.array([.3,.3,30,30,.3]);T=x.sum();c=np.r_[0,np.cumsum(x)[:4]]
q=abs(np.subtract.outer(c,c));d=q*(T-q)/T;L=np.exp(np.pi*d);np.fill_diagonal(L,0)
print("eigenvalues",np.linalg.eigvalsh(L).round(3))
best=[]
for o in range(5):
    for p in range(5):
        if o!=p:
            t,r=test(L,o,p);best.append((np.degrees(t[0]),o+1,p+1,dict(zip([(i+1,j+1)for i,j in combinations(r,2)],np.degrees(t[1]).round(2).tolist())),round(float(np.degrees(sum(t[1]))),2)))
for b in sorted(best,key=lambda b:b[0]):print("slack %+.2f deg, contact %d at infinity, corner %d, angles %s, sum %s"%b)

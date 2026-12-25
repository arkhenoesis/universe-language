# The two sheets that seemed to break the law, and an independent check of the series: number of waves 1200 against 6000.
import numpy as np,inner_round as I
rng=np.random.default_rng(4);w=0
for _ in range(60):
    m=5;r=rng.uniform(.05,1,m);r[:2]=1;z=r*np.exp(2j*np.pi*rng.random(m));a=rng.uniform(.1,.9);k,s=((np.exp(rng.uniform(0,8)),1.)if rng.random()<.5 else(1.,np.exp(rng.uniform(0,8))))
    if np.min(abs(z[:,None]-z)+9*np.eye(m))<.02 or min(abs(r-a))<.02:continue
    I.nn=np.arange(1,1200);A=I.G(z,a,k,s);I.nn=np.arange(1,6000);B=I.G(z,a,k,s);w=max(w,abs(A-B).max())
print("waves 1200 against 6000, largest change of G: %.1e"%w)

"""Invented survey, no measured data. 96 electrodes, 1500 sets of four, each read twice (current and voltage pairs swapped).
log gap = 0.7*size of signal + quality of the four electrodes + beta*local unevenness + chance. Unevenness also belongs to places,
so sets share electrodes and are not independent. Null spread of the slope comes from worlds with beta = 0."""
import numpy as np
rng=np.random.default_rng(16); E=96; n=1500
def world(beta):
    q=rng.integers(1,8,n); a=rng.integers(0,E-3*q); I=np.c_[a,a+q,a+2*q,a+3*q]
    z=lambda x:(x-x.mean())/x.std()
    un=z(z(rng.normal(size=E)[I].mean(1))+.5*rng.normal(size=n)); size=z(np.log(q)+.5*rng.normal(size=n))
    y=.7*size+.7*z(rng.normal(size=E)[I].mean(1))+beta*un+rng.normal(size=n)
    X=np.c_[np.ones(n),size,un]; return np.linalg.lstsq(X,y,rcond=None)[0][2]
null=np.array([world(0) for _ in range(2000)]); cut=np.quantile(null,.95)
print('spread of the slope when nothing is there: %.3f; cut (5 percent, one side): %.3f'%(null.std(),cut))
for b in (.05,.1,.2,.3): print('planted slope',b,'found in',np.mean([world(b)>cut for _ in range(1000)]))

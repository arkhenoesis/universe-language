"""1. Planted fade in practice records: what does A gain? (only planted minus unplanted is printed)
2. Power for the whole set, errors drawn from the practice stars. usage: power.py DIR"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'));sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,glob
from scipy.stats import binom
import practice_noise as pn
pn.LEV,pn.MINRUN,pn.K=.2,1,2
rng=np.random.default_rng(62)
A=lambda e,r:np.array([e[j:j+2].mean()-e[i-2:i].mean() for i,j in r])
se=[];gain=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.npz')):
    e,sg,ok=pn.series(f); e=e if os.urandom(1)[0]&1 else e[::-1]
    r=pn.silences(e)
    if sg>.1 or len(r)<8: continue
    a=A(e,r); se.append(a.std(ddof=1)/np.sqrt(a.size))
    p=e.copy()
    for i,j in r:
        for k in range(1,6):
            if i-k>=0 and not e[i-k]<pn.LEV: p[i-k]*=1-0.5*np.exp(-(k-1)/2)   # last pulse halved, the loss dies out over 2 pulses
    gain.append(A(p,pn.silences(p)).mean()-a.mean())
se=np.array(se);gain=np.array(gain)
print('stars',se.size,'errors',np.round(se,3)); print('gain of A from a planted fade (last pulse halved): each',np.round(gain,2),'mean %.2f'%gain.mean())
def verdict(x):
    n=x.size;k=(x>0).sum();b=rng.choice(x,(1000,n)).mean(1);return k/n,2*min(binom.cdf(k,n,.5),binom.sf(k-1,n,.5))<.05,(np.quantile(b,.005)>0 or np.quantile(b,.995)<0)
print('n mu(mean of A over stars) spread | share of stars with A>0 seen | sign test finds it | mean finds it (99 percent interval)')
for n in (25,35,45,60):
    for mu,sp in((0,0),(0,.2),(.05,.1),(.1,.2),(.2,.2),(.2,.4)):
        R=np.array([verdict(rng.normal(mu,sp,n)+rng.normal(0,1,n)*rng.choice(se,n)) for _ in range(500)]).mean(0)
        print(n,mu,sp,'| %.2f | %.2f | %.2f'%tuple(R))

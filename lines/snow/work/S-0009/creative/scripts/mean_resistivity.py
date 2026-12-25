# Guess R: K holds if every mean  A_n(1/sigma) = int (1/sigma) t^(n-2)(1-t)^2 dt / int t^(n-2)(1-t)^2 dt  (n>=2) is <= 1.
# Hard test: scale each sheet so that the largest mean is exactly 1 (then sigma<1 somewhere), and climb towards P_n > 0.
import time
from ringtools import *
def scaled(r,s):
    s=s*max(max(M(r,1/s,n)/I(n,1)for n in ns),1/s[-1]);return s
def score(r,s):s=scaled(r,s);p=P(r,s,41);return max(p[n]*n*n for n in ns)/abs(p[1]),s     # >0 breaks R
rng=np.random.default_rng(77);t0=time.time();worst=-9;br=0;N=0
while time.time()-t0<35:
    m=rng.integers(1,6);C=10**rng.uniform(-2,.9);r=np.sort(rng.uniform(.05,.97,m));s=np.exp(C*rng.uniform(-1,1,m+1));v,_=score(r,s);N+=1;br+=v>1e-12;worst=max(worst,v/C**2)
print("random, critical scaling: %d sheets, broken %d, largest score/contrast^2 %.2e"%(N,br,worst))
out=[]
while time.time()-t0<95:
    m=rng.integers(1,5);r=np.sort(rng.uniform(.05,.97,m));h=rng.uniform(-1,1,m+1);C=10**rng.uniform(-1,.8);f=lambda r,h:score(r,np.exp(C*h/np.ptp(h)))[0]/C**2;b=f(r,h);b0=b;st=.3
    for _ in range(70):
        r2=np.sort(np.clip(r+st*.3*rng.normal(size=m),.02,.985));h2=h+st*rng.normal(size=m+1);v=f(r2,h2)
        if v>b:r,h,b=r2,h2,v;st*=1.2
        else:st*=.93
    out.append((b,C,b0,r.round(3).tolist(),(C*h/np.ptp(h)-C*h[-1]/np.ptp(h)).round(3).tolist()))
out.sort(key=lambda x:-x[0]);print("climbs %d, broken %d"%(len(out),sum(o[0]>1e-10 for o in out)))
for o in out[:4]:print("   score/C^2 %.3e contrast %.2f start %.2e radii %s ln sigma (rim=0) %s"%o)

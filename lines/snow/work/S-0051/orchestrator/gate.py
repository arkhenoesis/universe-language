"""Gate for S-0051: the worker's test with the forecast that fits it (3 of the 16 groups are outside showers)."""
import numpy as np
from scipy.stats import poisson, chi2
rng=np.random.default_rng(1); N=1.9e6; KEEP=.75; EFF=.434; B=5.3; s=np.linspace(0,200,4001)
def lo(n): return 0. if n==0 else s[np.argmax(poisson.sf(n-1,B+s)>.05)]
def up(n): return s[np.argmax(poisson.cdf(n,B+s)<.05)]
def table(rate_all,label):              # rate per million of ALL meteors; EFF already holds the 0.75 kept
    n=rng.poisson(B+rate_all*1e-6*N*EFF,20000); L={k:lo(k)/EFF/N*1e6 for k in set(n)}; U={k:up(k)/EFF/N*1e6 for k in set(n)}
    f=np.mean([L[k]>2 and U[k]>=8.75 for k in n]); g=np.mean([U[k]<8.75 for k in n])
    print(f"{label:48s} frequent {f:.2f}  not frequent {g:.2f}  cannot tell {1-f-g:.2f}")
r=3/914778*1e6; r_like=r/KEEP
print("groups outside showers: 3 of 16 = %.1f per million of all meteors; 95%% range %.1f to %.1f"%(r,chi2.ppf(.025,6)/2/.914778,chi2.ppf(.975,8)/2/.914778))
table(16/.914778,"as proposed, 17.5 per million"); table(r_like,"fitting forecast, %.1f per million of those kept"%r_like); table(1,"rare, 1 per million")
wide=[1.378,4.427,1.406,3.308,3.068,1.104,1.633,2.299,4.446,1.548,1.587,3.282,2.129,3.812,1.448,1.334]
print("of the 16 printed groups, widest angle within 1.2 degrees:",sum(x<=1.2 for x in wide),"; within 5:",sum(x<=5 for x in wide))

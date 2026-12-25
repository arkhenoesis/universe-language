# Check of the 4.7: largest third-order sum of P3(n.s) over the 12 bodies (four rings of three), over directions s and time.
import numpy as np
from hold_itself import group,frame
G=group(0);a,b=frame(np.array([1.,1,1]));r=np.random.default_rng(1);s=np.r_[np.array([[1,1,1.],[1,1,-1]])/3**.5,r.normal(size=(4000,3))];s/=np.linalg.norm(s,axis=1)[:,None]
m=0;m2=0
for t in np.linspace(0,2*np.pi,181):
    c=s@np.array([g@(a*np.cos(t)+b*np.sin(t)) for g in G]).T;m=max(m,abs(((5*c**3-3*c)/2).sum(1)).max());m2=max(m2,abs(((3*c**2-1)/2).sum(1)).max())
print("third order, largest: %.3f ; second order (tide), largest: %.1e ; one body: 1"%(m,m2))

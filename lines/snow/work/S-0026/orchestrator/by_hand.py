"""Own check of S-0026. (1) time part: field pushed by matter, coupling a with a^2 from Cassini; N = ln(scale).
Equation (small field): (2/3) f'' + (1-w) f' = -a*Om(N), w = -OL(N). Mass change = a*df. (2) places: coupling b*x at distance x <= r from
the point of no coupling; passes if b*x <= s, so p = s/(b*r); change over r = b*x*r + b*r^2/2 on the bad side."""
import numpy as np
from scipy.integrate import solve_ivp
a2=1.25e-5; Om0=.31   # a^2 from |gamma-1| of about 2.5e-5, as the worker takes it
Om=lambda N:Om0*np.exp(-3*N)/(Om0*np.exp(-3*N)+1-Om0)
rhs=lambda N,y:[y[1],1.5*(-Om(N)-(2-Om(N))*y[1])]     # f in units of a; 1-w = 1+OL = 2-Om
def change(z,z0=None):
    N=-np.log(1+z); s=solve_ivp(rhs,(-6 if z0 is None else -np.log(1+z0),0),[0,-1 if z0 is None else 0],rtol=1e-9,dense_output=True); return a2*abs(s.sol(N)[0]-s.sol(0)[0])
print("matter only, z 3.2: %.2e ; with dark energy, moving since early: %.2e ; at rest until 3.61: %.2e"%(a2*np.log(4.2),change(3.2),change(3.2,3.61)))
print("with the gradient part 3.2e-5: %.1e and %.1e"%(3.2e-5+change(3.2,3.61),3.2e-5+change(3.2)))
r=np.random.default_rng(1); x=r.random(10**6)
for b in (1,2,2.4,5,20):
    ok=x*b<=1; f=(b*x+b/2)[ok]; print("bend %4.1f s/r: %.2f of the places pass; change %.2f to %.2f times the page's (formula %.2f to %.2f)"%(b,ok.mean(),f.min(),f.max(),b/2,1+b/2))

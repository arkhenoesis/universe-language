"""The dreamer's smallest look. One printed wobble rate gives day AND Moon distance only with a second rule.
Rule 1 (closed): spin + Moon's orbit = today's sum. Rule 2: the Sun's pull on the air gave the Earth extra spin later (standstill),
so the sum in the past was smaller by x. Same wobble, other day. Simple model: k ~ w * (moon (a0/a)^3 + sun), tilt kept as today.
Constants of today are textbook values from memory. Printed: k 85.79, day 18.68 +- 0.25 h (as given on the dreamer's page)."""
import numpy as np
from scipy.optimize import brentq
G=6.674e-11;M=5.972e24;m=7.346e22;a0=3.844e8;w0=7.2921e-5;C=8.034e37
Lo=lambda a:M*m/(M+m)*np.sqrt(G*(M+m)*a*(1-.0549**2))*np.cos(np.radians(5.1)); Ls=C*w0; L0=Lo(a0)+Ls
k0=50.4; fm=0.685      # arcsec a year today, Moon's share
w_of=lambda a,k:w0*(k/k0)/(fm*(a0/a)**3+1-fm)
def solve(k,x):        # x = missing sum, in units of today's spin
    f=lambda a:C*w_of(a,k)+Lo(a)-(L0-x*Ls); a=brentq(f,2.6e8,4.2e8); return a,2*np.pi/w_of(a,k)/3600*(24/(2*np.pi/w0/3600))
print("Moon's orbit %.2e, Earth's spin %.2e, ratio %.2f"%(Lo(a0),Ls,Lo(a0)/Ls))
a,d=solve(k0,0); print("test today: %.0f km, %.2f h"%(a/1e3,d))
k=85.79; a1,d1=solve(k,0); print("printed wobble, closed sum: Moon %.0f km, day %.2f h (printed 18.68 +- 0.25)"%(a1/1e3,d1))
print("\nmissing sum x | Moon km | day h | shift h | Moon's way outward at a standing day that puts in x")
for x in (-.05,-.02,.02,.05,.1,.15,.2):
    a,d=solve(k,x); g=brentq(lambda b:Lo(b)-Lo(a)-x*Ls,2e8,5.5e8)-a
    print("%+.2f  %.0f  %.2f  %+.2f  %+.0f km"%(x,a/1e3,d,d-d1,g/1e3))
x=brentq(lambda x:abs(solve(k,x)[1]-d1)-.25,.001,.6); a,d=solve(k,x); g=brentq(lambda b:Lo(b)-Lo(a)-x*Ls,2e8,5.5e8)-a
print("\na shift of 0.25 h needs x = %.3f: the Moon goes %.0f km outward while the day stands"%(x,g/1e3))
for r in (0.5,1,2,3.8): print("   at %.1f cm a year: %.0f million years"%(r,g/(r/100)/1e6))

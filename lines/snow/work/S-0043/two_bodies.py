"""How the kinetic term follows the potential term on a Kepler orbit, for a clock of mass m1 and a partner m2 (G = 1)."""
import numpy as np
E=np.linspace(0,2*np.pi,2001); r=1-.5*np.cos(E)
for m1,m2 in ((0,1.),(1.4,1.4),(1.4,.3),(1.338,1.249)):
    M=m1+m2; K=(m2/M)**2*M*(2/r-1)/2; U=m2/r; f=np.polyfit(U,K,1)
    print(f"clock {m1}, partner {m2}: dK/dU = {f[0]:.6f}, m2/(m1+m2) = {m2/M:.6f}, rest {np.ptp(K-np.polyval(f,U)):.0e}")

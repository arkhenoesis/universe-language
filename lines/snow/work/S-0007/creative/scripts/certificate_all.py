# Sharper proof of a bad spot (if Conjecture K holds): q* = largest q with exactly one positive eigenvalue of exp(pi q d) over ALL 16 contacts.
# Then some place has conductance <= q*. Compared with the least quartet value v_min. Even background 1, one disc.
import numpy as np, itertools
from lorentz_law import *
from certificate import val
S={n:sheet.Sheet(n) for n in(96,192)}
def qstar(D,tol):
    lo,hi=.02,3.
    for _ in range(26):
        m=(lo+hi)/2
        if second(D,m)<tol:lo=m
        else:hi=m
    return lo
print("disc radius, place, conductance | v_min | q* with tolerance 1e-4 , 1e-3 (grids 96,192); a smaller number is a stronger proof")
for R,x0,k in((.2,.5,.01),(.1,.5,.01),(.1,.5,.5),(.05,.5,.01),(.05,.9,.01),(0,.5,1)):
    out=[]
    for n in(96,192):
        Y,X=(np.mgrid[:n,:n]+.5)/n;C=[S[n].node((i+.5)/4) for i in range(16)];D=table(S[n],np.where((X-x0)**2+(Y-.5)**2<R*R,k,1.),C);out.append((val(D)[0].min(),qstar(D,1e-4),qstar(D,1e-3)))
    print(R,x0,k,"|",["%.3f"%o[0] for o in out],"|",["%.3f %.3f"%o[1:] for o in out],flush=True)

"""Strictly convex self-dual cones of dimension 3: K = cone(u+B), B plane body with B = -polar(B).
(a) holds for free. (b) says r(v) r(-v) = 1.  B is built exactly: a free arc over [0,pi] (support function
given), the other half forced by polarity.  Prints the defect of (b) against the size of the disturbance."""
import numpy as np
N=7200; t=2*np.pi*np.arange(N)/N
def polar_r(pts):            # radial function of the polar body = 1/support function
    d=np.stack([np.cos(t),np.sin(t)],1); h=np.concatenate([(d[i:i+600]@pts.T).max(1) for i in range(0,N,600)]); return 1/h
def build(eps,k,ph):
    r=1+eps*np.cos(k*t+ph)
    for _ in range(300):     # averaging iteration to the fixed point r(v) = 1/h(-v)
        pts=np.stack([r*np.cos(t),r*np.sin(t)],1); s=np.roll(polar_r(pts),N//2); new=np.sqrt(r*s)
        if abs(new-r).max()<1e-12: r=new;break
        r=new
    pts=np.stack([r*np.cos(t),r*np.sin(t)],1); s=np.roll(polar_r(pts),N//2)
    return r,abs(s-r).max()
for k in (3,5,7):
    for eps in (.04,.02,.01,.005):
        if eps*k*k>.9: continue
        r,sd=build(eps,k,.3); print(f"k={k} eps={eps}: size {abs(r-1).max():.5f} self-dual error {sd:.1e} defect(b) {abs(r*np.roll(r,N//2)-1).max():.2e}")

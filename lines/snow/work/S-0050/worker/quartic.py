"""Outside test: the quartic spectral set of arXiv:1110.0400, Remark 2.5, one y, no z:
 t^4 <= (x^2-y^2)(1-x)^2, 0<=x<=1, |y|<=x. Under (A),(B) the pure states form a closed set (section 2a).
 Here: top states of x+eps*t run to the middle of the edge x=1, |y|<=1, which is not pure."""
import numpy as np
for eps in (1,.3,.1,.03,.01,.003):
    dl=np.exp(np.linspace(np.log(1e-8),0,4001)); best=None
    for s in np.linspace(-1,1,401):           # y = s*x
        x=1-dl; t=((x*x)*(1-s*s))**.25*dl**.5
        v=x+eps*t; i=v.argmax()
        if best is None or v[i]>best[0]: best=(v[i],x[i],s*x[i],t[i])
    print(f"eps={eps}: top value {best[0]:.6f} at x={best[1]:.6f} y={best[2]:+.4f} t={best[3]:.5f}")
print("limit (1,0,0) = half (1,1,0) + half (1,-1,0): not pure, so the answers are not closed")

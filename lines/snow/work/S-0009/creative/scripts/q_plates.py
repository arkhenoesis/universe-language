# Guess Q fails without bound. Square, contacts at the corners. Very good plates (sigma = 1e4), cut by two thin poor lines (one cell wide, h=1/n):
# one at distance s from the left side, one at distance s from the top. Line conductance chosen so that a unit length has resistance rho = 1.
# By hand (perfect plates): ring of four links 1/(1-s), 1/(1-s), 1/s, 1/s -> R_a = R_b = (1/2)rho, so 1/v = pi/(2 ln 2) = 2.266 for every s.
import sys,numpy as np
sys.path.insert(0,"../../../S-0006/creative/scripts")
from sheet import Sheet
for k in(2,4,8,16,32):
    o=[]
    for n in(64,128,256):
        if n//k<4 and k>2 and n//k<2:o.append("   -   ");continue
        S=Sheet(n);C=[int(S.node(t))for t in(0,1,2,3)];v0,g=S.solve(np.ones((n,n)),C,True);w=g/g.sum();c=np.full((n,n),1e4);q=n//k;c[:,q-1]=1/n;c[n-q,:]=1/n
        v=S.solve(c,C)/v0;m=(w/c).sum();o.append("1/v %.3f mean %.4f v*mean %.4f"%(1/v,m,v*m))
    print("s = 1/%d: "%k," | ".join(o),flush=True)

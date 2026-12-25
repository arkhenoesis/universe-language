"""Which average? (critic 1). (a) resistances for both field directions averaged first, then the equation;
(b) one value per field direction, then the mean of the two values 1/v. Own solver of hall_strip.py. Orchestrator."""
import numpy as np, re
from scipy.optimize import brentq
src=open('hall_strip.py').read().split("for t in(.1")[0].replace("R=((V(0,1,3,2)+V(3,2,0,1))/2,(V(1,2,0,3)+V(0,3,1,2))/2)","R=(V(0,1,3,2),V(1,2,0,3))").replace("return R,(1/brentq(f,1e-3,1e3,xtol=1e-14) if min(R)>0 else np.nan)","return R,inv(R)")
def inv(R): return 1/brentq(lambda v:np.exp(-np.pi*v*max(R))+np.expm1(-np.pi*v*min(R)),1e-3,1e3,xtol=1e-14) if min(R)>0 else np.nan
exec(src)
def both(L,N,h):
    P,_=solve(L,N,h); M,_=solve(L,N,lambda x,y:-h(x,y)); e=solve(L,N,lambda x,y:0*x)[1]
    a=inv(tuple((p+m)/2 for p,m in zip(P,M)))/e; u,w=inv(P)/e,inv(M)/e; return a,u,w,(u+w)/2
sq=lambda a:(lambda x,y:a*np.where((np.minimum(x,1-x)<3/8)&(np.minimum(y,1-y)<3/8),np.where((x<.5)==(y<.5),-1.,1.),0.))
print('columns: 1/v (a) | 1/v field up, field down | 1/v (b)')
for a in(1,4): print('square, a=%g  must be >= 1:'%a,' %.4f | %.4f %.4f | %.4f'%both(1,64,sq(a)))
for L in(1,2,4,6): print('strip t=0.5 length %d  H allows 1.25: '%L,' %.4f | %.4f %.4f | %.4f'%both(L,32,lambda x,y:np.where(y>.5,.5,-.5)))

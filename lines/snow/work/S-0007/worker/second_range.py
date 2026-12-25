# Second order only: 1/v = 1 + k t^2 for rho_xx = 1, rho_xy = t h, |h| <= 1. How low and how high can k go, for other quartets (side ratio a)?
# H needs 0 <= k <= 1. Also smooth patterns: saddle (values +-+- at the contacts) and straight gradients.
import numpy as np
from second_order import *
from spots_mesh import cent
r=np.random.default_rng(4)
for a in(1,1.5,2,3):
    for ny in(16,24):
        nx=int(round(ny*a));M,s2,A,Ra,Rb,L=forms(nx,ny,a);S=-L*np.log(L)-(1-L)*np.log(1-L);Q=(M+M.T)/2*np.pi/S;P=cent(nx,ny,a);X,Y=2*P[:,0]/a-1,2*P[:,1]-1
        k=lambda h:h@Q@h;out=[]
        for sgn in(-1,1):
            best=-9
            for z in range(25):
                h=np.sign(r.normal(size=len(P))) if z else np.sign(X*Y);q=sgn*Q;g=q@h
                while 1:
                    d=-4*h*g+4*np.diag(q);i=d.argmax()
                    if d[i]<1e-12:break
                    h[i]*=-1;g+=2*h[i]*q[:,i]
                best=max(best,h@q@h)
            out.append(sgn*best)
        print("a=%.1f ny=%d L=%.4f: k from %.4f to %.4f | saddle %.5f, gradient x %.4f y %.4f"%(a,ny,L,*out,k(X*Y),k(X),k(Y)),flush=True)

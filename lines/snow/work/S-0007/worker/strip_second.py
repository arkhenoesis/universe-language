# Upper half of H. Long rectangle, rho_xy = +t above the middle line, -t below. By hand: R_a = a + bounded, R_b(+t), R_b(-t) decay like
# exp(-(pi -+ 2 arctan t) a), the averaged R_b with the slower one, so 1/v -> 1/(1 - (2/pi) arctan t) for a -> infinity.
# Here only the second order: 1/v = 1 + k t^2, and k must grow like (2/pi) a. H allows k <= 1.
import numpy as np
from second_order import *
from spots_mesh import cent
old={}
for ny in(16,32):
    for a in(1,1.5,2,3,4,5,6):
        nx=int(ny*a);I,Gx,Gy,A,K,inn,lu,w=setup(nx,ny,a);h=np.sign(cent(nx,ny,a)[:,1]-.5)
        Ra,Rb=-w[0]@(K@w[2]),-w[1]@(K@w[3]);L=np.exp(-np.pi*Ra);L/=L+np.exp(-np.pi*Rb)
        b=[Gx[:,inn].T@(-A*h*(Gy@u))+Gy[:,inn].T@(A*h*(Gx@u)) for u in w];s=[lu.solve(x) for x in b]
        da,db=-b[0]@s[2],-b[1]@s[3];k=(L*da+(1-L)*db)/(L*Ra+(1-L)*Rb)
        print("ny=%d a=%.1f: change of R_a %.1e, k = %.4f%s"%(ny,a,da,k,"  step per unit a %.4f"%((k-old[ny][1])/(a-old[ny][0])) if ny in old else ""));old[ny]=(a,k)
print("2/pi = %.4f"%(2/np.pi))
print("limit of long strips, 1/v against the upper bound 1+t^2 of H:")
for t in(.05,.1,.2,.5,.8,1,2):print("  t=%.2f  1/v -> %.4f   H allows %.4f"%(t,1/(1-2/np.pi*np.arctan(t)),1+t*t))

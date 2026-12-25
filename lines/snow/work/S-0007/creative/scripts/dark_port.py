# Three arrows a1+a2+a3=0. Pushes: one arm a little weaker (e), one arm a little turned (t). Light in the dark port: |sum a_k (1-e_k+i t_k)|^2.
import numpy as np
r=np.random.default_rng(20261225);a=r.normal(size=2)+1j*r.normal(size=2);a=np.r_[a,-a.sum()];b=a.conj();e,t=1e-3,1e-3
I=lambda a,E,T:abs((a*(1-np.array(E)+1j*np.array(T))).sum())**2
area=.5*np.imag(a[0].conj()*a[1]);print("signed area",area)
for i in range(3):
    j=(i+1)%3;E=[0]*3;T=[0]*3;E[i]=e;T[j]=t;one=I(a,E,[0]*3)+I(a,[0]*3,T)
    print("weaken arm %d, turn arm %d: light minus the two single pushes = %.4f x area x e t ; mirror triangle %.4f"%(i+1,j+1,(I(a,E,T)-one)/(e*t)/area,(I(b,E,T)-one)/(e*t)/area),"| single pushes equal for both mirrors:",bool(np.isclose(I(a,E,[0]*3),I(b,E,[0]*3)) and np.isclose(I(a,[0]*3,T),I(b,[0]*3,T))))

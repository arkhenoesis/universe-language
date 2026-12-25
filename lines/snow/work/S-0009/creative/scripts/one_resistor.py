# Growth by single resistors: join two rim points z=0 and z'=infinity of the even half plane by one resistor.
# Contacts at e^t on one side: L = (cosh(t-t')-1) e^(-b (t-t')^2), up to row and column factors (b>0: strength).
import numpy as np
for b in(0,.01,.05,.2,1):
    w=(0,0)
    for n in(4,6,8,12):
        for h in(.05,.2,.5,1,2,3):
            t=h*np.arange(n);d=np.subtract.outer(t,t);L=(np.cosh(d)-1)*np.exp(-b*d*d);e=np.linalg.eigvalsh(L)
            if e[-2]/e[-1]>w[0]:w=(e[-2]/e[-1],(n,h))
    print("strength b=%.2f: largest (second eigenvalue)/(first) %.2e at (contacts, step) %s"%(b,*w))

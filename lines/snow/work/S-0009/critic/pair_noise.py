# Critic 2. How sharp are the angles when the sheet is nearly even? Exact even sheet, 6 rim contacts, reading errors on d.
import numpy as np
r=np.random.default_rng(3);x=np.array([0,1,2.2,3.1,4.5,6.])
for s in(1e-4,1e-3,1e-2):
    br=0;w=[]
    for _ in range(4000):
        e=np.triu(r.normal(size=(6,6))*s,1);e=e+e.T
        L=(x[:,None]-x[None])**2*np.exp(np.pi*e);a,b=0,5;q=[1,2,3,4]
        C=np.array([[(L[a,k]*L[b,l]+L[b,k]*L[a,l]-L[a,b]*L[k,l])/(2*np.sqrt(L[a,k]*L[b,k]*L[a,l]*L[b,l])) for l in q] for k in q])
        br+=np.linalg.eigvalsh(C)[0]<-1e-13
        c=C[np.triu_indices(4,1)];c=c[abs(c)<=1];w+=list(np.degrees(np.minimum(np.arccos(c),np.pi-np.arccos(c))))
    print("reading error of d",s,"share broken %.3f"%(br/4000),"entries outside -1..1 %.2f"%(1-len(w)/24000),"typical angle away from 0/180 (true value 0): %.2f deg"%np.median(w))

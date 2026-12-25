# the fast weights against the older engine
import numpy as np
from climb import *
import odds_engine as o
r=np.random.default_rng(1);P=((0,1),(0,2),(1,2));m=[0]*4
def old(W):
    ks=sorted(W);return np.concatenate([np.ravel(np.real(W[k])) for k in ks])
for z in range(200):
    F=F1r();x=start(F,r);m[0]=max(m[0],np.abs(old(o.f1_weights([0,1,x[0]],x[1:].reshape(3,3))[0])-weights(F,x)[0]).max()/np.abs(weights(F,x)).max())
    F=F1c();x=start(F,r);q=x[1:].reshape(3,3);R=np.stack([q[:,0]+0j,q[:,1]+1j*q[:,2],q[:,1]-1j*q[:,2]],1)
    m[1]=max(m[1],np.abs(old(o.f1_weights([0,x[0]+1j,x[0]-1j],R)[0])-weights(F,x)[0]).max()/np.abs(weights(F,x)).max())
    F=F2l();x=start(F,r);k=x.reshape(3,3);m[2]=max(m[2],np.abs(old(o.f2_weights(k,1-k.sum(1))[0])-weights(F,x)[0]).max()/np.abs(weights(F,x)).max())
    F=F2h();x=start(F,r);k,l=F.parts(x[None]);m[3]=max(m[3],np.abs(old(o.f2_weights(k[0],l[0])[0])-weights(F,x)[0]).max()/np.abs(weights(F,x)).max())
print("largest relative difference to the older engine, 200 each, F1 real, F1 complex, F2 line, F2 hyperbola:",["%.1e"%v for v in m])

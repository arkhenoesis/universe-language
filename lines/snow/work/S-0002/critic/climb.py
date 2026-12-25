"""Critic 2, S-0002. Wholes of a two-state and a three-state part, both exactly fully mixed, made by operator scaling
from a random pure state with an unseen partner of 2 to 4 states; then climbing for three goals."""
import time
import numpy as np
rng=np.random.default_rng(5); t0=time.time()
Hb=lambda e:float(-(e[e>1e-12]*np.log2(e[e>1e-12])).sum())
def scaled(psi):
    for _ in range(150):
        for ax,d in ((0,2),(1,3)):
            m=np.moveaxis(psi,ax,0).reshape(d,-1); w,u=np.linalg.eigh(m@m.conj().T)
            if w[0]<1e-13: return None
            psi=np.moveaxis(np.tensordot(u@np.diag((d*w)**-.5)@u.conj().T,psi,(1,ax)),0,ax)
        m=psi.reshape(2,-1); 
        if abs(m@m.conj().T-np.eye(2)/2).max()<1e-9: return psi
    return None
def sp(psi): s=np.linalg.svd(psi.reshape(6,-1),compute_uv=False)**2; return np.append(s,np.zeros(6-len(s)))
R=lambda *s:rng.normal(size=s)+1j*rng.normal(size=s)
for name,goal in (("entropy, lowest",lambda s:-Hb(s)),("largest first",lambda s:s[0]),("min(first/(2/3), first two)",lambda s:min(1.5*s[0],s[0]+s[1]))):
    top=(-9,None)
    for k in (2,3,4):
        for _ in range(2):
            x=scaled(R(2,3,k)); 
            if x is None: continue
            f=goal(sp(x)); st=.4
            for _ in range(160):
                y=scaled(x+st*R(2,3,k)/6)
                if y is None: continue
                g=goal(sp(y))
                if g>f: x,f=y,g; st*=1.3
                else: st*=.95
                if st<1e-5: break
            if f>top[0]: top=(f,sp(x))
    print("2 climbing for",name,":",round(top[0],4),"spectrum",top[1].round(4))
print("seconds",round(time.time()-t0,1))

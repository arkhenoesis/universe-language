"""Test of K with 5 to 8 contacts on uneven sheets with sigma >= 1.02, error measured case by case. Orchestrator.
grow_conv.txt could not decide: with 24 contacts the true second eigenvalue is almost 0 and drowns in the cut-off error.
Rule fixed before the run: v = second/first eigenvalue at 96 waves, err = largest difference to the values at 48 and 64 waves.
violation: v > 3 err. obeys: v < -3 err. else unresolved. Contacts at least 0.15 apart. Control: same rule on sheets with a poor rim (0.8)."""
import numpy as np
from grow import rim,P,second
rng=np.random.default_rng(77)
up=lambda u:np.clip(u/.15,0,1)**2*(3-2*np.clip(u/.15,0,1))
def sheet(C,low=1.02):
    c=rng.normal(size=(3,4)); w=rng.uniform(0,2*np.pi,3)
    g=lambda u,x:.5*(1+np.tanh(sum(c[j,0]*np.cos((j+1)*x+w[j]+c[j,1]*2*u)*np.cos((j+1)*2*u+c[j,2]) for j in range(3))))
    return lambda u,x:(1.02+up(u)*(low-1.02+(C-low)*g(u,x)))**2
def contacts(n):
    while 1:
        y=np.sort(rng.uniform(0,2*np.pi,n) if rng.random()<.5 else rng.normal(3,.6,n))
        if np.diff(np.r_[y,y[0]+2*np.pi]).min()>.15: return y
for name,C,low,n in(('good',2,1.02,8),('good',5,1.02,8),('poor rim',2,.8,4)):
    tot=np.zeros(3,int); worst=-9; big=0
    for s in range(n):
        T=sheet(C,low); D=[rim(T,1.02,.8,M,int(M*5*C)) for M in(48,64,96)]
        for _ in range(400):
            y=contacts(rng.integers(5,9)); a,b,v=[second(P(y,d)) for d in D]; e=max(abs(v-a),abs(v-b)); big=max(big,e)
            tot+=[v>3*e,v<-3*e,abs(v)<=3*e]
            if v>3*e: worst=max(worst,v)
    print('%-9s up to %g: %d sets on %d sheets: violations %d, obey %d, unresolved %d; largest violation %s; largest err %.1e'%(name,C,tot.sum(),n,*tot,'%.2e'%worst if worst>-9 else '-',big),flush=True)

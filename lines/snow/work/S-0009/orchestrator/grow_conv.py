"""Are the positive second eigenvalues of grow.txt real or cut-off errors? The same 12 'good' sheets (same seed, same order of draws),
more waves; then the time step halved. Orchestrator."""
import numpy as np, sys
from grow import rim,P,second
rng=np.random.default_rng(11); rng.uniform(0,2*np.pi,24)
up=lambda u:np.clip(u/.15,0,1)**2*(3-2*np.clip(u/.15,0,1))
def sheet(C):
    c=rng.normal(size=(5,4)); w=rng.uniform(0,2*np.pi,5)
    def g(u,x): return .5*(1+np.tanh(1.5*sum(c[j,0]*np.cos((j+1)*x+w[j]+c[j,1]*3*u)*np.sin((j+1)*2.*u+c[j,2]) for j in range(5))))
    return lambda u,x:(1.02+(C-1)*up(u)*g(u,x))**2
for C in(2,6):
    for t in range(6):
        T=sheet(C); y=np.sort(rng.uniform(0,2*np.pi,24)) if t%2 else np.sort(rng.normal(3,.5,24))
        x=np.linspace(0,2*np.pi,4000); k=1/np.sqrt(T(.8,x)); f=lambda M,q=1:second(P(y,rim(T,1.02,.8,M,int(M*5*C*q))))
        v=[f(M) for M in(24,36,48,72,96)]
        print('C %d sheet %d  rim k %.3f..%.3f  steepest dk/dx %.1f | waves 24 36 48 72 96:'%(C,t,k.min(),k.max(),abs(np.gradient(k,x)).max()),' '.join('%+.2e'%a for a in v),'| waves 48, half step %+.2e'%f(48,2),flush=True)

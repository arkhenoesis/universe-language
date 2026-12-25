"""Own check of critic 2's objection: arrows whose direction is rounded to the nearest of n. Equal kinds add; how far does adding y
move x (in units of |y|), and how large is the worst failure of grouping (in units of the total)? Orchestrator."""
import numpy as np
rng=np.random.default_rng(3)
def rnd(z,n): return abs(z)*np.exp(2j*np.pi*np.round(np.angle(z)*n/(2*np.pi))/n)
for n in(8,32,128,512):
    N=2000000; k=rng.integers(0,n,(3,N)); r=rng.uniform(0,1,(3,N))**rng.choice([.2,1,8],(3,N))
    # half of the triples: one strong arrow and two weak ones about a quarter turn away, on its two sides
    h=N//2; k[1,:h]=0; k[0,:h]=rng.integers(0,n,h); 
    x,y,z=r*np.exp(2j*np.pi*k/n); a=rnd(rnd(x+y,n)+z,n); b=rnd(x+rnd(y+z,n),n); tot=r.sum(0)
    print('n=%4d: adding y moves x by at most %.4f |y|; worst failure found %.4f of the total (4 pi/n = %.4f); point 3 with K=2 would demand 0.2'%(n,(abs(rnd(x+y,n)-x)/abs(y))[abs(y)>1e-6].max(),(abs(a-b)/tot).max(),4*np.pi/n))

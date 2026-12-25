# Climb on the conductivity map (12 x 12 blocks, each between 1 and K) to push the measured value below 1 or above K.
# Gradient from the four potentials; checked against differences. The end is computed again on grids 2 and 4 times finer.
import numpy as np, time
from scipy.optimize import minimize
from sheet import *
r=np.random.default_rng(20261225);b=12;f=4;S={k:Sheet(b*f*k) for k in(1,2,4)}
Q=[(.51,1.51,2.51,3.51),(.2,.45,.7,.95),(.1,.3,1.6,3.2),(.45,.55,2.45,2.55),(.05,1.4,1.55,1.7)]
Q=[tuple(round(t*48)/48 for t in q) for q in Q]
def run(z,q,sign,K):
    c=np.exp(z.reshape(b,b));v,g=S[1].solve(np.kron(c,np.ones((f,f))),[S[1].node(t) for t in q],True)
    g=g.reshape(b,f,b,f).sum((1,3))*c/v;return sign*np.log(v),sign*g.ravel()
z=r.uniform(0,2,b*b);v,g=run(z,Q[0],1,9);e=np.zeros(b*b);e[40]=1e-5
print("gradient check %.6e %.6e"%(g[40],(run(z+e,Q[0],1,9)[0]-run(z-e,Q[0],1,9)[0])/2e-5))
t0=time.time()
for K in(3.,1e3):
    for q in Q:
        out=[]
        for sign in(1,-1):
            best=None
            for trial in range(4):
                z=[r.uniform(0,1,b*b),(r.random(b*b)<.5)*1.,np.kron(r.random((4,4))<.5,np.ones((3,3))).ravel()*1.,(r.random(b*b)<.15)*1.][trial]*np.log(K)
                a=minimize(run,z,(q,sign,K),jac=True,method="L-BFGS-B",bounds=[(0,np.log(K))]*(b*b),options=dict(maxiter=60))
                if best is None or a.fun<best.fun:best=a
                if trial==0:first=np.exp(sign*run(z,q,sign,K)[0])
            c=np.exp(best.x.reshape(b,b));ref=1 if sign>0 else K;w=[]
            for k in(2,4):
                C=[S[k].node(t) for t in q];w.append(S[k].solve(np.kron(c,np.ones((f*k,f*k))),C)/S[k].solve(np.ones((b*f*k,)*2),C)/ref)
            out.append("%s start %.3g end/bound-1 = %+.1e, blocks at the bound %d%%"%("down" if sign>0 else "up  ",first,w[1]+(w[1]-w[0])/3-1,100*np.mean(abs(c/ref-1)<1e-3)))
        print("K=%g"%K,[round(t,2) for t in q],"|"," | ".join(out),flush=True)
    print("  seconds",round(time.time()-t0))

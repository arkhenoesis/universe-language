# Diagnosis of the two failed planted tests (T2c, T3a). Planted families only; no free search of the plan.
import numpy as np
from scipy.optimize import minimize
from odds_engine import *
def own(v):
    if v[0]<1.001 or v[0]>20 or np.abs(v[1:]).max()>5:return None
    return f1_weights([0,1,v[0]],np.diag(v[1:]))
print("T3a as written asks the impossible: with poles x < m < y the weights of 0 obey (y-x) g_xy = (m-x) g_xm + (y-m) g_my.")
r=np.random.default_rng(88);bad=0
for z in range(2000):
    v=np.r_[r.uniform(1.001,20),r.uniform(-5,5,3)];W=own(v)[0];p=v[0]
    bad+=abs(p*W[0,2][0]-(1*W[0,1][0]+(p-1)*W[1,2][0]))>1e-8
print("  identity fails in %d of 2000 random own-pole tables"%bad)
print("T3a': any ONE of the 21 weights may be negative, the others >= 0, weight of 0 >= 1e-3 in two pairs (seed 88, 20 starts):")
r=np.random.default_rng(88);best=-9
for z in range(20):
    v0=np.r_[r.uniform(1.001,20),r.uniform(-5,5,3)]
    def f(v):
        o=own(v)
        if o is None or o[1]>1e8:return 9
        w=np.sort(np.concatenate(list(o[0].values())));return -min(w[1],score(o[0],2)[1])
    m=minimize(f,v0,method="Nelder-Mead",options=dict(maxiter=4000))
    if -m.fun>best:best,vb=-m.fun,m.x
W=own(vb)[0];allw=np.concatenate(list(W.values()))
print("  best: second least weight %.4f; least weight %.4f; weights of 0 %s"%(best,allw.min(),np.round([w[0] for w in W.values()],4)))
print("T2c: swallowing table, climbs that start near it (one cancelling pair asked):")
k0=np.array([[0,1/3,2/3],[2/3,1/3,0],[0,0,0]]);r=np.random.default_rng(87)
def f(v):
    if np.abs(v).max()>5:return 9
    kk=v.reshape(3,3);W,c,rs=f2_weights(kk,1-kk.sum(1));return 9 if c>1e8 else -min(score(W,1))
print("  score at the planted table itself: %.2e"%-f(k0.ravel()))
for e in(1e-3,1e-2,1e-1,.5):
    out=[]
    for z in range(5):
        m=minimize(f,k0.ravel()+r.normal(0,e,9),method="Nelder-Mead",options=dict(maxiter=4000));out.append(-m.fun)
    print("  start at distance %.0e: best scores %s"%(e,np.round(out,5)))
out=[]
for z in range(20):
    m=minimize(f,r.uniform(-5,5,9),method="Nelder-Mead",options=dict(maxiter=4000));out.append(-m.fun)
print("  20 free starts: best scores, sorted: %s"%np.round(sorted(out)[::-1][:8],4))
